import sys
import utils.logger as logger_module
from utils import *

@log(2017, 6, 1)
def solution(lines : list[str]):
    memory_banks = [int(num) for num in lines[0].split()]

    prev_configs = dict()

    curr_config = tuple(memory_banks)
    
    while (curr_config not in prev_configs.keys()):
        # Add hash to prev seen
        prev_configs[curr_config] = len(prev_configs.keys())

        # Select biggest memory bank
        biggest = max(memory_banks)
        index = memory_banks.index(biggest)

        memory_banks[index] = 0

        # Distribute
        for offset in range(1, biggest + 1):
            memory_banks[(index + offset) % len(memory_banks)] += 1

        curr_config = tuple(memory_banks)

    return len(prev_configs) - prev_configs[curr_config]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day6_input.txt")

    print(solution(lines))
