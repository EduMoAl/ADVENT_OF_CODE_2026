#!/usr/bin/env python3

import sys


def check_instruction(instruction: str, barcode: str) -> str:
    size_bar = len(barcode)
    size_ins = len(instruction)

    for i in range(size_bar):
        if (instruction[i%size_ins] == barcode[i] or barcode[i] == "?"):
            pass
        elif (instruction[i%size_ins] == "?"):
            new_str = ""
            for j in range(size_ins):
                if j == (i%size_ins):
                    new_str += barcode[i]
                else:
                    new_str += instruction[j]
            instruction = new_str
            pass
        else:
            return ("!")
    return (instruction)


def get_min_size(barcode: str) -> str:
    max_len = len(barcode)
    char = "?"
    size = 1
    while (size <= max_len):
        instruction = char * size
        instruction = check_instruction(instruction, barcode)
        if (instruction != "!"):
            return(instruction)
        size += 1
    if (instruction != "!"):
        print(instruction)
        return (instruction)
    return("!")


if __name__ == "__main__":
    fd = open(sys.argv[1], "r")
    read_var = fd.readline()
    barcode = ""
    while (read_var != ""):
       barcode += read_var.strip("\n")
       read_var = fd.readline()
    
    instruction = get_min_size(barcode)
    total = len(instruction)
    print(total)
