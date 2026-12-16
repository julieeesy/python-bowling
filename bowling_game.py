"""
Bowling Game Implementation
A module for calculating bowling game scores.
"""

MAX_PINS = 10
FRAMES_PER_GAME = 10

class BowlingGame:
    """
    Scores a single player's game of 10-pin bowling.

    Record each ball with roll(), then call score() for the total.
    Invalid rolls (bad values, impossible frames, or rolls after the
    game has finished) raise ValueError.
    """

    def __init__(self):
        """
        Start a new, empty game.

        Attributes:
            rolls: List of pins knocked down by each roll, in order
            current_roll: Number of rolls made so far
        """
        self.rolls = []
        self.current_roll = 0

    def roll(self, pins):
        """
        Records a roll in the game.

        Args:
            pins: Number of pins knocked down in this roll
        """
        if isinstance(pins, bool) or not isinstance(pins, int):
            raise ValueError("Pins must be a whole number.")
        if pins < 0 or pins > 10:
            raise ValueError("Pins must be between 0 and 10.")
        if self.is_game_complete():
            raise ValueError("The game is already complete.")
        if self.is_game_complete():
            raise ValueError("The game is already complete.")
        frame, current = self._current_frame()
        if len(current) == 1 and current[0] != 10 and current[0] + pins > 10:
            raise ValueError("A frame can't have more than 10 pins.")
        if frame == 10 and len(current) == 2 and current[0] == 10 \
                and current[1] != 10 and current[1] + pins > 10:
            raise ValueError("A frame can't have more than 10 pins.")
        self.rolls.append(pins)
        self.current_roll += 1

    def score(self):
        """
        Calculate the total score for the game so far.

        Strikes and spares include their bonus rolls. An unfinished game
        returns the score of the rolls made so far.

        Returns:
            The total score as an int (0 to 300)
        """
        score = 0
        roll_index = 0

        for frame in range(10):
            if roll_index >= len(self.rolls):
                break
            score += self._frame_points(roll_index)
            if self._is_strike(roll_index):
                roll_index += 1
            else:
                roll_index += 2

        return score

    def _is_strike(self, roll_index):
        """
        Check if the roll at roll_index is a strike.

        Args:
            roll_index: Index of the roll to check

        Returns:
            True if the roll is a strike, False otherwise
        """
        return roll_index < len(self.rolls) and self.rolls[roll_index] == 10

    def _is_spare(self, roll_index):
        """
        Check if the rolls at roll_index and roll_index + 1 form a spare.

        Args:
            roll_index: Index of the first roll in a frame

        Returns:
            True if the rolls form a spare, False otherwise
        """
        return roll_index + 1 < len(self.rolls) and self.rolls[roll_index] + self.rolls[roll_index + 1] == 10

    def _strike_bonus(self, roll_index):
        """
        Calculate the bonus for a strike.

        Args:
            roll_index: Index of the strike roll

        Returns:
            The value of the next two rolls after the strike
        """
        return self._roll_at(roll_index + 1) + self._roll_at(roll_index + 2)

    def _spare_bonus(self, roll_index):
        """
        Calculate the bonus for a spare.

        Args:
            roll_index: Index of the first roll in a spare

        Returns:
            The value of the roll after the spare
        """
        return self._roll_at(roll_index + 2)
    
    def _roll_at(self, index):
        """
        Return the pins knocked down by the roll at index, or 0 if that roll
        hasn't happened yet.
        """
        if index < len(self.rolls):
            return self.rolls[index]
        return 0
    
    def _frame_points(self, roll_index):
        """
        Calculate the points for one frame.

        Args:
            roll_index: Index of the first roll in the frame

        Returns:
            The frame's score, including any strike or spare bonus
        """
        if self._is_strike(roll_index):
            return 10 + self._strike_bonus(roll_index)
        if self._is_spare(roll_index):
            return 10 + self._spare_bonus(roll_index)
        return self._roll_at(roll_index) + self._roll_at(roll_index + 1)

    def _current_frame(self):
        """
        Work out which frame the game is up to.

        Returns:
            A tuple of (frame number, list of rolls made so far in that frame)
        """
        index = 0
        frame = 1
        while frame < 10 and index < len(self.rolls):
            if self.rolls[index] == 10:
                index += 1
            elif index + 1 < len(self.rolls):
                index += 2
            else:
                return frame, self.rolls[index:]
            frame += 1
        if frame < 10:
            return frame, []
        return 10, self.rolls[index:]

    def is_game_complete(self):
        """
        Check whether the game has finished.

        Returns:
            True once all 10 frames, including any 10th-frame bonus rolls,
            have been rolled. False otherwise.
        """
        frame, tenth = self._current_frame()
        if frame < 10 or len(tenth) < 2:
            return False
        if tenth[0] == 10 or tenth[0] + tenth[1] == 10:
            return len(tenth) >= 3
        return True
    