#! /usr/bin/env python

def construct_opcodes(input_string):
    return [int(i) for i in input_string.split(",")]

def intcode_step(opcodes, initial_pos):
    assert(len(opcodes) > initial_pos)
    if opcodes[initial_pos] == 1:
        opcodes[opcodes[initial_pos + 3]] = opcodes[opcodes[initial_pos + 1]] + opcodes[opcodes[initial_pos + 2]]
    elif opcodes[initial_pos] == 2:
        opcodes[opcodes[initial_pos + 3]] = opcodes[opcodes[initial_pos + 1]] * opcodes[opcodes[initial_pos + 2]]
    elif opcodes[initial_pos] == 99:
        raise IOError("End of sequence reached")
    else:
        raise ValueError("Unknown opcode '%s'" % opcodes[initial_pos])
    return opcodes, initial_pos + 4

def process_intcodes(opcodes):
    current_pos = 0
    try:
        while True:
            opcodes, current_pos = intcode_step(opcodes, current_pos)
    except IOError:
        pass
    return opcodes



# Use examples from problem page as tests
assert(process_intcodes([1,0,0,0,99]) == [2,0,0,0,99])
assert(process_intcodes([2,3,0,3,99]) == [2,3,0,6,99])
assert(process_intcodes([2,4,4,5,99,0]) == [2,4,4,5,99,9801])
assert(process_intcodes([1,1,1,4,99,5,6,0,99]) == [30,1,1,4,2,5,6,0,99])
assert(process_intcodes([1,0,0,4,87,0,0,0,99]) == [1,0,0,4,2,0,0,0,99])

# Calculate total fuel
with open("data/2019/day-2.txt", "r") as f_masses:
    input_string = f_masses.readlines()[0]
intcodes = construct_opcodes(input_string)
intcodes[1] = 12
intcodes[2] = 2
print(process_intcodes(intcodes)[0])

# Find inputs
for noun in range(100):
    for verb in range(100):
        intcodes = construct_opcodes(input_string)
        intcodes[1] = noun
        intcodes[2] = verb
        if process_intcodes(intcodes)[0] == 19690720:
            print(100 * noun + verb)
            break
