"""Authoritative game-state management."""

from challenges import create_challenges
from levels import build_levels
from player import Player


class Game:
    """Manage authoritative player progress and stage challenge outcomes."""

    def __init__(self):
        """Create a fresh player and the game's six educational levels."""
        self.player = Player()
        self.levels = build_levels(create_challenges())
        self.animation_lock = False

    def reset(self):
        """Return the game and its animation guard to their initial state."""
        self.player.reset()
        self.animation_lock = False

    def current_level(self):
        """Return the level at the player's current progression index."""
        return self.levels[self.player.current_stage]

    def can_visit(self, stage_index):
        """Check whether a stage is current or has already been completed."""
        if stage_index == self.player.current_stage:
            return True
        if stage_index < len(self.levels):
            stage_id = self.levels[stage_index].stage_id
            if self.player.is_stage_complete(stage_id):
                return True
        return False

    def submit_answer(self, answer):
        """Record an attempt and return correctness, points, and feedback."""
        level = self.current_level()
        challenge = level.challenge
        if challenge.challenge_id in self.player.completed_challenges:
            return True, 0, "This challenge is already complete."

        self.player.record_attempt(challenge.challenge_id)
        if not challenge.validate(answer):
            return False, 0, "Not quite. Review the explanation and try again."

        points = self.player.complete_stage(
            level.stage_id,
            challenge.challenge_id,
        )
        feedback = f"{challenge.success_feedback} {challenge.explanation}"
        return True, points, feedback

    def advance(self):
        """Move to the next level unless the player is already at the end."""
        if self.player.current_stage >= len(self.levels) - 1:
            return False
        self.player.current_stage += 1
        return True

