import sys
import utils.logger as logger_module
from utils import *

@log(2017, 5, 2)
def solution(lines : list[int]):
    steps = 0
    curr_loc = 0

    try:
        while (1):
            next_instruction = lines[curr_loc]
            
            if next_instruction >= 3:
                lines[curr_loc] -= 1
            else:
                lines[curr_loc] += 1
            
            curr_loc += next_instruction
            steps += 1
    except:
        return steps

if __name__ == "__main__":
    # TODO: Change benchmark to check answer every time. Benchmark for this one is messed up.
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day5_input.txt", int)

    print(solution(lines))
    