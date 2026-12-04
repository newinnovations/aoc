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
    # Read list of lines from standard input
    barcodes = [line.strip() for line in f]

total = 0
for barcode in barcodes:
    for n in range(1, 1 + len(barcode)):
        if check_barcode(barcode, n):
            total += n
            break

print(total)
