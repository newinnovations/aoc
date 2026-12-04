#!/usr/bin/env python3

import sys


def min_instructions(barcode: str) -> int:
    """Return the shortest repeating instruction sequence matching known colors."""
    length = len(barcode)
    for period in range(1, length + 1):
        colors = [None] * period
        for index, color in enumerate(barcode):
            if color == "?":
                continue
            slot = index % period
            if colors[slot] is not None and colors[slot] != color:
                break
            colors[slot] = color
        else:
            return period
    raise ValueError("a barcode must contain at least one character")


def solve(barcodes: list[str]) -> int:
    return sum(min_instructions(barcode) for barcode in barcodes)


if __name__ == "__main__":
    barcodes = [line.strip() for line in sys.stdin if line.strip()]
    print(solve(barcodes))
