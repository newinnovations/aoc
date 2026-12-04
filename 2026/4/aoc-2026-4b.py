#!/usr/bin/env python3


def check_barcode(barcode, n):
    seq = ["?"] * n
    for i, c in enumerate(barcode):
        if c == "?":
            continue
        pos = i % n
        if seq[pos] == "?":
            seq[pos] = c
        elif seq[pos] != c:
            return False
    return True


with open(0) as f:
    # Concatenate all lines into a single string
    barcode = "".join(line.strip() for line in f)

for n in range(1, 1 + len(barcode)):
    if check_barcode(barcode, n):
        print(n)
        break
