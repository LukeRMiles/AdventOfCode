import sys
import utils.logger as logger_module
from utils import *

def get_print_cost(char, row, col):
    base_costs = {"|" : 2, "-" : 3, "F" : 5, "7" : 7, "L" : 11, "J" : 13}
    if char not in base_costs.keys():
        return 0
    position_factor = row + 1 + col * 1000

    return base_costs[char] * position_factor


@log(2026, 9, 1)
def solution(lines : list[str]):
    total = 0

    slots_in = {
        frozenset({"U", "D"}) : "|",
        frozenset({"U", "L"}) : "J",
        frozenset({"U", "R"}) : "L",
        frozenset({"D", "L"}) : "7",
        frozenset({"D", "R"}) : "F",
        frozenset({"L", "R"}) : "-"
    }
    directions = {"U" : (-1, 0, "D"), "D" : (1, 0, "U"), "L" : (0, -1, "R"), "R" : (0, 1, "L")}
    connections = {"-" : ("L", "R"), 
                   "|" : ("U", "D"),
                   "L" : ("U", "R"),
                   "J" : ("U", "L"),
                   "7" : ("D", "L"),
                   "F" : ("D", "R")}

    grid_height = len(lines)
    grid_width = len(lines[0])

    need_to_check_again = True
    while need_to_check_again:
        need_to_check_again = False

        for row in range(grid_height):
            for col in range(grid_width):
                if lines[row][col] != ".":
                    continue

                must_connect, cannot_connect = set(), set()

                for direction, (dx, dy, opposite_dir) in directions.items():
                    nx = row + dx
                    ny = col + dy

                    if not (0 <= nx < grid_height and 0 <= ny < grid_width) or lines[nx][ny] == "#":
                        cannot_connect.add(direction)
                    elif lines[nx][ny] in connections.keys():
                        if opposite_dir in connections[lines[nx][ny]]:
                            must_connect.add(direction)
                        else:
                            cannot_connect.add(direction)

                if len(must_connect) == 2:
                    lines[row][col] = slots_in[frozenset(must_connect)]
                    need_to_check_again = True
                elif len(cannot_connect) == 2:
                    remaining = directions.keys() - cannot_connect
                    lines[row][col] = slots_in[frozenset(remaining)]
                    need_to_check_again = True

    for row, line in enumerate(lines):
        for col, char in enumerate(line):
            total += get_print_cost(char, row, col)
    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    #lines = read_chars("2026/fake_day9_input.txt", str)
    lines = read_chars("2026/day9_input.txt", str)

    print(solution(lines))
