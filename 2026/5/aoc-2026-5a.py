#!/usr/bin/env python3

MAX_DISPLAY = 999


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


touched = set()
for k1 in keys:
    for k2 in keys:
        for k3 in keys:
            d = handle_key(0, k1)
            d = handle_key(d, k2)
            d = handle_key(d, k3)
            touched.add(d)

print(sum(touched))
