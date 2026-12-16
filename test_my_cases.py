"""My own unit tests for BowlingGame.

These cover test plan cases that the supplied test suite doesn't:
T02, T05, T06, T11, T13 and T14.
"""
import unittest
from bowling_game import BowlingGame


class TestMyCases(unittest.TestCase):
    """Extra test cases written from the test plan (section 8)."""

    def setUp(self):
        """Start each test with a new game."""
        self.game = BowlingGame()

    def roll_all(self, rolls):
        """Roll every value in the list, in order."""
        for pins in rolls:
            self.game.roll(pins)

    def test_t02_open_frames_count_both_rolls(self):
        """T02 (F06, F07): 4 then 5 in every frame scores 90."""
        self.roll_all([4, 5] * 10)
        self.assertEqual(self.game.score(), 90)

    def test_t05_two_strikes_in_a_row(self):
        """T05 (F07, F09, F10): strike, strike, 4, 2 scores 46 (brief's example)."""
        self.roll_all([10, 10, 4, 2] + [0] * 14)
        self.assertEqual(self.game.score(), 46)

    def test_t06_single_strike(self):
        """T06 (F04, F07, F09): strike then 3, 6 scores 28 (brief's example)."""
        self.roll_all([10, 3, 6] + [0] * 16)
        self.assertEqual(self.game.score(), 28)

    def test_t11_impossible_frame_rejected(self):
        """T11 (F21): a 6 then a 5 in one frame is rejected."""
        self.game.roll(6)
        with self.assertRaises(ValueError):
            self.game.roll(5)
            
    def test_t13_unfinished_game_returns_score_so_far(self):
        """T13 (F23): a game with only one roll of 5 scores 5 without crashing."""
        self.roll_all([5])
        self.assertEqual(self.game.score(), 5)

    def test_t14_roll_after_game_end_rejected(self):
        """T14 (F26): a 13th roll after 12 strikes is rejected."""
        self.roll_all([10] * 12)
        with self.assertRaises(ValueError):
            self.game.roll(5)

if __name__ == "__main__":
    unittest.main()