from collections import OrderedDict
from math import prod

with open('2026/01_in.txt') as f:
    inp = f.read().splitlines()
inp = [int(el) for el in inp]

counts = OrderedDict()
for id in inp:
    if not id in counts: counts[id] = 1
    else: counts[id] += 1

counts = OrderedDict(sorted(counts.items(), key=lambda x: x[1], reverse=True))
print('Part 1:', prod(list(counts.keys())[:3]))
print('Part 2:', prod(list(counts.keys())[-3:]))