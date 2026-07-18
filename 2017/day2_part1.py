import sys
import utils.logger as logger_module
from utils import *

@log(2017, 2, 1)
def solution(lines : list[str]):
    total = 0

    lines = [[int(num) for num in line.split()] for line in lines]

    return sum((max(line) - min(line)) for line in lines)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day2_input.txt")

    print(solution(lines))
