import sys
import utils.logger as logger_module
from utils import *

def is_zero(val) -> bool:
    if val == 0: return True
    else: return False

def even_num_digits(val) -> bool:
    if len(str(val)) % 2 == 0: return True
    else: return False

def split_number(val):
    val = str(val)
    left = val[:int(len(val) / 2)]
    right = val[int(len(val) / 2):]

    return int(left), int(right)

@log(2024, 11, 1)
def solution(lines : list[str]):
    stones = list(map(int, lines[0].split()))

    blinks = 25

    for i in range(blinks):
        copy = stones.copy()
        offset = 0
        for i, stone in enumerate(stones):
            if is_zero(stone):
                copy[i + offset] = 1
            elif even_num_digits(stone):
                left, right = split_number(stone)
                copy[i + offset] = left
                offset += 1
                copy.insert(i + offset, right) 
            else:
                copy[i + offset] = copy[i + offset] * 2024
        stones = copy

    return len(stones)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2024/day11_input.txt")

    print(solution(lines))
