"""Launch A Token's Journey."""

import tkinter as tk

from ui import GameUI


def main():
    """Create the Tk root window and start the event loop."""
    root = tk.Tk()
    GameUI(root)
    root.protocol("WM_DELETE_WINDOW", root.destroy)
    root.mainloop()


if __name__ == "__main__":
    main()
