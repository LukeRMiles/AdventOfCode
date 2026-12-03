import sys
import utils.logger as logger_module
from utils import *

@log(2026, 3, 2)
def solution(lines : list[list[str]]):
    total = 0
    
    square_height = len(lines)
    square_width = len(lines[0])

    for x in range(square_height):
        for y in range(square_width):
            if lines[x][y] != '#':
                continue

            for dx in range(1, square_height - x):
                for dy in range(square_width - y):
                    if x + dx + dy >= square_height or y - dx < 0:
                        continue

                    if lines[x + dx][y + dy] == '#' and lines[x + dy][y - dx] == '#' and lines[x + dx + dy][y - dx + dy] == '#':
                        total += 1

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_chars("2026/day3_input.txt", str)

    print(solution(lines))
