import sys
import utils.logger as logger_module
import re
from utils import *

@log(2017, 4, 1)
def solution(lines : list[str]):
    total = 0

    for line in lines:
        matches = re.findall(r"\b(\w+)\b.*\b\1\b", line)
        if (len(matches) == 0): total += 1

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day4_input.txt")

    print(solution(lines))
