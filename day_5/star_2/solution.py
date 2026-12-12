
from collections.abc import Callable
import sys


def do_nothing(num: int) -> int:
    return (num)


def append_x(num: int) -> int:
    global x
    num_str = str(num)
    x_str = str(x)
    num_str += x_str
    return (int(num_str))


def multiply_x(num: int) -> int:
    global x
    return (num*x)


def divide_x(num: int) -> int:
    global x
    return (num // x)


def replace_x_by_y(num: int) -> int:
    global x
    global y
    num_str = str(num)
    x_str = str(x)
    y_str = str(y)

    new_str = ""
    for i in range(len(num_str)):
        if (num_str[i] == x_str):
            new_str += y_str
        else:
            new_str += num_str[i]

    return (int(new_str))


def oct_num(num: int) -> int:
    return(int(oct(num)[2:]))


def bskp_num(num: int) -> int:
    z: str = str(num)
    z = z[:-1]
    if z == "":
        return (0)
    else:
        return (int(z))


def type_fun(button: str) -> list[Callable[[int], int], int, int]:
    if button == "[oct]":
        return ([oct_num, 0, 0])
    if button == "[bksp]":
        return ([bskp_num, 0, 0])
    if button[2] == "]":
        return ([append_x, int(button[1]), 0])
    if button[1] == "*":
        return ([multiply_x, int(button[2]), 0])
    if button[1] == "/":
        return ([divide_x, int(button[2]), 0])
    return ([replace_x_by_y, int(button[1]), int(button[4])])

def get_list() -> list[Callable[[int], int], int, int]:
    fd = open(sys.argv[1], "r")
    buttons = fd.readline()
    buttons = buttons.split()
    fun_list: list[list[Callable[[int], int], int, int]] = []
    for button in buttons:
        fun_list.append(type_fun(button))
    return (fun_list)


def all_numbers_recursive(fun_list: list[Callable[[int], int], int, int], num: int) -> None:
    global x
    global y
    global total_set
    for fun in fun_list:
        x = fun[1]
        y = fun[2]
        new_num = fun[0](num)
        if not (new_num > 9999 or (new_num in total_set)):
            total_set.add(new_num)
            all_numbers_recursive(fun_list, new_num)


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    fun_list = get_list()
    global total_set
    total_set = set()
    all_numbers_recursive(fun_list, 0)
    
    res = 0
    for num in total_set:
        res += num
    print(res)



