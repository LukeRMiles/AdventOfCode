import sys
import utils.logger as logger_module
from utils import *
import re

def parse_numbers(line):
    numbers = re.findall(r'[-+]?\d+', line)

    x = int(numbers[0])
    y = int(numbers[1])

    return x, y

def recurse(letter_locations : dict, location_to_find : str) -> tuple[int, int]:
    current_line = letter_locations[location_to_find]

    locations = re.findall(r'([A-Z]+)', current_line)

    if len(locations) == 1: # INIT
        return parse_numbers(current_line)
    elif len(locations) == 2: # OFFSET
        x_offset, y_offset = parse_numbers(current_line)
        other_x, other_y = recurse(letter_locations, locations[1])
        return x_offset + other_x, y_offset + other_y
    elif len(locations) == 3: # BETWEEN
        x1, y1 = recurse(letter_locations, locations[1])
        x2, y2 = recurse(letter_locations, locations[2])

        return abs(x1 + x2) // 2, abs(y1+y2) // 2
    else:
        raise ValueError("Shouldn't happen.")


@log(2026, 7, 1)
def solution(lines : list[str]):
    letter_locations : dict[str, int] = {}

    for i, line in enumerate(lines):
        locations = re.findall(r'([A-Z]+)', line)

        letter_locations[locations[0]] = line

    return recurse(letter_locations, "SHOVEL")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day7_input.txt")

    print(solution(lines))
