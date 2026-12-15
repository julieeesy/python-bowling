from bowling_game import BowlingGame

def run(name, rolls):
    game = BowlingGame()
    try:
        for pins in rolls:
            game.roll(pins)
        result = game.score()
    except Exception as e:
        result = type(e).__name__
    print(f"{name}: {result}")

run("T01", [1] * 20)
run("T02", [4, 5] * 10)
run("T03", [5] * 21)
run("T04", [10] * 12)
run("T05", [10, 10, 4, 2] + [0] * 14)
run("T06", [10, 3, 6] + [0] * 16)
run("T07a", [0] * 18 + [10, 5, 3])
run("T07b", [0] * 18 + [4, 6, 7])
run("T07c", [0] * 18 + [4, 3])
run("T08", [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8])
run("T09", [5, 5, 3] + [0] * 17)
run("T11", [6, 5] + [0] * 18)
run("T12", [])
run("T13", [5])
run("T14", [10] * 12 + [5])
