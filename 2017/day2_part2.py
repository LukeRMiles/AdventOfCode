import sys
import utils.logger as logger_module
from utils import *

@log(2017, 2, 2)
def solution(lines : list[str]):
    total = 0

    for line in lines:
        line = [int(num) for num in line.split()]
        found = False
        for i in range(len(line)):
            for j in range(i + 1, len(line)):
                if line[i] % line[j] == 0:
                    found = True
                    total += line[i] / line[j]
                elif line[j] % line[i] == 0:
                    found = True
                    total += line[j] / line[i]
            if found:
                break

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day2_input.txt")

    print(solution(lines))
