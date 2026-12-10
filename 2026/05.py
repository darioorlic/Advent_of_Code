from itertools import product

with open('2026/05_in.txt') as f:
    inp = f.read().splitlines()[0]

instructions = [el[1:-1] for el in inp.split(' ')]

functions = []
for inst in instructions:
    if inst == 'bksp': functions.append(lambda x: int(str(x)[:-1]) if len(str(x)) >= 2 else 0)
    elif inst == 'oct': functions.append(lambda x: int(oct(x)[2:]) if len(oct(x)[2:]) <= 4 else x)
    elif '>' in inst: functions.append(lambda x, A=inst[0], B=inst[-1]: int(''.join([B if ch == A else ch for ch in str(x)])))
    elif inst[0] == '/': functions.append(lambda x, y=inst[1]: int(x/int(y)))
    elif inst[0] == '*': functions.append(lambda x, y=inst[1]: x*int(y) if len(str(x*int(y))) <= 4 else x)
    else: functions.append(lambda x, y=inst: int(str(x) + y) if len(str(x)) < 4 else x)

num = 0
max_presses = 3

results = set()
for i in range(1, max_presses+1):
    for funcs in product(functions, repeat=i):
        num = 0
        for func in funcs: num = func(num)
        results.add(num)

    if i == 3: print('Part 1:', sum(results))

# print('Part 2:', sum(results))