"""User acceptance tests for the bowling game (test plan section 9).

Plays each UAT scenario as a complete game and checks the final score.
Run from the project folder:  python uat/acceptance_tests.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bowling_game import BowlingGame

SCENARIOS = [
    ("UAT01", "F07 open frames", [4, 5] * 10, 90),
    ("UAT02", "F08 spare", [5, 5, 3, 4] + [0] * 16, 20),
    ("UAT03", "F09 strike (brief example)", [10, 3, 6] + [0] * 16, 28),
    ("UAT04", "F10 consecutive strikes (brief example)", [10, 10, 4, 2] + [0] * 14, 46),
    ("UAT05", "F12, F15 strike in 10th frame", [0] * 18 + [10, 5, 3], 18),
    ("UAT06", "F13, F15 spare in 10th frame", [0] * 18 + [4, 6, 7], 17),
    ("UAT07", "F14 open 10th frame", [0] * 18 + [4, 3], 7),
    ("UAT08", "F11, F16 perfect game", [10] * 12, 300),
    ("UAT09", "F01-F15 full example game",
     [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8], 190),
    ("UAT10", "F03 one point per pin (gutter game)", [0] * 20, 0),
]


def main():
    """Run every scenario and print PASS or FAIL with the score."""
    passed = 0
    for uat_id, rule, rolls, expected in SCENARIOS:
        game = BowlingGame()
        for pins in rolls:
            game.roll(pins)
        actual = game.score()
        result = "PASS" if actual == expected else "FAIL"
        passed += result == "PASS"
        print(f"{uat_id} | {rule} | expected {expected} | actual {actual} | {result}")
    print(f"{passed} of {len(SCENARIOS)} UAT scenarios passed")
    print("UAT11 | F27 multiplayer | not supported - known limitation")


if __name__ == "__main__":
    main()
