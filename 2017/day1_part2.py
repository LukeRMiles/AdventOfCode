import sys
import utils.logger as logger_module
from utils import *

@log(2017, 1, 2)
def solution(lines : list[str]):
    line = lines[0]
    
    total = 0

    offset = int(len(line) / 2)

    for i in range(len(line)):
        if line[i] == line[(i + offset) % len(line)]:
            total += int(line[i])

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"

    lines = read_input("2017/day1_input.txt")

    print(solution(lines))
