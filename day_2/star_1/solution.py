#!/usr/bin/env python3

import sys

def color_to_num(color: str) -> int:
    match color:
        case "r":
            return 0
        case "o":
            return 1
        case "y":
            return 2
        case "g":
            return 3
        case "b":
            return 4
        case "v":
            return 5
        case _:
            raise Exception

def diff_mod_6(x: int, y: int) -> int:
    res =  ((x - y)%6)
    if (res == 0):
        return (6)
    return (res)


def walk(program: str) -> int:
    retval = diff_mod_6(color_to_num(program[0]), color_to_num("r"))
    for i in range(len(program) - 2):
        retval += diff_mod_6(color_to_num(program[i + 1]), color_to_num(program[i]))

    return (retval)

def get_program(filename: str) -> str:
    
    f = open(filename, "r")
    program = f.readline()
    return (program)

if __name__ == "__main__":
    program: str = get_program(sys.argv[1])
    print(walk(program))

