#!/usr/bin/env python3


import sys

def is_valid_point(p: tuple[int:int], size: int) -> bool:
    if (0 > p[0] or p[0] > size):
        return (False)
    if (0 > p[1] or p[1] > size):
        return (False)
    return (True)

def is_valid_sqr(p1: tuple[int:int], size: int, rotation: int, big_list:
                 list[tuple[int:int]], t_map: list[str], max_size: int) -> bool:
    p2 = (p1[0] + size, p1[1] + rotation)
    p3 = (p1[0] - rotation, p1[1] + size)
    p4_x = size - rotation
    p4_y = size + rotation
    p4 = (p1[0] + p4_x, p1[1] + p4_y)

    if not((is_valid_point(p2, max_size)) and (is_valid_point(p3, max_size)) or (is_valid_point(p2, max_size))):
        return (False)
    if (t_map[p1[0]][p1[1]] != "#"):
        return (False)
    if (t_map[p2[0]][p2[1]] != "#"):
        return (False)
    if (t_map[p3[0]][p3[1]] != "#"):
        return (False)
    if (t_map[p4[0]][p4[1]] != "#"):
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
    max_size = len(t_map)
    size_list = list(i + 1 for i in range(max_size))
    size_list.pop()
    rotation_list = list(i for i in range(max_size))
    big_list = def_big_list(t_map)
    
    total = 0

    for p1 in big_list:
        if (t_map[p1[0]][p1[1]] == "#"):
            for size in size_list:
                if (p1[0] + size < max_size and p1[1] + size < max_size):
                    for rotation in rotation_list:
                        if (p1[1] + rotation + size < max_size and p1[0] >= rotation):
                            if (is_valid_sqr(p1, size, rotation, big_list, t_map, max_size)):
                                total += 1
    
    return (total)

if __name__ == "__main__":
    t_map = get_map(sys.argv[1])
    total = check_all_sqrs(t_map)
    print(total)
