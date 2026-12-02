#!/usr/bin/env python3

from collections import Counter
from math import prod
import sys

ids = map(int, sys.stdin.buffer.read().split())
counts = Counter(ids)
print(prod(value for value, _ in counts.most_common(3)))
