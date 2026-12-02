#!/usr/bin/env python3

from collections import Counter
from math import prod
import sys

ids = map(int, sys.stdin.read().split())
counts = Counter(ids)
least_common = sorted(counts, key=counts.get)[:3]
print(prod(least_common))
