import sys
import utils.logger as logger_module
from utils import *

@log(2017, 1, 1)
def solution(lines : list[str]):
    line = line[0]

    total = 0

    for i in range(len(line)):
        if line[i] == line[(i+1) % len(line)]:
            total += int(line[i])

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"

    lines = read_input("2017/day1_input.txt")

    print(solution(lines))
