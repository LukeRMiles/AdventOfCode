import sys
import utils.logger as logger_module
from utils import *

@log(2017, 10, 1)
def solution(lines : list[str]):
    rope = list(range(256))
    start_pos = 0
    skip_size = 0

    for length in lines[0].split(","):
        length = int(length)

        rope[start_pos : length] = rope[start_pos : length][::-1]
        start_pos += length + skip_size
        skip_size += 1

    return 0

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day10_input.txt")

    print(solution(lines))
