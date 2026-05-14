import sys


def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1 and y == 1:
        print("o")
        return

    top_bottom = "o" if x == 1 else "o" + "-" * (x - 2) + "o"
    middle     = "|" if x == 1 else "|" + " " * (x - 2) + "|"

    print(top_bottom)
    for _ in range(y - 2):
        print(middle)
    if y > 1:
        print(top_bottom)
