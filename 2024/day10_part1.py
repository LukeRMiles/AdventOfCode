import sys
import utils.logger as logger_module
from utils import *

def walk_from_square(lines, x : int, y : int, curr_value : int, found_peaks) -> int:
    neighbours = get_neighbours_with_index(lines, x, y, include_diagonals=False)

    score = 0

    for neighbour in neighbours:
        n_x, n_y, n_val = neighbour
        if n_val == curr_value + 1:    
            if n_val == 9 and (n_x, n_y) not in found_peaks: # end of trail
                found_peaks.append((n_x, n_y))
                score += 1
            else:
                score += walk_from_square(lines, n_x, n_y, n_val, found_peaks)

    return score

@log(2024, 10, 1)
def solution(lines : list[int]):
    total = 0

    for x in range(len(lines)):
        for y in range(len(lines[x])):
            if lines[x][y] == 0:
                found_peaks = []
                total += walk_from_square(lines, x, y, 0, found_peaks)

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_chars("2024/day10_input.txt", int) # 550

    print(solution(lines))
