import sys
import utils.logger as logger_module
from utils import *

def parse_line(line : str):
    goal = int(line[:line.index(":")])
    rest = list(map(int, line[line.index(":") + 1:].split()))

    return goal, rest

def concat_ints(left : int, right : int):
    return int(str(left) + str(right))

def recurse(goal, curr_tot, left):
    if len(left) == 0:
        return goal == curr_tot

    mult_tot = curr_tot * left[0]
    add_tot = curr_tot + left[0]
    concat_tot = concat_ints(curr_tot, left[0])

    multiply = recurse(goal, mult_tot, left[1:])
    add = recurse(goal, add_tot, left[1:])
    concat = recurse(goal, concat_tot, left[1:])

    return multiply or add or concat

@log(2024, 7, 2)
def solution(lines : list[str]):
    total = 0

    for line in lines:
        goal, rest = parse_line(line)
        if recurse(goal, rest[0], rest[1:]):
            total += goal

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2024/day7_input.txt")

    print(solution(lines))
