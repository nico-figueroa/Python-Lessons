import unittest

from game import Game


class GameLogicTests(unittest.TestCase):
    """Verify progression, scoring, retry, and restart behavior."""

    def setUp(self):
        """Give each test an independent fresh game."""
        self.game = Game()

    def test_all_stages_and_challenges_exist(self):
        """Ensure six stages expose all supported challenge styles."""
        self.assertEqual(len(self.game.levels), 6)
        self.assertEqual(
            [level.challenge.kind for level in self.game.levels],
            [
                "multiple_choice",
                "matching",
                "multiple_choice",
                "ordering",
                "multiple_choice",
                "ordering",
            ],
        )

    def test_first_attempt_scores_one_hundred(self):
        """Award the full score for a challenge's first correct attempt."""
        answer = self.game.current_level().challenge.correct
        correct, points, _ = self.game.submit_answer(answer)
        self.assertTrue(correct)
        self.assertEqual(points, 100)
        self.assertEqual(self.game.player.score, 100)

    def test_retry_scores_fifty(self):
        """Award retry points after an incorrect answer."""
        challenge = self.game.current_level().challenge
        correct, _, _ = self.game.submit_answer("invalid")
        self.assertFalse(correct)
        correct, points, _ = self.game.submit_answer(challenge.correct)
        self.assertTrue(correct)
        self.assertEqual(points, 50)
        self.assertEqual(self.game.player.score, 50)

    def test_duplicate_completion_does_not_award_again(self):
        """Prevent repeated submissions from duplicating challenge points."""
        challenge = self.game.current_level().challenge
        self.game.submit_answer(challenge.correct)
        correct, points, _ = self.game.submit_answer(challenge.correct)
        self.assertTrue(correct)
        self.assertEqual(points, 0)
        self.assertEqual(self.game.player.score, 100)

    def test_incorrect_answer_does_not_advance(self):
        """Keep the player at the current stage after an incorrect answer."""
        before = self.game.player.current_stage
        correct, _, _ = self.game.submit_answer("invalid")
        self.assertFalse(correct)
        self.assertEqual(self.game.player.current_stage, before)

    def test_transformation_forge_hint_matches_valid_order(self):
        """Ensure the Forge hint and the accepted sequence agree."""
        self.game.player.current_stage = 3
        challenge = self.game.current_level().challenge
        hint = challenge.hint.casefold()
        self.assertIn("self-attention", hint)
        self.assertIn("residual connection", hint)
        self.assertIn("normalization", hint)
        self.assertIn("feed-forward transform", hint)
        correct, points, _ = self.game.submit_answer(challenge.correct)
        self.assertTrue(correct)
        self.assertEqual(points, 100)

    def test_full_journey(self):
        """Verify that solving all six challenges completes the journey."""
        while self.game.player.current_stage < len(self.game.levels):
            level = self.game.current_level()
            correct, _, _ = self.game.submit_answer(level.challenge.correct)
            self.assertTrue(correct)
            if self.game.player.current_stage == len(self.game.levels) - 1:
                break
            self.game.advance()
        self.assertEqual(len(self.game.player.completed_stages), 6)
        self.assertEqual(self.game.player.score, 600)

    def test_locked_stages_cannot_be_visited(self):
        """Keep later stages locked until their prerequisites are completed."""
        self.assertTrue(self.game.can_visit(0))
        self.assertFalse(self.game.can_visit(1))
        self.game.submit_answer(self.game.current_level().challenge.correct)
        self.assertTrue(self.game.player.is_stage_complete("prompt"))
        self.assertTrue(self.game.can_visit(0))

    def test_reset_clears_progress(self):
        """Clear stage completion, challenge attempts, and score on restart."""
        self.game.submit_answer(self.game.current_level().challenge.correct)
        self.game.reset()
        self.assertEqual(self.game.player.score, 0)
        self.assertEqual(self.game.player.current_stage, 0)
        self.assertEqual(len(self.game.player.completed_stages), 0)
        self.assertEqual(len(self.game.player.completed_challenges), 0)
        self.assertEqual(len(self.game.player.attempts), 0)


if __name__ == "__main__":
    unittest.main()
