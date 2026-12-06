import sys
import utils.logger as logger_module
from utils import *
from itertools import chain, product

def mult(display, num):
    i = display * num
    return display * num

def div(display, num):
    i = display // num
    return display // num

def conv(display : int, nums):
    a, b = nums
    return int(str(display).replace(str(a), str(b)))

def octa(display, _):
    return int(oct(display)[2:])

def bksp(display, _):
        d = str(display)
        d = d[:len(d)-1]
        if len(d) == 0:
            d = 0
        return int(d)

def app(display, num):
    return display * 10 + num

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

    w = list(chain.from_iterable(product(all_commands, repeat=r) for r in range(1, 4)))
    for set_of_commands in w:
        display = 0
        for comm in set_of_commands:
            func, var = comm

            display = func(display, var)
        possible_nums.append(display)
        
    return sum(set(possible_nums))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day5_input.txt")

    print(solution(lines))
