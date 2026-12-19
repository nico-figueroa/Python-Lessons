"""Tkinter interface for A Token's Journey."""

import tkinter as tk
from tkinter import messagebox, ttk

from game import Game

# Shared colors keep the dark interface consistent and maintain readable contrast.
BACKGROUND = "#101827"  # Main window and journey-map background.
PANEL = "#18243A"  # Background for primary content panels.
TEXT = "#F8FAFC"  # High-contrast foreground text.
MUTED = "#94A3B8"  # Secondary labels and explanatory notes.
SLATE_CONNECTION = "#40516B"  # Lines connecting the map's stage clusters.
GOLD = "#FACC15"  # Player-token marker and score highlight.
COMPLETED = "#22C55E"  # Completed-stage status.
CURRENT = "#00D4FF"  # Current-stage status and primary action color.
LOCKED = "#64748B"  # Locked-stage status.
MAP_CANVAS_HEIGHT = 260  # Separates map labels from the disclaimer below.
MAP_NODE_Y = 76  # Vertical center of each stage's node cluster.


class NetworkMap(ttk.Frame):
    """Draw the journey map and route clicks or token animation."""

    def __init__(self, parent, game, on_review):
        """Create a map linked to game state and the stage-review callback."""
        super().__init__(parent)
        self.game = game
        self.on_review = on_review
        self.canvas = tk.Canvas(
            self,
            height=MAP_CANVAS_HEIGHT,
            bg=BACKGROUND,
            highlightthickness=0,
        )
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind(
            "<Configure>", lambda event: self.draw(canvas_width=event.width)
        )
        self.canvas.bind("<Button-1>", self.on_click)
        self.token_x = None
        self.token_y = None
        self.draw()

    def stage_centers(self, canvas_width=None):
        """Calculate evenly spaced horizontal centers for the six stages."""
        width = max(canvas_width or self.canvas.winfo_width(), 700)
        left = 70
        right = width - 70
        step = (right - left) / 5
        centers = []
        for i in range(6):
            x = left + i * step
            centers.append((x, MAP_NODE_Y))
        return centers

    def draw(self, token_destination=None, canvas_width=None):
        """Redraw connections, stage clusters, labels, disclaimer, and token."""
        self.canvas.delete("all")
        centers = self.stage_centers(canvas_width)

        self.canvas.create_text(
            15,
            12,
            anchor="nw",
            text="TRANSFORMER JOURNEY MAP",
            fill=MUTED,
            font=("Segoe UI", 9, "bold"),
        )
        for i in range(len(centers) - 1):
            x1, y1 = centers[i]
            x2, y2 = centers[i + 1]
            self.canvas.create_line(x1, y1, x2, y2, fill=SLATE_CONNECTION, width=2)

        for i, (level, center) in enumerate(zip(self.game.levels, centers)):
            x, y = center
            if self.game.player.is_stage_complete(level.stage_id):
                state_color = COMPLETED
                state_text = "complete"
            elif i == self.game.player.current_stage:
                state_color = CURRENT
                state_text = "current"
            else:
                state_color = LOCKED
                state_text = "locked"

            for dy in (-24, 0, 24):
                node_color = level.accent if state_text != "locked" else state_color
                fill = node_color if dy == 0 else state_color
                self.canvas.create_oval(
                    x - 8,
                    y + dy - 8,
                    x + 8,
                    y + dy + 8,
                    fill=fill,
                    outline="#101827",
                    width=1,
                    tags=(f"stage_{i}",),
                )
            self.canvas.create_rectangle(
                x - 29,
                y - 43,
                x + 29,
                y + 43,
                outline=state_color,
                width=3,
                tags=(f"stage_{i}",),
            )
            self.canvas.create_text(
                x,
                y + 65,
                text=str(i + 1),
                fill=TEXT,
                font=("Segoe UI", 9, "bold"),
                tags=(f"stage_{i}",),
            )
            short_name = level.name.replace(" ", "\n")
            self.canvas.create_text(
                x,
                y + 96,
                text=short_name,
                fill=TEXT,
                font=("Segoe UI", 8),
                justify="center",
                tags=(f"stage_{i}",),
            )

        target_index = self.game.player.current_stage
        if token_destination is not None:
            tx, ty = token_destination
        else:
            tx, ty = centers[target_index]
        self.token_x = tx
        self.token_y = ty
        self.canvas.create_oval(
            tx - 11,
            ty - 11,
            tx + 11,
            ty + 11,
            fill=GOLD,
            outline="#FFF7B2",
            width=2,
            tags=("token",),
        )
        self.canvas.create_text(
            15,
            MAP_CANVAS_HEIGHT - 8,
            anchor="sw",
            text="This map is a simplified representation of the AI processing journey.",
            fill=MUTED,
            font=("Segoe UI", 8),
        )

    def on_click(self, event):
        """Open a clicked stage if it is current, complete, or locked."""
        items = self.canvas.find_overlapping(
            event.x - 1, event.y - 1, event.x + 1, event.y + 1
        )
        if not items:
            return
        for item_id in reversed(items):
            for tag in self.canvas.gettags(item_id):
                if tag.startswith("stage_"):
                    index = int(tag.split("_")[1])
                    self.on_review(index)
                    return

    def animate_to(self, destination_index, callback):
        """Move the gold marker to a stage without blocking Tk's event loop."""
        if self.game.animation_lock:
            callback()
            return
        self.game.animation_lock = True
        centers = self.stage_centers()
        start = (
            self.token_x
            if self.token_x is not None
            else centers[destination_index - 1][0],
            self.token_y
            if self.token_y is not None
            else centers[destination_index - 1][1],
        )
        end = centers[destination_index]
        steps = 12

        def step(number):
            """Draw one animation frame, then schedule the following frame."""
            if number > steps:
                self.game.animation_lock = False
                callback()
                return
            ratio = number / steps
            tx = start[0] + (end[0] - start[0]) * ratio
            ty = start[1] + (end[1] - start[1]) * ratio
            self.draw((tx, ty))
            self.after(50, lambda: step(number + 1))

        step(0)


