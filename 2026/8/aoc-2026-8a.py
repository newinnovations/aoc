#!/usr/bin/env python3

with open(0) as f:
    seed = f.readline().split()[1]
    start = int(f.readline().split()[2])
    length = int(f.readline().split()[2])

to_copy = 1
while len(seed) < start + length:
    seed += seed[to_copy - 1 : to_copy * 2 - 1][::-1]
    to_copy += 1

print(seed[start - 1 : start + length - 1])
