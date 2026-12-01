#!/usr/bin/env python3

from collections import Counter

with open(0) as f:
    n = list(map(int, f.read().split()))

# Find the number of times an element is in the list, and get the 3 elements that are most frequent
counter = Counter(n)
most_common_three = counter.most_common(3)
# print(most_common_three)

# Multiply the 3 most common elements
product = 1
for value, _ in most_common_three:
    product *= value
print(product)
