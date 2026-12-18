
# ============================================================
# MATRIX: AWAKENING
# An introductory object-oriented Python game
# ============================================================

class ResistanceFighter:
    """An awakened human attempting to escape the Matrix."""

    def __init__(self, name, health=100, focus=50):
        self.name = name
        self.health = health
        self.focus = focus
        self.detection = 20
        self.clues = 0

    def __repr__(self):
        return (
            f"ResistanceFighter(name={self.name}, health={self.health}, "
            f"focus={self.focus}, detection={self.detection}, clues={self.clues})"
        )

    def investigate(self):
        """Find a clue, but attract attention."""
        if self.clues < 3:
            self.clues += 1
            self.detection = min(100, self.detection + 20)
            print(f"{self.name} found a clue! ({self.clues}/3)")
        else:
            print("You already have all three clues.")

    def hide(self):
        """Lower detection at the cost of focus."""
        if self.focus >= 10:
            self.focus -= 10
            self.detection = max(0, self.detection - 30)
            print(f"{self.name} hides. Detection is now {self.detection}.")
        else:
            print("Not enough focus to hide.")

    def attack(self, agent):
        """Attack an Agent and reduce its health."""
        damage = 20
        agent.health = max(0, agent.health - damage)
        print(f"{self.name} attacks {agent.name} for {damage} damage!")

    def escape(self, agent):
        """Attempt to escape through the final exit."""
        if self.clues < 3:
            print("You must collect three clues before escaping.")
            return False

        if agent.health == 0:
            print("The Agent is defeated. You escape the Matrix!")
            return True

        if self.focus >= 30 and self.detection < 50:
            self.focus -= 30
            print("You outsmart the Agent and escape the Matrix!")
            return True

        print("The Agent blocks your escape. Fight or improve your strategy.")
        return False


class Agent:
    """A security program that hunts awakened humans."""

    def __init__(self, name, health=60, attack_power=15):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.alert_level = 1

    def __repr__(self):
        return (
            f"Agent(name={self.name}, health={self.health}, "
            f"attack_power={self.attack_power}, alert_level={self.alert_level})"
        )

    def scan(self, fighter):
        """Increase the fighter's detection level."""
        fighter.detection = min(100, fighter.detection + 15)
        print(
            f"{self.name} scans {fighter.name}. "
            f"Detection rises to {fighter.detection}."
        )

    def pursue(self, fighter):
        """Increase detection based on the Agent's alert level."""
        increase = 10 * self.alert_level
        fighter.detection = min(100, fighter.detection + increase)
        print(
            f"{self.name} pursues {fighter.name}. "
            f"Detection rises to {fighter.detection}."
        )

    def attack(self, fighter):
        """Damage the fighter."""
        damage = self.attack_power + (self.alert_level - 1) * 5
        fighter.health = max(0, fighter.health - damage)
        print(f"{self.name} attacks {fighter.name} for {damage} damage!")

    def reinforce(self):
        """Increase the Agent's alert level."""
        self.alert_level += 1
        print(
            f"{self.name} calls reinforcements! "
            f"Alert level: {self.alert_level}"
        )


# ============================================================
# GAME FUNCTIONS
# ============================================================


def show_status(fighter, agent):
    """Display the current game state."""
    print("\n--- STATUS ---")
    print(f"Name: {fighter.name}")
    print(f"Health: {fighter.health}")
    print(f"Focus: {fighter.focus}")
    print(f"Detection: {fighter.detection}")
    print(f"Clues: {fighter.clues}/3")
    print(f"Agent health: {agent.health}")


def combat(fighter, agent):
    """Simple turn-based combat against an Agent."""
    print(f"\n{agent.name} confronts you!")

    while fighter.health > 0 and agent.health > 0:
        print("\n1. Attack")
        print("2. Retreat")
        choice = input("Choose: ")

        if choice == "1":
            fighter.attack(agent)

            if agent.health > 0:
                agent.attack(fighter)

        elif choice == "2":
            agent.pursue(fighter)
            print("You retreat from combat.")
            break

        else:
            print("Invalid choice. Try again.")

    if agent.health == 0:
        print(f"{agent.name} has been defeated!")


def play_game():
    """Run the main Matrix escape game."""
    print("\nWELCOME TO MATRIX: AWAKENING")
    print("The world around you is a simulation.")
    print("Find three clues and reach the exit before the Agents capture you.")

    name = input("\nEnter your character's name: ").strip()

    if not name:
        name = "Neo"

    player = ResistanceFighter(name)
    patrol_agent = Agent("Agent Jones")
    final_agent = Agent("Agent Smith", health=100, attack_power=20)

    while player.health > 0 and player.detection < 100:
        show_status(player, final_agent)

        print("\n--- ACTIONS ---")
        print("1. Investigate")
        print("2. Hide")
        print("3. Confront patrol Agent")
        print("4. Approach the exit")
        print("5. Quit")

        choice = input("Choose an action: ")

        if choice == "1":
            player.investigate()

            if patrol_agent.health > 0:
                patrol_agent.scan(player)

        elif choice == "2":
            player.hide()

        elif choice == "3":
            if patrol_agent.health > 0:
                combat(player, patrol_agent)
            else:
                print("The patrol Agent has already been defeated.")

        elif choice == "4":
            if player.clues < 3:
                print("You haven't found enough clues yet.")
            else:
                print("\nAgent Smith guards the exit.")
                print("1. Attempt strategic escape")
                print("2. Fight Agent Smith")

                exit_choice = input("Choose: ")

                if exit_choice == "1":
                    if player.escape(final_agent):
                        return

                elif exit_choice == "2":
                    combat(player, final_agent)

                    if player.health > 0 and player.escape(final_agent):
                        return

                else:
                    print("Invalid choice.")

        elif choice == "5":
            print("You disconnect from the game.")
            return

        else:
            print("Invalid choice.")

    if player.health == 0:
        print("\nGAME OVER: You were defeated by the Agents.")
    else:
        print("\nGAME OVER: Detection reached 100. The Agents captured you.")


# ============================================================
# CLASS TESTS
# ============================================================


def test_classes():
    """Test both instances of each class and their methods."""
    print("\n--- TESTING CLASSES ---")

    neo = ResistanceFighter("Neo")
    trinity = ResistanceFighter("Trinity")

    smith = Agent("Smith")
    jones = Agent("Jones")

    print("\nInitial objects:")
    print(neo)
    print(trinity)
    print(smith)
    print(jones)

    print("\nTesting Fighter methods:")
    neo.investigate()
    trinity.investigate()

    neo.hide()
    trinity.hide()

    neo.attack(smith)
    trinity.attack(jones)

    neo.escape(smith)
    trinity.escape(jones)

    print("\nTesting Agent methods:")
    smith.scan(neo)
    jones.scan(trinity)

    smith.pursue(neo)
    jones.pursue(trinity)

    smith.attack(neo)
    jones.attack(trinity)

    smith.reinforce()
    jones.reinforce()

    print("\nFinal objects:")
    print(neo)
    print(trinity)
    print(smith)
    print(jones)


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================


def main():
    print("MATRIX: AWAKENING")
    print("1. Play game")
    print("2. Test classes")

    choice = input("Choose an option: ")

    if choice == "1":
        play_game()
    elif choice == "2":
        test_classes()
    else:
        print("Invalid option.")


if __name__ == "__main__":
    main()