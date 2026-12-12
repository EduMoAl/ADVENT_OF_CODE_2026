#!/usr/bin/env python3

import sys

order = ["r", "v", "b", "g", "y", "o"]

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

def long_walk(program: str) -> int:
    prev_waypoint = "r"
    retval = 0
    for waypoint in order:
        if waypoint in program:
            num_waypoint = program.count(waypoint)
            retval += 6 * (num_waypoint - 1)
            retval += diff_mod_6(color_to_num(waypoint), color_to_num(prev_waypoint))
            prev_waypoint = waypoint

    return (retval)


def get_program(filename: str) -> str:
    
    f = open(filename, "r")
    program = f.readline()
    return (program)

if __name__ == "__main__":
    program: str = get_program(sys.argv[1])
    print(long_walk(program))

