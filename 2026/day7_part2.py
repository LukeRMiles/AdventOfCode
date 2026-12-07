import sys
import utils.logger as logger_module
from utils import *
import re
from z3 import *

def parse_numbers(line):
    numbers = re.findall(r'[-+]?\d+', line)

    x = int(numbers[0])
    y = int(numbers[1])

    return x, y

def make_names(location : str):
    return Real(location + "_x"), Real(location + "_y")

@log(2026, 7, 1)
def solution(lines : list[str]):
    s = Solver()

    for line in lines:
        locations = re.findall(r'([A-Z]+)', line)

        if len(locations) == 1:
            v_x, v_y = make_names(locations[0])
            x, y = parse_numbers(line)

            s.add(v_x == x)
            s.add(v_y == y)
        elif len(locations) == 2:
            v_x, v_y = make_names(locations[0])
            o_x, o_y = make_names(locations[1])

            d_x, d_y = parse_numbers(line)

            s.add(v_x == o_x + d_x)
            s.add(v_y == o_y + d_y)
        elif len(locations) == 3:
            m_x, m_y = make_names(locations[0])
            a_x, a_y = make_names(locations[1])
            b_x, b_y = make_names(locations[2])

            s.add(m_x == (a_x + b_x) / 2)
            s.add(m_y == (a_y + b_y) / 2)

    if s.check() == sat:
        model = s.model()
        return (model[Real("X_x")], model[Real("X_y")])
    else:
        print("No solution found")
        return -1, -1

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day7_input.txt")

    print(solution(lines))
