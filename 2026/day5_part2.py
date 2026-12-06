import sys
import utils.logger as logger_module
from utils import *

sys.setrecursionlimit(10000)

def mult(display, num):
    i = display * num
    if i > 9999:
        return display
    return display * num

def div(display, num):
    i = display // num
    if i > 9999:
        return display
    return display // num

def conv(display : int, nums):
    a, b = nums
    i = int(str(display).replace(str(a), str(b)))
    if i > 9999:
        return display
    return int(str(display).replace(str(a), str(b)))

def octa(display, _):
    i = int(oct(display)[2:])

    if i > 9999:
        return display

    return int(oct(display)[2:])

def bksp(display, _):
    d = str(display)
    d = d[:len(d)-1]
    if len(d) == 0:
        d = 0

    if int(d) > 9999:
        return display
    return int(d)

def app(display, num):
    if display * 10 + num > 9999:
        return display
    return display * 10 + num

def recurse(display, buttons, result_set):
    for button in buttons:
        func, num = button
        result = func(display, num)

        if result in result_set:
            continue

        result_set.add(result)

        recurse(result, buttons, result_set)

@log(2026, 5, 1)
def solution(lines : list[str]):
    possible_nums = []

    display = 0
    commands = lines[0].split()

    all_commands = []

    for command in commands:
        if command.count("*"):
            num = int(command[2:len(command)-1])
            all_commands.append((mult, num))
        elif command.count("/"):
            num = int(command[2:len(command)-1])
            all_commands.append((div, num))
        elif command.count("->"):
            dash_index = command.index("-")
            a = int(command[1:dash_index])
            b = int(command[dash_index + 2: len(command) - 1])
            all_commands.append((conv, (a, b)))
        elif command.count("oct"):
            all_commands.append((octa, 0))
        elif command.count("bksp"):
            all_commands.append((bksp, 0))
            d = str(display)
            d = d[:len(d)-1]
            if len(d) == 0:
                d = 0
            display = int(d)
        else: # normal
            num = int(command[1:len(command)-1])
            all_commands.append((app, num))

    display = 0
    result_set = set()
    recurse(display, all_commands, result_set)
    return sum(result_set)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day5_input.txt")

    print(solution(lines))
