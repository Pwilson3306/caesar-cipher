#!/usr/bin/env python3
import sys


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(1)

    shift = int(sys.argv[1]) % 26

    raw = "".join(sys.stdin).upper()

    letters = []
    for ch in raw:
        if "A" <= ch <= "Z":
            letters.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))

    encoded = "".join(letters)
    blocks = [encoded[i : i + 5] for i in range(0, len(encoded), 5)]

    for i in range(0, len(blocks), 10):
        print(" ".join(blocks[i : i + 10]))


if __name__ == "__main__":
    main()