class GameUI:
    """Build and coordinate the start, gameplay, completion, and victory views."""

    def __init__(self, root):
        """Initialize the window, game model, and initial start screen."""
        self.root = root
        self.root.title("A Token's Journey")
        self.root.geometry("980x760")
        self.root.minsize(820, 650)
        self.root.configure(bg=BACKGROUND)
        self.game = Game()
        self.challenge_answer = tk.StringVar(master=root, value="")
        self.order_items = []
        self.build_shell()
        self.show_start()

    def build_shell(self):
        """Create the top-level frame that contains each screen."""
        self.shell = tk.Frame(self.root, bg=BACKGROUND)
        self.shell.pack(fill="both", expand=True)

    def clear_shell(self):
        """Remove the active screen's child widgets before drawing another."""
        for widget in self.shell.winfo_children():
            widget.destroy()

    def show_start(self):
        """Display the title screen and its primary navigation controls."""
        self.clear_shell()
        frame = tk.Frame(self.shell, bg=BACKGROUND)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            frame,
            text="A TOKEN'S JOURNEY",
            fg=GOLD,
            bg=BACKGROUND,
            font=("Segoe UI", 30, "bold"),
        ).pack(pady=(0, 6))
        tk.Label(
            frame,
            text="From Prompt to Possibility",
            fg=TEXT,
            bg=BACKGROUND,
            font=("Segoe UI", 15),
        ).pack(pady=(0, 38))

        button_style = {
            "font": ("Segoe UI", 12, "bold"),
            "width": 24,
            "bd": 0,
            "pady": 10,
        }
        tk.Button(
            frame,
            text="Start Game",
            command=self.start_game,
            bg=CURRENT,
            fg="#082F49",
            activebackground="#67E8F9",
            **button_style,
        ).pack(pady=7)
        tk.Button(
            frame,
            text="How to Play",
            command=self.show_how_to,
            bg=PANEL,
            fg=TEXT,
            activebackground=LOCKED,
            **button_style,
        ).pack(pady=7)
        tk.Button(
            frame,
            text="Exit",
            command=self.root.destroy,
            bg="#7F1D1D",
            fg=TEXT,
            activebackground="#991B1B",
            **button_style,
        ).pack(pady=7)

    def show_how_to(self):
        """Explain the challenge controls, scoring, and map interactions."""
        messagebox.showinfo(
            "How to Play",
            "Guide the token through six conceptual stages of a transformer-based language model.\n\n"
            "Answer questions, match concepts, and arrange sequences. Correct first attempts earn 100 points; "
            "correct retries earn 50 points.\n\n"
            "The map is clickable: completed stages can be reviewed, the current stage can be reopened, "
            "and locked stages cannot be skipped.",
        )

    def start_game(self):
        """Reset the model and open the first stage."""
        self.game.reset()
        self.show_gameplay()

    def show_gameplay(self):
        """Render the map, stage learning content, and active challenge."""
        self.clear_shell()
        level = self.game.current_level()

        header = tk.Frame(self.shell, bg=BACKGROUND)
        header.pack(fill="x", padx=16, pady=(10, 4))
        tk.Label(
            header,
            text=f"Stage {self.game.player.current_stage + 1} of 6",
            fg=CURRENT,
            bg=BACKGROUND,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")
        tk.Label(
            header,
            text=f"Score: {self.game.player.score}",
            fg=GOLD,
            bg=BACKGROUND,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="right")
        tk.Label(
            header,
            text=f"Progress: {len(self.game.player.completed_stages)} / 6",
            fg=MUTED,
            bg=BACKGROUND,
            font=("Segoe UI", 10),
        ).pack(side="right", padx=20)

        self.map = NetworkMap(self.shell, self.game, self.review_stage)
        self.map.pack(fill="x", padx=20, pady=(0, 4))

        ttk.Separator(self.shell, orient="horizontal").pack(
            fill="x", padx=24, pady=(8, 12)
        )

        content = tk.Frame(self.shell, bg=PANEL)
        content.pack(fill="both", expand=True, padx=20, pady=(0, 12))
        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=1)

        left = tk.Frame(content, bg=PANEL)
        left.grid(row=0, column=0, sticky="nsew", padx=(18, 10), pady=14)
        tk.Label(
            left,
            text=level.title,
            fg=level.accent,
            bg=PANEL,
            font=("Segoe UI", 19, "bold"),
        ).pack(anchor="w")
        tk.Label(
            left,
            text=level.narrative,
            fg=TEXT,
            bg=PANEL,
            font=("Segoe UI", 10),
            wraplength=410,
            justify="left",
        ).pack(anchor="w", pady=(8, 12))
        tk.Label(
            left, text="ANALOGY", fg=MUTED, bg=PANEL, font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")
        tk.Label(
            left,
            text=level.analogy,
            fg=TEXT,
            bg=PANEL,
            font=("Segoe UI", 10),
            wraplength=410,
            justify="left",
        ).pack(anchor="w", pady=(3, 10))
        tk.Label(
            left,
            text="HOW THE MODEL WORKS",
            fg=MUTED,
            bg=PANEL,
            font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w")
        tk.Label(
            left,
            text=level.technical,
            fg=TEXT,
            bg=PANEL,
            font=("Segoe UI", 10),
            wraplength=410,
            justify="left",
        ).pack(anchor="w", pady=3)

        right = tk.Frame(content, bg="#202F49")
        right.grid(row=0, column=1, sticky="nsew", padx=(10, 18), pady=14)
        self.render_challenge(right)

    def render_challenge(self, parent):
        """Draw answer controls appropriate to the active challenge type."""
        level = self.game.current_level()
        challenge = level.challenge
        for widget in parent.winfo_children():
            widget.destroy()

        tk.Label(
            parent,
            text="CHALLENGE",
            fg=MUTED,
            bg="#202F49",
            font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w", padx=14, pady=(12, 4))
        tk.Label(
            parent,
            text=challenge.question,
            fg=TEXT,
            bg="#202F49",
            font=("Segoe UI", 12, "bold"),
            wraplength=400,
            justify="left",
        ).pack(anchor="w", padx=14, pady=(0, 12))
        hint_area = tk.Frame(parent, bg="#202F49")
        hint_area.pack(fill="x", padx=14, pady=(0, 8))
        self.hint_button = tk.Button(
            hint_area,
            text="Show hint",
            command=self.toggle_hint,
            bg=PANEL,
            fg=GOLD,
            activebackground=LOCKED,
            bd=0,
            padx=10,
            pady=5,
        )
        self.hint_button.pack(anchor="w")
        self.hint_label = tk.Label(
            hint_area,
            text=f"Hint: {challenge.hint}",
            fg=GOLD,
            bg="#202F49",
            font=("Segoe UI", 9),
            wraplength=400,
            justify="left",
        )

        self.feedback = tk.Label(
            parent,
            text="",
            fg=MUTED,
            bg="#202F49",
            font=("Segoe UI", 9),
            wraplength=400,
            justify="left",
        )
        self.feedback.pack(anchor="w", padx=14, pady=(8, 2), fill="x")

        if challenge.kind in ("multiple_choice", "matching"):
            self.challenge_answer = tk.StringVar(value="")
            for answer in challenge.answers:
                tk.Radiobutton(
                    parent,
                    text=answer,
                    variable=self.challenge_answer,
                    value=answer,
                    fg=TEXT,
                    bg="#202F49",
                    selectcolor=PANEL,
                    activebackground="#202F49",
                    activeforeground=TEXT,
                    font=("Segoe UI", 10),
                    wraplength=380,
                    anchor="w",
                    justify="left",
                ).pack(anchor="w", padx=14, pady=2)
            tk.Button(
                parent,
                text="Submit Answer",
                command=self.submit_choice,
                bg=CURRENT,
                fg="#082F49",
                font=("Segoe UI", 10, "bold"),
                bd=0,
                padx=12,
                pady=7,
            ).pack(anchor="w", padx=14, pady=10)
        else:
            self.order_items = list(challenge.answers)
            self.order_list = tk.Listbox(
                parent,
                height=len(challenge.answers),
                font=("Segoe UI", 11),
                bg=PANEL,
                fg=TEXT,
                selectbackground=CURRENT,
                selectforeground="#082F49",
                activestyle="none",
            )
            self.order_list.pack(fill="x", padx=14, pady=4)
            self.refresh_order_list()
            controls = tk.Frame(parent, bg="#202F49")
            controls.pack(anchor="w", padx=14, pady=8)
            tk.Button(
                controls,
                text="Move Up",
                command=lambda: self.move_order(-1),
                bg=PANEL,
                fg=TEXT,
                bd=0,
                padx=8,
                pady=6,
            ).pack(side="left", padx=(0, 6))
            tk.Button(
                controls,
                text="Move Down",
                command=lambda: self.move_order(1),
                bg=PANEL,
                fg=TEXT,
                bd=0,
                padx=8,
                pady=6,
            ).pack(side="left", padx=(0, 6))
            tk.Button(
                controls,
                text="Submit",
                command=self.submit_order,
                bg=CURRENT,
                fg="#082F49",
                font=("Segoe UI", 10, "bold"),
                bd=0,
                padx=12,
                pady=6,
            ).pack(side="left")

    def toggle_hint(self):
        """Show or hide the current challenge's optional guidance."""
        if self.hint_label.winfo_manager():
            self.hint_label.pack_forget()
            self.hint_button.configure(text="Show hint")
            return
        self.hint_label.pack(anchor="w", pady=(6, 0))
        self.hint_button.configure(text="Hide hint")

    def refresh_order_list(self):
        """Refresh visible ordering-puzzle items after a move."""
        self.order_list.delete(0, tk.END)
        for item in self.order_items:
            self.order_list.insert(tk.END, item)

    def move_order(self, direction):
        """Move the selected ordering-puzzle item one position."""
        selection = self.order_list.curselection()
        if not selection:
            self.feedback.configure(text="Select an item first.", fg=GOLD)
            return
        index = selection[0]
        new_index = index + direction
        if new_index < 0 or new_index >= len(self.order_items):
            return
        self.order_items[index], self.order_items[new_index] = (
            self.order_items[new_index],
            self.order_items[index],
        )
        self.refresh_order_list()
        self.order_list.selection_set(new_index)

    def submit_choice(self):
        """Validate a selected multiple-choice or matching answer."""
        answer = self.challenge_answer.get()
        if not answer:
            self.feedback.configure(
                text="Choose one answer before submitting.", fg=GOLD
            )
            return
        correct, points, feedback = self.game.submit_answer(answer)
        if correct:
            self.complete_correctly(points, feedback)
        else:
            self.feedback.configure(text=feedback, fg="#FCA5A5")

    def submit_order(self):
        """Validate the player's current ordering of challenge items."""
        correct, points, feedback = self.game.submit_answer(list(self.order_items))
        if correct:
            self.complete_correctly(points, feedback)
        else:
            self.feedback.configure(text=feedback, fg="#FCA5A5")

    def complete_correctly(self, points, feedback):
        """Animate a correct solution, then show completion or victory."""
        level_index = self.game.player.current_stage
        if level_index == len(self.game.levels) - 1:
            destination = level_index
            self.map.animate_to(destination, self.show_victory)
        else:
            destination = level_index + 1
            self.map.animate_to(
                destination, lambda: self.show_completion(points, feedback)
            )

    def show_completion(self, points, feedback):
        """Show earned points and the completed stage's learning summary."""
        level = self.game.levels[self.game.player.current_stage]
        self.game.advance()
        self.clear_shell()

        card = tk.Frame(self.shell, bg=PANEL)
        card.place(relx=0.5, rely=0.5, anchor="center", width=620, height=480)
        tk.Label(
            card,
            text="STAGE COMPLETE",
            fg=COMPLETED,
            bg=PANEL,
            font=("Segoe UI", 11, "bold"),
        ).pack(pady=(30, 8))
        tk.Label(
            card, text=level.title, fg=TEXT, bg=PANEL, font=("Segoe UI", 24, "bold")
        ).pack(pady=(0, 8))
        tk.Label(
            card,
            text=f"+{points} points",
            fg=GOLD,
            bg=PANEL,
            font=("Segoe UI", 16, "bold"),
        ).pack(pady=(0, 18))
        tk.Label(
            card,
            text="What You Learned",
            fg=CURRENT,
            bg=PANEL,
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w", padx=70)
        tk.Label(
            card,
            text=level.learned,
            fg=TEXT,
            bg=PANEL,
            font=("Segoe UI", 11),
            wraplength=480,
            justify="left",
        ).pack(anchor="w", padx=70, pady=(6, 12))
        tk.Label(
            card,
            text="Correct-answer explanation",
            fg=MUTED,
            bg=PANEL,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", padx=70)
        tk.Label(
            card,
            text=feedback,
            fg=TEXT,
            bg=PANEL,
            font=("Segoe UI", 10),
            wraplength=480,
            justify="left",
        ).pack(anchor="w", padx=70, pady=(4, 18))
        tk.Button(
            card,
            text="Continue",
            command=self.show_gameplay,
            bg=CURRENT,
            fg="#082F49",
            font=("Segoe UI", 12, "bold"),
            bd=0,
            padx=24,
            pady=9,
        ).pack(pady=8)

    def show_victory(self):
        """Display the final score, challenge count, and educational recap."""
        self.clear_shell()
        card = tk.Frame(self.shell, bg=PANEL)
        card.place(relx=0.5, rely=0.5, anchor="center", width=660, height=540)
        tk.Label(
            card,
            text="JOURNEY COMPLETE!",
            fg=COMPLETED,
            bg=PANEL,
            font=("Segoe UI", 28, "bold"),
        ).pack(pady=(28, 8))
        tk.Label(
            card,
            text="From Prompt to Possibility",
            fg=GOLD,
            bg=PANEL,
            font=("Segoe UI", 14),
        ).pack(pady=(0, 16))
        tk.Label(
            card,
            text=f"Final score: {self.game.player.score}",
            fg=TEXT,
            bg=PANEL,
            font=("Segoe UI", 18, "bold"),
        ).pack(pady=6)
        tk.Label(
            card,
            text=f"Challenges completed: {len(self.game.player.completed_challenges)} / 6",
            fg=MUTED,
            bg=PANEL,
            font=("Segoe UI", 11),
        ).pack(pady=(4, 14))

        summary = (
            "Your token traveled through tokenization, embeddings and position, self-attention, "
            "repeated transformer blocks, next-token probabilities, and autoregressive generation. "
            "The response emerged step by step; a single token was not acting alone."
        )
        tk.Label(
            card,
            text=summary,
            fg=TEXT,
            bg=PANEL,
            font=("Segoe UI", 10),
            wraplength=520,
            justify="center",
        ).pack(pady=10)
        tk.Button(
            card,
            text="Restart Game",
            command=self.start_game,
            bg=CURRENT,
            fg="#082F49",
            font=("Segoe UI", 12, "bold"),
            bd=0,
            padx=24,
            pady=9,
        ).pack(pady=(18, 8))
        tk.Button(
            card,
            text="Exit",
            command=self.root.destroy,
            bg="#7F1D1D",
            fg=TEXT,
            font=("Segoe UI", 11, "bold"),
            bd=0,
            padx=24,
            pady=8,
        ).pack(pady=6)

    def review_stage(self, index):
        """Return to the current stage or explain a completed stage."""
        level = self.game.levels[index]
        current_index = self.game.player.current_stage
        if index == current_index:
            self.show_gameplay()
            return
        if not self.game.player.is_stage_complete(level.stage_id):
            messagebox.showinfo("Locked Stage", "Complete previous stages to unlock.")
            return

        concepts = []
        for i in range(index + 1):
            concepts.append(
                f"- {self.game.levels[i].name}: {self.game.levels[i].learned}"
            )
        messagebox.showinfo(
            level.title,
            f"{level.name}\n\nConcept: {level.technical}\n\n"
            "Previously learned concepts:\n" + "\n".join(concepts),
        )
