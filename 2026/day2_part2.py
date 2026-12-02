import sys
import utils.logger as logger_module
from utils import *

@log(2026, 2, 2)
def solution(lines : list[str]):
    total = 0

    instructions = lines[0]

    total += 6 * (instructions.count('r'))
    total += 6 * (instructions.count('v')) - 1
    total += 6 * (instructions.count('b')) - 1
    total += 6 * (instructions.count('g')) - 1
    total += 6 * (instructions.count('y')) - 1
    total += 6 * (instructions.count('o')) - 1
    # Will not work if o is absent
    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day2_input.txt")

    print(solution(lines))
