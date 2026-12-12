#!/usr/bin/env python3


import sys

def get_list(filename: str) -> list[int]:
    num_list: list[int] = []
    try:
        fd = open(filename, "r")
    except Exception:
        print("NO FILE FOUND")
        raise Exception
        
    num = fd.readline()
    while (num != ""):
        num_list.append(int(num))
        num = fd.readline()

    return (num_list)



def get_unique_list(num_list: list[int]) -> list[int]:
    
    num_unique: list[int] = []
    for num in num_list:
        if (num not in num_unique):
            num_unique.append(num)

    return (num_unique)


def get_dict(num_list: list[int], num_unique: list[int]) -> dict[int:int]:
    num_dict: dict[int:int] = {}

    for unique in num_unique:
        count_times = 0
        for num in num_list:
            if num == unique:
                count_times += 1

        num_dict[unique] = count_times

    return (num_dict)


if __name__ == "__main__":
    num_list: list[int] = get_list(sys.argv[1])
    
    num_unique: list[int] = get_unique_list(num_list)

    num_dict: dict[int: int] = get_dict(num_list, num_unique)

    prod = 1
    for _ in range(3):
        new_elem = max(num_dict, key=num_dict.get)
        prod *= new_elem
        num_dict.pop(new_elem)

    print(prod)


     

