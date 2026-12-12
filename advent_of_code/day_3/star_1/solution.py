#!/usr/bin/env python3


import sys


def is_valid_sqr(p1: tuple[int,int], p2: tuple[int,int],
                 p3: tuple[int,int], t_map: list[str]) -> bool:
    if (t_map[p1[0]][p1[1]] != "#"):
        return (False)
    elif (t_map[p2[0]][p2[1]] != "#"):
        return (False)
    elif (t_map[p3[0]][p3[1]] != "#"):
        return (False)
    elif (t_map[p3[0]][p2[1]] != "#"):
        return (False)
    return (True)


def get_map(filename: str) -> list[str]:
    f = open(filename, "r")
    t_map: list[str] = []
    read_var = f.readline()
    while (read_var != ""):
        t_map.append(read_var)
        read_var = f.readline()
    return (t_map)


def def_big_list(t_map: list[str]):
    x = len(t_map)
    y = len(t_map[0]) - 1

    big_list: list[tuple[int:int]] = []
    for i in range(x):
        for j in range(y):
            big_list.append((i,j))
    return (big_list)


def check_all_sqrs(t_map: list[str]) -> int:
    big_list = def_big_list(t_map)
    total = 0
    for p1 in big_list:
        for i in range(len(t_map)):
            size = i + 1
            if (size + p1[0] < len(t_map) and size + p1[1] < len(t_map)):
                p2 = (p1[0], p1[1] + size)
                p3 = (p1[0] + size, p1[1])
                if is_valid_sqr(p1, p2, p3, t_map):
                    total += 1
    return (total)


if __name__ == "__main__":
    t_map = get_map(sys.argv[1])
    total = check_all_sqrs(t_map)
    print(total)
