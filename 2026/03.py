inp = """#.###
.##.#
##.##
.#.#.
.##.#"""
with open('2026/03_in.txt') as f:
    inp = f.read()
map = [list(line) for line in inp.splitlines()]
lim = len(map)

def find_orthogonal_squares(origin:tuple[int,int]) -> int:
    global map
    global lim

    m,n = origin
    length = 1
    out = 0
    while True:
        if m+length>=lim or n+length>=lim: break
        if map[m][n+length] == '#' and map[m+length][n] == '#' and map[m+length][n+length] == '#': out += 1
        length += 1
    return out

def find_all_squares(origin:tuple[int,int]) -> int:
    import numpy as np

    global map
    global lim

    m,n = origin
    o1 = np.array(origin)
    out = 0

    for i in range(m, lim):
        for j in range(n+1, lim):
            if map[i][j] != '#': continue
            o2 = np.array([i,j])

            v1 = o2-o1
            v2 = np.array([v1[1], -v1[0]])

            o3 = o1 + v2
            o4 = o2 + v2

            if not all([0 <= el < lim for el in [*o3, *o4]]): continue
            if map[o3[0]][o3[1]] == '#' and map[o4[0]][o4[1]] == '#': 
                out += 1
    return out

ans1 = 0
ans2 = 0
for m in range(lim-1):
    for n in range(lim-1):
        if map[m][n] != '#': continue
        ans1 += find_orthogonal_squares((m,n))
        ans2 += find_all_squares((m,n))

print('Part 1:', ans1)
print('Part 1:', ans2)