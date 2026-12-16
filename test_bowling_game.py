"""
Unit Tests for Bowling Game
Test suite to verify the bowling game implementation.
"""

import unittest
from bowling_game import BowlingGame


class TestBowlingGame(unittest.TestCase):
    """Test cases for the BowlingGame class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.game = BowlingGame()
    
    def test_init(self):
        """Test that a new game is properly initialized."""
        self.assertEqual(self.game.rolls, [])
        self.assertEqual(self.game.current_roll, 0)
    
    def test_roll_valid_pins(self):
        """Test rolling valid pin counts."""
        self.game.roll(5)
        self.assertEqual(self.game.rolls, [5])
        self.assertEqual(self.game.current_roll, 1)
        
        self.game.roll(3)
        self.assertEqual(self.game.rolls, [5, 3])
        self.assertEqual(self.game.current_roll, 2)
    
    def test_roll_invalid_pins(self):
        """Test that invalid pin counts raise ValueError."""
        with self.assertRaises(ValueError):
            self.game.roll(-1)
        
        with self.assertRaises(ValueError):
            self.game.roll(11)
            
        with self.assertRaises(ValueError):
            self.game.roll("5")
    
    def test_gutter_game(self):
        """Test a game with all gutter balls (0 pins)."""
        self._roll_many(20, 0)
        self.assertEqual(self.game.score(), 0)
    
    def test_all_ones(self):
        """Test a game where every roll knocks down 1 pin."""
        self._roll_many(20, 1)
        self.assertEqual(self.game.score(), 20)
    
    def test_simple_spare(self):
        """Test a single spare followed by regular rolls."""
        self.game.roll(5)
        self.game.roll(5)  # Spare: 10 + next roll (3) = 13
        self.game.roll(3)
        self._roll_many(17, 0)  # Complete the game with zeros
        self.assertEqual(self.game.score(), 16)  # 13 + 3 + 0s
    
    def test_simple_strike(self):
        """Test a single strike followed by regular rolls."""
        self.game.roll(10)  # Strike: 10 + next two rolls (3+4) = 17
        self.game.roll(3)
        self.game.roll(4)
        self._roll_many(16, 0)  # Complete the game with zeros
        self.assertEqual(self.game.score(), 24)  # 17 + 7 + 0s
    
    def test_perfect_game(self):
        """Test a perfect game (all strikes)."""
        self._roll_many(12, 10)  # 12 strikes total
        self.assertEqual(self.game.score(), 300)
    
    def test_all_spares(self):
        """Test a game with all spares."""
        self._roll_many(21, 5)  # 21 rolls of 5 pins each
        self.assertEqual(self.game.score(), 150)
    
    def test_regular_game(self):
        """Test a regular game with no strikes or spares."""
        rolls = [3, 4, 2, 5, 1, 6, 4, 2, 8, 1, 7, 1, 5, 3, 2, 3, 4, 3, 2, 6]
        for pins in rolls:
            self.game.roll(pins)
        self.assertEqual(self.game.score(), 72)
    
    def test_mixed_game(self):
        """Test a mixed game with strikes, spares, and regular frames."""
        # Frame 1: Strike (10 + 3 + 6 = 19)
        self.game.roll(10)
        
        # Frame 2: 3, 6 (9)
        self.game.roll(3)
        self.game.roll(6)
        
        # Frame 3: Spare (10 + 8 = 18)
        self.game.roll(5)
        self.game.roll(5)
        
        # Frame 4: 8, 1 (9)
        self.game.roll(8)
        self.game.roll(1)
        
        # Frames 5-9: All strikes (5 strikes)
        self._roll_many(5, 10)
        
        # Frame 10: Strike, Strike, 8 (28)
        self.game.roll(10)
        self.game.roll(10)
        self.game.roll(8)
        
        # Expected: 19 + 9 + 18 + 9 + 30 + 29 + 28 + 28 + 28 + 28 = 233
        self.assertEqual(self.game.score(), 233)
    
    def test_tenth_frame_strike(self):
        """Test 10th frame with a strike."""
        self._roll_many(18, 0)  # Frames 1-9 all zeros
        self.game.roll(10)  # Strike in 10th
        self.game.roll(5)   # Bonus roll 1
        self.game.roll(3)   # Bonus roll 2
        self.assertEqual(self.game.score(), 18)  # 0 + 18 from 10th frame
    
    def test_tenth_frame_spare(self):
        """Test 10th frame with a spare."""
        self._roll_many(18, 0)  # Frames 1-9 all zeros
        self.game.roll(4)   # First roll in 10th
        self.game.roll(6)   # Spare in 10th
        self.game.roll(7)   # Bonus roll
        self.assertEqual(self.game.score(), 17)  # 0 + 17 from 10th frame
    
    def test_tenth_frame_no_bonus(self):
        """Test 10th frame with no strike or spare."""
        self._roll_many(18, 0)  # Frames 1-9 all zeros
        self.game.roll(4)   # First roll in 10th
        self.game.roll(3)   # Second roll in 10th (no spare)
        self.assertEqual(self.game.score(), 7)   # 0 + 7 from 10th frame
    
    def test_strikes_in_a_row(self):
        """Test consecutive strikes."""
        # Three strikes in a row
        self.game.roll(10)  # Frame 1: 10 + 10 + 10 = 30
        self.game.roll(10)  # Frame 2: 10 + 10 + 5 = 25
        self.game.roll(10)  # Frame 3: 10 + 5 + 2 = 17
        self.game.roll(5)
        self.game.roll(2)
        self._roll_many(12, 0)  # Complete remaining frames
        self.assertEqual(self.game.score(), 79)  # 30 + 25 + 17 + 7 + 0
    
    def test_spare_followed_by_strike(self):
        """Test a spare followed by a strike."""
        self.game.roll(5)
        self.game.roll(5)   # Spare: 10 + 10 = 20
        self.game.roll(10)  # Strike: 10 + 0 + 0 = 10
        self._roll_many(16, 0)  # Complete remaining frames
        self.assertEqual(self.game.score(), 30)  # 20 + 10 + 0
    
    def test_is_strike(self):
        """Test the _is_strike method."""
        self.game.roll(10)
        self.game.roll(5)
        self.game.roll(3)
        
        self.assertTrue(self.game._is_strike(0))
        self.assertFalse(self.game._is_strike(1))
        self.assertFalse(self.game._is_strike(2))
    
    def test_is_spare(self):
        """Test the _is_spare method."""
        self.game.roll(5)
        self.game.roll(5)   # Spare
        self.game.roll(3)
        self.game.roll(2)   # Not a spare
        
        self.assertTrue(self.game._is_spare(0))
        self.assertFalse(self.game._is_spare(2))
    
    def test_strike_bonus(self):
        """Test the _strike_bonus method."""
        self.game.roll(10)  # Strike
        self.game.roll(3)   # Next roll
        self.game.roll(4)   # Next roll
        
        self.assertEqual(self.game._strike_bonus(0), 7)
    
    def test_spare_bonus(self):
        """Test the _spare_bonus method."""
        self.game.roll(5)
        self.game.roll(5)   # Spare
        self.game.roll(8)   # Next roll
        
        self.assertEqual(self.game._spare_bonus(0), 8)
    
    def test_frame_points(self):
        """Test the _frame_points method."""
        self.game.roll(3)
        self.game.roll(4)
        
        self.assertEqual(self.game._frame_points(0), 7)
    
    def test_empty_game_score(self):
        """Test score calculation for an empty game."""
        self.assertEqual(self.game.score(), 0)
    
    def test_incomplete_game_score(self):
        """Test score calculation for an incomplete game."""
        self.game.roll(5)
        self.game.roll(3)
        self.game.roll(10)
        # Game is incomplete, but should still calculate available score
        result = self.game.score()
        self.assertIsInstance(result, int)
        self.assertTrue(result >= 0)
    
    def test_game_completion_check(self):
        """Test the is_game_complete method."""
        # Empty game is not complete
        self.assertFalse(self.game.is_game_complete())
        
        # Perfect game should be complete
        self._roll_many(12, 10)
        self.assertTrue(self.game.is_game_complete())
        
        # Reset and test gutter game
        self.game = BowlingGame()
        self._roll_many(20, 0)
        self.assertTrue(self.game.is_game_complete())
    
    def _roll_many(self, n, pins):
        """Helper method to roll the same number of pins multiple times."""
        for _ in range(n):
            self.game.roll(pins)


class TestBowlingGameScenarios(unittest.TestCase):
    """Additional test scenarios to ensure comprehensive coverage."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.game = BowlingGame()
    
    def test_example_game_from_spec(self):
        """Test the example game provided in the specification."""
        # This matches the example in the examples.py file
        rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]
        for pins in rolls:
            self.game.roll(pins)
        
        # Expected score as calculated in the example: 190
        self.assertEqual(self.game.score(), 190)
    
    def test_ninth_frame_strike_affects_tenth(self):
        """Test that a strike in the 9th frame properly uses 10th frame rolls."""
        # Frames 1-8: all zeros
        for _ in range(16):
            self.game.roll(0)
        
        # Frame 9: strike (10 + first two rolls of 10th frame)
        self.game.roll(10)
        
        # Frame 10: 5, 4 (no spare)
        self.game.roll(5)
        self.game.roll(4)
        
        # Expected: 0 (frames 1-8) + 19 (frame 9: 10+5+4) + 9 (frame 10: 5+4) = 28
        self.assertEqual(self.game.score(), 28)
    
    def test_ninth_frame_spare_affects_tenth(self):
        """Test that a spare in the 9th frame properly uses 10th frame first roll."""
        # Frames 1-8: all zeros
        for _ in range(16):
            self.game.roll(0)
        
        # Frame 9: spare
        self.game.roll(7)
        self.game.roll(3)
        
        # Frame 10: 6, 2
        self.game.roll(6)
        self.game.roll(2)
        
        # Expected: 0 (frames 1-8) + 16 (frame 9: 10+6) + 8 (frame 10: 6+2) = 24
        self.assertEqual(self.game.score(), 24)


if __name__ == '__main__':
    # Run the tests with verbose output
    unittest.main(verbosity=2)