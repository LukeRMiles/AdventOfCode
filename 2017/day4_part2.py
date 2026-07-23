import sys
import utils.logger as logger_module
from utils import *

@log(2017, 4, 2)
def solution(lines : list[str]):
    total = 0

    for line in lines:
        words = line.split()

        sorted_words = ["".join(sorted(word)) for word in words]

        if (len(sorted_words) == len(set(sorted_words))):
            total += 1

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day4_input.txt")

    print(solution(lines))
