#!/usr/bin/env python3

from collections import deque

MAX_DISPLAY = 9999


def handle_key(disp, key):
    if key == "[bksp]":
        return disp // 10
    elif key == "[oct]":
        new_disp = int(oct(disp)[2:])
    elif "->" in key:
        old, new = key[1], key[4]
        return int(str(disp).replace(old, new))
    elif "*" in key:
        new_disp = disp * int(key[2])
    elif "/" in key:
        return disp // int(key[2])
    else:
        new_disp = disp * 10 + int(key[1])

    if new_disp > MAX_DISPLAY:
        return disp

    return new_disp


with open(0) as f:
    keys = f.readline().strip().split()


seen = set()
d = deque([0])
while d:
    disp = d.popleft()
    if disp in seen:
        continue
    seen.add(disp)
    for key in keys:
        new_disp = handle_key(disp, key)
        if new_disp not in seen:
            d.append(new_disp)

print(sum(seen))
