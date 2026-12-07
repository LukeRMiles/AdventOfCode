import sys
import utils.logger as logger_module
from utils import *
import math

def parse_line(line):
    dash_index = line.index("-")
    first_num = int(line[:dash_index])
    other_nums = list(map(int, line[dash_index + 1:].split(",")))

    return first_num, other_nums

def get_block(lights : dict[int, set], left : int, two_left : int, above : int, left_above : int):
    '''
    the new block should have both left and above in the connecting set, and not be left_above or two_left
    '''

    must_be_in = {above, left}

    for id in lights.keys():
        if must_be_in.issubset(lights[id] | {0}):
            if id != left_above and id != two_left:
                if len(lights[id] - must_be_in) <= 2:
                    return id
    raise ValueError("AHH")

def build_line(grid, lights, x):
    '''
    each block is determined by the one in front of it
    '''
    for y in range(1, len(grid)):
        left = grid[x][y - 1]

        two_left = grid[x][y - 2] if y > 1 else 0
        above = grid[x - 1][y] if x > 0 else 0
        left_above = grid[x - 1][y - 1] if x > 0 else 0

        next_block = get_block(lights, left, two_left, above, left_above)
        grid[x][y] = next_block
        

@log(2026, 6, 2)
def solution(lines : list[str]):
    # Parse the input to get all ids with all connections
    lights = {}
    for line in lines:
        first_light, connecting_lights = parse_line(line)

        if first_light not in lights.keys():
            lights[first_light] = set()

        for connecting_light in connecting_lights:
            lights[first_light].add(connecting_light)

            if connecting_light not in lights.keys():
                lights[connecting_light] = set()
            lights[connecting_light].add(first_light)

    # Get all the corners of the grid
    corners = []
    for id in lights.keys():
        if len(lights[id]) == 2:
            corners.append(id)

    # Init grid
    grid_width = int(math.sqrt(len(lights.keys())))
    grid = [[0] * grid_width for _ in range(grid_width)]

    # Build grid row by row by placing the leftmost square then calling build_line to fill the rest
    corner = corners[2]
    for x in range(len(grid)):
        grid[x][0] = corner
        build_line(grid, lights, x)

        above = grid[x][0]
        above_right = grid[x][1]
        two_above = grid[x-1][0] if x > 0 else 0

        if x < len(grid) - 1:
            corner = get_block(lights, above, two_above, 0, above_right)

    # Determine if grid is oriented correctly:
    x1, y1 = None, None
    x2, y2 = None, None
    x3, y3 = None, None
    x2026, y2026 = None, None

    for x in range(len(grid)):
        for y in range(len(grid[x])):
            if grid[x][y] == 1:
                x1, y1 = x, y
            elif grid[x][y] == 2:
                x2, y2 = x, y
            elif grid[x][y] == 3:
                x3, y3 = x, y
            elif grid[x][y] == 2026:
                x2026, y2026 = x, y

    print("1:", x1, y1)
    print("2:", x2, y2)
    print("3:", x3, y3)
    print("2026:", x2026, y2026)

    # 90° Clockwise: (row, col) → (col, R - 1 - row)
    edx_12, edy_12 = 47 - 29, 30 - 59
    edx_13, edy_13 = 47 - 56, 30 - 35
    edx_23, edy_23 = 29 - 56, 59 - 35

    while x1 - x2 != edx_12 or y1 - y2 != edy_12 or x1 - x3 != edx_13 or y1 - y3 != edy_13 or x2 - x3 != edx_23 or y2 - y3 != edy_23:
        print("ROTATING!")
        x1, y1 = y1, grid_width - 1 - x1
        x2, y2 = y2, grid_width - 1 - x2
        x3, y3 = y3, grid_width - 1 - x3
        x2026, y2026 = y2026, grid_width - 1 - x2026

    x_offset = 47 - x1
    y_offset = 30 - y1

    x2026 += x_offset
    y2026 += y_offset
    return str(x2026) + "," + str(y2026)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day6_input.txt")

    print(solution(lines))
