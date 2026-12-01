#!/usr/bin/env python3

from collections import Counter

with open(0) as f:
    n = list(map(int, f.read().split()))

# Find the number of times an element is in the list, and get the 3 elements that are least frequent
counter = Counter(n)
least_common_three = counter.most_common()[-3:]
# print(least_common_three)

# Multiply the 3 least common elements
product = 1
for value, _ in least_common_three:
    product *= value
print(product)
