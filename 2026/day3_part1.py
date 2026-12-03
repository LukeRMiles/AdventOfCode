import sys
import utils.logger as logger_module
from utils import *

def check_corners_at_distance(lines, start_x, start_y, side_length):
    top_right = lines[start_x + side_length][start_y]
    bottom_left = lines[start_x][start_y + side_length]
    bottom_right = lines[start_x + side_length][start_y + side_length]

    return top_right == "#" and bottom_left == "#" and bottom_right == "#"


@log(2026, 3, 1)
def solution(lines : list[list[str]]):
    total = 0

    square_height = len(lines)
    square_width = len(lines[0])

    for x in range(square_height):
        for y in range(square_width):
            curr_square = lines[x][y]

            if curr_square != "#":
                continue

            dist_to_edge = square_width - max(x, y)
            for side_length in range(1, dist_to_edge):
                if check_corners_at_distance(lines, x, y, side_length):
                    total += 1

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_chars("2026/day3_input.txt", str)

    print(solution(lines))
