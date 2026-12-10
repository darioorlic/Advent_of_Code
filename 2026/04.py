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
    array = np.array(list(barcode))

    min_len = len(set(barcode) - {'?'}) # the minimum instruction length is the number of different characters

    for instruction_len in range(min_len, len(barcode)+1): # from the minimum to the maximum instruction length, try to find the solution

        instruction = []

        # for each position in instruction, check if all letters in the barcode with the same modulus are the same or ?
        for pos in range(instruction_len):

            chars_to_check = array[list(range(pos, len(barcode), instruction_len))] # get characters with the same modulus
            chars_to_check = set(chars_to_check) - {'?'} # get unique chars
            if len(chars_to_check) == 0: instruction.append('r') # if they are only "?" set color "r" as the instruction
            elif len(chars_to_check) == 1: instruction.extend(chars_to_check) # add the correct color to the instruction
            else: break # break the loop if there is more than 1 color with this modulus
        else:
            return ''.join(instruction) # return if all letters were checked

    else: raise RuntimeError(f'Solution not found for barcode "{barcode}"!')


print('Part 1:', sum([get_instruction_len(barcode) for barcode in barcodes]))
print('Part 2:', get_instruction_len(''.join(barcodes)))