import sys
import utils.logger as logger_module
from utils import *

@log(2026, 1, 1)
def solution(lines : list[str]):
    m = dict()

    for line in lines:
        if line in m.keys():
            m[line] += 1
        else:
            m[line] = 0

    sorted_items = sorted(m.items(), key=lambda item: item[1], reverse=True)

    k1, v1 = sorted_items[0]
    k2, v2 = sorted_items[1]
    k3, v3 = sorted_items[2] 

    return k1 * k2 * k3 

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day1_input.txt", int)

    print(solution(lines))
