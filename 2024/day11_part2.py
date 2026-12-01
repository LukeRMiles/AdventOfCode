import sys
import utils.logger as logger_module
from utils import *
from functools import wraps

def memoize(func):
    memo = {}

    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))

        if key not in memo:
            memo[key] = func(*args, **kwargs)
        return memo[key]

    wrapper.memo = memo
    return wrapper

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

@memoize
def count(val, steps_left):
    if steps_left == 0:
        return 1

    if is_zero(val):
        return count(1, steps_left - 1)
    elif even_num_digits(val):
        left, right = split_number(val)
        return count(left, steps_left - 1) + count(right, steps_left - 1)
    else:
        return count(val * 2024, steps_left - 1)

@log(2024, 11, 2)
def solution(lines : list[str]):
    stones = list(map(int, lines[0].split()))

    blinks = 75

    total = 0

    for stone in stones:
        total += count(stone, blinks)

    return total


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2024/day11_input.txt")

    print(solution(lines))
