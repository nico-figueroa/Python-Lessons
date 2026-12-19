"""Player state for A Token's Journey."""


class Player:
    """Track score, attempts, completed challenges, and current stage."""

    def __init__(self):
        """Initialize all player progress using the reset operation."""
        self.reset()

    def reset(self):
        """Clear score and progress so a new journey can begin."""
        self.score = 0
        self.completed_stages = set()
        self.completed_challenges = set()
        self.attempts = {}
        self.current_stage = 0

    def attempt_count(self, challenge_id):
        """Return how many times the player has answered a challenge."""
        return self.attempts.get(challenge_id, 0)

    def record_attempt(self, challenge_id):
        """Increment the attempt counter for the specified challenge."""
        self.attempts[challenge_id] = self.attempt_count(challenge_id) + 1

    def award_challenge(self, challenge_id):
        """Award a challenge once, with fewer points after a retry."""
        if challenge_id in self.completed_challenges:
            return 0
        self.completed_challenges.add(challenge_id)
        points = 100 if self.attempt_count(challenge_id) == 1 else 50
        self.score += points
        return points

    def complete_stage(self, stage_id, challenge_id):
        """Mark a stage complete and award its challenge's points."""
        points = self.award_challenge(challenge_id)
        self.completed_stages.add(stage_id)
        return points

    def is_stage_complete(self, stage_id):
        """Return whether the player has completed the specified stage."""
        return stage_id in self.completed_stages
