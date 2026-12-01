import sys
import utils.logger as logger_module
from utils import *

def parse_button(string : str):
    first_plus = string.index("+")
    comma = string.index(",")
    second_plus = string.index("+", first_plus + 1)

    x_diff = int(string[first_plus + 1 : comma])
    y_diff = int(string[second_plus + 1 :])

    return x_diff, y_diff

def parse_prize(string : str):
    first_equal = string.index("=")
    comma = string.index(",")
    second_equal = string.index("=", first_equal + 1)

    x_pos = int(string[first_equal + 1 : comma])
    y_pos = int(string[second_equal + 1:])

    return x_pos, y_pos

def solve_machine(a_x, a_y, b_x, b_y, p_x, p_y):
    det = (a_x * b_y) - (a_y * b_x)

    if det == 0: return 0

    a_top = (p_x * b_y) - (p_y * b_x)
    b_top = (a_x * p_y) - (a_y * p_x)

    if a_top % det != 0 or b_top % det != 0: # integer
        return 0

    a_pushes = a_top // det
    b_pushes = b_top // det

    if a_pushes < 0 or b_pushes < 0:
        return 0

    return a_pushes * 3 + b_pushes


@log(2024, 13, 2)
def solution(lines : list[str]):
    total = 0

    num_machines = int(len(lines) / 4)

    for i in range(0, len(lines), 4):
        a_str = lines[i + 0]
        b_str = lines[i + 1]
        p_str = lines[i + 2]

        a_x, a_y = parse_button(a_str)
        b_x, b_y = parse_button(b_str)
        p_x, p_y = parse_prize(p_str)
        p_x += 10000000000000
        p_y += 10000000000000

        total += solve_machine(a_x, a_y, b_x, b_y, p_x, p_y)

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2024/day13_input.txt")

    print(solution(lines))
