#!/usr/bin/env python3

known = dict()
offsets = list()
between = list()
unknown = set()
with open(0) as f:
    for line in f:
        parts = line.strip().split()
        if "at" in parts:
            node = parts[0]
            coords = tuple(map(int, parts[3].split(",")))
            known[node] = coords
        elif "from" in parts:
            node, base = parts[0], parts[4]
            offset = tuple(map(int, parts[2].split(",")))
            offsets.append((node, base, offset))
            unknown.update([node, base])
        elif "between" in parts:
            start, middle, end = parts[3], parts[0], parts[5]
            between.append((start, middle, end))
            unknown.update([start, middle, end])
        else:
            raise ValueError(f"Unrecognized line format: {line}")


while True:
    resolved = set()
    for u in unknown:
        if u in known:
            resolved.add(u)
            continue
        for node, base, offset in offsets:
            if node == u and base in known:
                known[u] = tuple(known[base][i] + offset[i] for i in range(2))
                resolved.add(u)
                break
            elif base == u and node in known:
                known[u] = tuple(known[node][i] - offset[i] for i in range(2))
                resolved.add(u)
                break
        for a, b, c in between:
            if a == u and b in known and c in known:
                known[u] = tuple((2 * known[b][i] - known[c][i]) for i in range(2))
                resolved.add(u)
                break
            elif b == u and a in known and c in known:
                known[u] = tuple((known[a][i] + known[c][i]) // 2 for i in range(2))
                resolved.add(u)
                break
            elif c == u and a in known and b in known:
                known[u] = tuple((2 * known[b][i] - known[a][i]) for i in range(2))
                resolved.add(u)
                break
    unknown -= resolved
    if not resolved:
        break

shovel = known["SHOVEL"]

print(f"{shovel[0]},{shovel[1]}")
