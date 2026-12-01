import sys
import utils.logger as logger_module
from utils import *

@log(2024, 12, 1)
def solution(lines : list[str]):
    total = 0

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2024/day12_input.txt")

    print(solution(lines))
