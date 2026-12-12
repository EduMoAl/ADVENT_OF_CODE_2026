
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
    fun_list.append([do_nothing, 0, 0])
    return (fun_list)


def all_numbers(fun_list: list[Callable[[int], int], int, int]) -> int:
    global x
    global y
    total_set: set[int] = set()
    res  = 0
    for fun1 in fun_list:
        x = fun1[1]
        y = fun1[2]
        res1 = fun1[0](res)
        for fun2 in fun_list:
            x = fun2[1]
            y = fun2[2]
            res2 = fun2[0](res1)
            for fun3 in fun_list:
                x = fun3[1]
                y = fun3[2]
                res3 = fun3[0](res2)
                total_set.add(res3)
    print(total_set)
    total = 0
    for num in total_set:
        total += num
    return (total)



if __name__ == "__main__":
    fun_list = get_list()
    res = all_numbers(fun_list)
    print(res)



