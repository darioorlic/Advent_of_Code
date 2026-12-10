from itertools import product
from sys import setrecursionlimit

setrecursionlimit(5_000)

inp = '[9] [*9] [/2] [1->9] [oct] [bksp]'
with open('2026/05_in.txt') as f:
    inp = f.read().splitlines()[0]

instructions = [el[1:-1] for el in inp.split(' ')]

def resolve_instruction(num:int, inst:str) -> int:
    if inst == 'bksp': out = int(str(num)[:-1]) if len(str(num)) >= 2 else 0
    elif inst == 'oct': out = int(oct(num)[2:])
    elif '>' in inst: 
        A=inst[0]
        B=inst[-1]
        out = int(''.join([B if ch == A else ch for ch in str(num)]))
    elif inst[0] == '/': out =  int(num/int(inst[1]))
    elif inst[0] == '*': out = num*int(inst[1])
    else: out = int(str(num) + inst)

    if len(str(out)) > 4: return num

    return out

def perform_all_instructions(num:int) -> None:
    global instructions
    global results

    if num in results: return
    results.add(num)

    for inst in instructions:
        perform_all_instructions(resolve_instruction(num, inst))

# Part 1
max_presses = 3
results = set()
for prod in product(instructions, repeat=max_presses):
    num = 0
    for inst in prod: 
        num = resolve_instruction(num, inst)
        results.add(num)
print('Part 1:', sum(results))

# Part 2
results = set()
perform_all_instructions(0)
print('Part 2:', sum(results))