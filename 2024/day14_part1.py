import sys
import utils.logger as logger_module
import re
from utils import *

@log(2024, 14, 1)
def solution(lines : list[str]):
    total = 0

    WIDTH = 11 # 101
    HEIGHT = 7 # 103

    SECONDS = 1 # 100

    tl_count, tr_count, bl_count, br_count = 0, 0, 0, 0

    for line in lines:
        numbers = re.findall(r"-?\d+", line)
        p_x, p_y = int(numbers[0]), int(numbers[1])
        v_x, v_y = int(numbers[2]), int(numbers[3])

        p_x = v_x * SECONDS
        p_y = v_y * SECONDS

        p_x %= WIDTH
        p_y %= HEIGHT

        if p_x < (WIDTH - 1 ) / 2:
            if p_y < (HEIGHT - 1) / 2:
                tl_count += 1
            elif p_y > (HEIGHT - 1) / 2:
                tr_count += 1
        elif p_x > (HEIGHT - 1) / 2:
            if p_y < (HEIGHT - 1) / 2:
                bl_count += 1
            elif p_y > (HEIGHT - 1) / 2:
                br_count += 1

        print(p_x, p_y)

    print(tl_count, tr_count, bl_count, br_count)
    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2024/fake_day14_input.txt")

    print(solution(lines))
