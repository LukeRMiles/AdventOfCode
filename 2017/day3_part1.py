import sys
import utils.logger as logger_module
from utils import *

def manhattan_distance(x1, y1, x2, y2):
    return abs(x2 - x1) + abs(y2 - y1)

@log(2017, 3, 1)
def solution(lines : list[str]):
    n = int(lines[0])
    total = 0

    # Find the largest odd number k whos square fits into the number
    k = 1
    i = 0
    while (True):
        if k * k > n:
            k -= 2
            i -= 1
            break
        k += 2
        i += 1
    
    # The squares position
    x = i
    y = -i 

    steps_remaining = n - k*k
    steps_taken = 0

    dx = 1 # -dy
    dy = 0 # dx

    # Take the first step manually
    if (steps_remaining > 0):
        steps_taken += 1
        steps_remaining -= 1
        x += dx
        y += dy
        dx, dy = -dy, dx

    while steps_remaining > 0:
        steps_taken += 1
        steps_remaining -= 1
        x += dx
        y += dy

        if steps_taken % (k + 1) == 0:
            dx, dy = -dy, dx
    
    return manhattan_distance(0, 0, x, y)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    square = read_input("2017/day3_input.txt")

    print(solution(square))
