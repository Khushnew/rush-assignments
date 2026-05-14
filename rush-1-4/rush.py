import sys


def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    # Degenerate cases: single row or single column → all B
    if y == 1 or x == 1:
        for _ in range(y):
            print("B" * x)
        return

    top_bottom = "A" + "B" * (x - 2) + "C"

    print(top_bottom)
    for _ in range(y - 2):
        print("B" + " " * (x - 2) + "B")
    print(top_bottom)
