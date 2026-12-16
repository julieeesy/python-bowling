"""
Bowling Game Implementation
A module for calculating bowling game scores.
"""


class BowlingGame:
    def __init__(self):
        # Initialize a new game with 10 frames
        # Each frame has up to 2 rolls (except the 10th frame which can have 3)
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
        """Calculate the score for the current game."""
        score = 0
        frame_index = 0

        for frame in range(10):
            if frame_index >= len(self.rolls):
                break
            if self._is_strike(frame_index):
                # Strike
                score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):
                # Spare
                score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:
                # Open frame
                score += self._roll_at(frame_index) + self._roll_at(frame_index + 1)
                frame_index += 2

        return score

    def _is_strike(self, frame_index):
        """
        Check if the roll at frame_index is a strike.

        Args:
            frame_index: Index of the roll to check

        Returns:
            True if the roll is a strike, False otherwise
        """
        return frame_index < len(self.rolls) and self.rolls[frame_index] == 10

    def _is_spare(self, frame_index):
        """
        Check if the rolls at frame_index and frame_index + 1 form a spare.

        Args:
            frame_index: Index of the first roll in a frame

        Returns:
            True if the rolls form a spare, False otherwise
        """
        return frame_index + 1 < len(self.rolls) and self.rolls[frame_index] + self.rolls[frame_index + 1] == 10

    def _strike_bonus(self, frame_index):
        """
        Calculate the bonus for a strike.

        Args:
            frame_index: Index of the strike roll

        Returns:
            The value of the next two rolls after the strike
        """
        return self._roll_at(frame_index + 1) + self._roll_at(frame_index + 2)

    def _spare_bonus(self, frame_index):
        """
        Calculate the bonus for a spare.

        Args:
            frame_index: Index of the first roll in a spare

        Returns:
            The value of the roll after the spare
        """
        return self._roll_at(frame_index + 2)
    
    def _roll_at(self, index):
        """
        Return the pins knocked down by the roll at index, or 0 if that roll
        hasn't happened yet.
        """
        if index < len(self.rolls):
            return self.rolls[index]
        return 0
    
    def _frame_points(self, frame_index):
        """
        Calculate the points for one frame.

        Args:
            frame_index: Index of the first roll in the frame

        Returns:
            The frame's score, including any strike or spare bonus
        """
        if self._is_strike(frame_index):
            return 10 + self._strike_bonus(frame_index)
        if self._is_spare(frame_index):
            return 10 + self._spare_bonus(frame_index)
        return self._roll_at(frame_index) + self._roll_at(frame_index + 1)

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
    