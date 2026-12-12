

import sys

def append_x(num: int, x: int) -> int:
    num_str = str(num)
    x_str = str(x)
    num_str += x_str
    return (int(num_str))


def multiply_x(num: int, x: int) -> int:
    return (num*x)


def divides_x(num: int, x: int) -> int:
    return (num // x)


def replace_x_by_y(num: int, x: int, y: int) -> int:
    num_str = str(num)
    x_str = str(x)
    y_str = str(y)

    new_str = ""
    for i in len(num_str):
        if (num_str[i] == x_str):
            new_str.append(y_str)
        else:
            new_str.append(num_str[i])

    return (int(new_str))


def oct_x(num: int) -> int:
    return(int(oct(num)[2:]))


def bskp_x(num: int) -> int:
    x = str(num)
    x = [1:]
    if x == "":
        return (0)
    else:
        return (int(x))


def get_list():
    fd = open(argv[1], "r")
    buttons = fd.readline()
    buttons = bittons.split()
    fun_list = 
    for button in buttons:



if __name__ == "__main__":


