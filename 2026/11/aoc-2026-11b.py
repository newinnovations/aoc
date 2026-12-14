#!/usr/bin/env python3

LT, GT = -1, 1

# Read and parse the rules from input (a bit more formal than we did in part 1)
with open(0) as f:
    rules = []
    for line in f:
        parts = line.strip().split()
        if parts[3] == "+":
            if parts[2] == "acc":
                mul, add = 1, int(parts[4])
            else:  # parts[4] == "acc":
                mul, add = 1, int(parts[2])
        elif parts[3] == "-":
            if parts[2] == "acc":
                mul, add = 1, -int(parts[4])
            else:  # parts[4] == "acc":
                mul, add = -1, int(parts[2])
        else:
            raise ValueError(f"Unexpected operator: {parts[3]}")

        if len(parts) == 9:
            if parts[7] == ">":
                condition = (GT, int(parts[8]))
            else:
                condition = (LT, int(parts[8]))
        else:
            condition = None

        rules.append((mul, add, condition))

# Part 1 with the new rule format
# acc = 2026
# for mul, add, condition in rules:
#     if condition and not condition[0] * acc > condition[0] * condition[1]:
#         continue
#     acc = mul * acc + add
# print(acc)


# Ranges here are [start, finish)  [10,20) and [20,30) touch but do not overlap
# Taken from 2022:15b
def compact_ranges(ranges):
    compact = []
    for start, finish in sorted(ranges):
        if finish > start:
            if not compact:
                compact.append((start, finish))
            else:
                last_start, last_finish = compact[-1]
                if start > last_finish:
                    compact.append((start, finish))
                else:
                    compact[-1] = (last_start, max(last_finish, finish))
    return compact


def range_inverse(add, mul, range_):
    # First subtract, then multiply because the
    # original operation was multiply then add
    range_ = (range_[0] - add, range_[1] - add)
    if mul == 1:
        return range_
    elif mul == -1:
        return (1 - range_[1], 1 - range_[0])
    else:
        raise ValueError(f"Unexpected mul: {mul}")


def range_limit(condition, boundary, range_):
    if condition == LT:
        return (range_[0], min(range_[1], boundary))
    elif condition == GT:
        return (max(range_[0], boundary + 1), range_[1])
    else:
        raise ValueError(f"Unexpected condition: {condition}")


ranges = [(2026, 2027)]
for mul, add, condition in rules[::-1]:
    new_ranges = []
    for range_ in ranges:
        if condition is None:
            # No condition, just apply the inverse operation
            inverse_range = range_inverse(add, mul, range_)
            new_ranges.append(inverse_range)
        else:
            boundary = condition[1]
            # Case 1: the condition is true
            # First apply the inverse add and multiply
            inverse_range = range_inverse(add, mul, range_)
            # Then limit the range according to the condition boundary
            true_range = range_limit(condition[0], boundary, inverse_range)
            new_ranges.append(true_range)

            # Case 2: the condition is false and the range does not change,
            # but it should be limited accordingly
            if condition[0] == GT:
                false_range = range_limit(LT, boundary + 1, range_)
            else:  # condition[0] == LT:
                false_range = range_limit(GT, boundary - 1, range_)
            new_ranges.append(false_range)
    ranges = compact_ranges(new_ranges)

total = 0
for range_ in ranges:
    total += range_[1] - range_[0]
print(total)
