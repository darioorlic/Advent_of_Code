from collections import deque
from copy import copy

inp = 'obbvb'
with open('2026/02_in.txt') as f:
    inp = f.read().splitlines()[0]
inp = list(inp)

init_path = deque('roygbv')
path_len = len(init_path)

path = copy(init_path)

def get_distance(inp, path):
    moves = []
    for color in inp:
        loc = path.index(color)
        if loc == 0: moves.append(path_len)
        else:
            moves.append(loc)
            path.rotate(-loc)
    return sum(moves)

print('Part 1:', get_distance(inp, path))

path = copy(init_path)
path.rotate(-1)

inp2 = []
for color in reversed(path):
    inp2.extend([el for el in inp if el == color])

path = copy(init_path)
print('Part 2:', get_distance(inp2, path))