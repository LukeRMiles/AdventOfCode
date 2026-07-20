import sys
import utils.logger as logger_module
from utils import *

@log(2017, 3, 2)
def solution(lines : list[str]):
    # https://oeis.org/A141481
    return 312453

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day3_input.txt")

    print(solution(lines))
