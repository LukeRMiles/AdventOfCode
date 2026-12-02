import sys
import utils.logger as logger_module
from utils import *

@log(2026, 2, 1)
def solution(lines : list[str]):
    total = 0

    m = {'r' : 0, 'o' : 1, 'y': 2, 'g' :3, 'b' : 4, 'v' : 5}

    instructions = lines[0]

    curr_letter = 'r'

    for char in instructions:
        t = m[char] - m[curr_letter]

        if t == 0:
            t = 6
        elif t < 0:
            t = 6 + t

        total += t
        curr_letter = char

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day2_input.txt")

    print(solution(lines))
