inp = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
with open('2026/04_in.txt') as f:
    inp = f.read()
barcodes = inp.splitlines()

def get_instruction_len(barcode:str) -> int:
    if all([el == '?' for el in barcode]): return 1
    else: return len(get_instruction(barcode))

def get_instruction(barcode:str) -> str:
    import numpy as np

    min_len = len(set(barcode) - {'?'}) # the minimum instruction length is the number of different characters

    for instruction_len in range(min_len, len(barcode)+1): # from the minimum to the maximum instruction length, try to find the solution

        instruction = ['x'] * instruction_len # empty instruction

        # for reach letter in the barcode, check if all other positions with the same modulus with instruction_len are the same or "?"
        for i, el in enumerate(barcode):
            if el == '?': continue

            el_pos = i % instruction_len
            array = np.array(list(barcode))
            chars_to_check = array[list(range(el_pos, len(barcode), instruction_len))] # get characters with the same modulus
            if not all([ch in [el, '?'] for ch in chars_to_check]): break # check if they are el or "?"

            instruction[el_pos] = el # update the correct instruction position with this element
        else:
            instruction = [el if el != 'x' else 'r' for el in instruction] # replace any ambiguous instructions with color "r" if all other positions are correct

        if 'x' not in instruction: return ''.join(instruction) # return if all letters were checked

    else: raise RuntimeError(f'Solution not found for barcode "{barcode}"!')


print('Part 1:', sum([get_instruction_len(barcode) for barcode in barcodes]))
print('Part 2:', get_instruction_len(''.join(barcodes)))