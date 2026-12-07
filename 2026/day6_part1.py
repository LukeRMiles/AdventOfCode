import sys
import utils.logger as logger_module
from utils import *

def parse_line(line):
    dash_index = line.index("-")
    first_num = int(line[:dash_index])
    other_nums = list(map(int, line[dash_index + 1:].split(",")))

    return first_num, other_nums

@log(2026, 6, 1)
def solution(lines : list[str]):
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

    removed_ids = set()
    while len(lights.keys()) > 1:
        removed_this_round = set()

        for id in lights.keys():
            if len(lights[id] - removed_ids) < 4: # an edge
                removed_this_round.add(id)

        for id_to_remove in removed_this_round:
            lights.pop(id_to_remove)

        removed_ids |= removed_this_round
    return list(lights.keys())[0]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day6_input.txt")

    print(solution(lines))
