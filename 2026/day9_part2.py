import sys
import utils.logger as logger_module
from utils import *

slots_in = {frozenset({"U", "L"}) : "J", frozenset({"U", "R"}) : "L", frozenset({"U", "D"}) : "|", frozenset({"D", "L"}) : "7", frozenset({"D", "R"}) : "F", frozenset({"L", "R"}) : "-"}
directions = {"U" : (-1, 0, "D"), "D" : (1, 0, "U"), "L" : (0, -1, "R"), "R" : (0, 1, "L")} # direction name, d_x, d_y, opposite
connections = {"-" : ("L", "R"), "|" : ("U", "D"), "L" : ("U", "R"), "J" : ("U", "L"), "7" : ("D", "L"), "F" : ("D", "R")}
possible_chars = ["|", "-", "L", "J", "F", "7"]

def get_print_cost(char, row, col):
    base_costs = {"|" : 2, "-" : 3, "F" : 5, "7" : 7, "L" : 11, "J" : 13}
    if char not in base_costs.keys():
        return 0
    position_factor = row + 1 + col * 1000

    return base_costs[char] * position_factor

def closes_loop(lines, row, col, char):
    '''
    Check there is a pipe on either end of the char we place.
    If that's the case, then pick one and start walking along it until we either:
        - Reach a . (accept)
        - Reach the other original neighbour of lines[row][col]
    '''

    period_count = sum(row.count(".") for row in lines)
    if period_count == 1:
        return False # Accept any locally valid char for the last dot

    connection1, connection2 = connections[char]
    dx1, dy1, _ = directions[connection1]
    dx2, dy2, _ = directions[connection2]

    x1, y1 = row + dx1, col + dy1 # Neighbour 1
    x2, y2 = row + dx2, col + dy2 # Neighbour 2

    # Should be safe to assume that the pipe does not point off the side or into an invalid character

    # One of the endpoints is a .
    if lines[x1][y1] not in possible_chars or lines[x2][y2] not in possible_chars:
        return False

    # Both endpoints are pipes, need to figure out if they're in the same loop
    curr_x, curr_y = x1, y1 # Start from neighbour 1
    prev_x, prev_y = row, col # don't loop backwards to this

    while (curr_x, curr_y) != (x2, y2): # While we haven't hit neighbour 2
        curr_char = lines[curr_x][curr_y]

        if curr_char == ".": # We've reached another open pipe
            return False

        d1, d2 = connections[curr_char]
        n1_dx, n1_dy, _ = directions[d1]
        n2_dx, n2_dy, _ = directions[d2]

        n1_x, n1_y = curr_x + n1_dx, curr_y + n1_dy
        n2_x, n2_y = curr_x + n2_dx, curr_y + n2_dy

        if (n1_x, n1_y) != (prev_x, prev_y):
            prev_x, prev_y = curr_x, curr_y
            curr_x, curr_y = n1_x, n1_y
        else:
            prev_x, prev_y = curr_x, curr_y
            curr_x, curr_y = n2_x, n2_y
    return True # We hit n2, it is now a closed loop

def is_valid(lines, row, col, char):
    char_connection = connections[char]

    for d, (dx, dy, opp) in directions.items():
        nx, ny = row + dx, col + dy
        in_bounds = 0 <= nx < len(lines) and 0 <= ny < len(lines[0])
        neighbor = lines[nx][ny] if in_bounds else "#"

        if d in char_connection:
            if neighbor == "#":
                return False
            if neighbor in connections and opp not in connections[neighbor]:
                return False
        else:
            if neighbor in connections and opp in connections[neighbor]:
                return False
    return True

def deduce(lines):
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

                # Check for broken cells, if thats the case, this branch must be bad
                if len(must_connect) > 2 or len(cannot_connect) > 2:
                    return False
                
                if len(must_connect) == 2:
                    if closes_loop(lines, row, col, slots_in[frozenset(must_connect)]):
                        return False

                    lines[row][col] = slots_in[frozenset(must_connect)]
                    need_to_check_again = True
                elif len(cannot_connect) == 2:
                    remaining = directions.keys() - cannot_connect
                    if closes_loop(lines, row, col, slots_in[frozenset(remaining)]):
                        return False

                    lines[row][col] = slots_in[frozenset(remaining)]
                    need_to_check_again = True
    return True

def solve(lines : list[list[str]]):
    if not deduce(lines): # Run part 1 solver, if it finds broken cells, trash the branch
        return None

    # Base case, if all the .'s are found, return the completed lines
    if all("." not in row for row in lines):
        return lines

    for row in range(len(lines)):
        for col in range(len(lines[0])):
            if lines[row][col] != ".":
                continue

            for char in possible_chars:
                if not is_valid(lines, row, col, char):
                    continue

                if not closes_loop(lines, row, col, char):
                    lines_copy = [row[:] for row in lines] # Deep copy
                    lines_copy[row][col] = char
                    result = solve(lines_copy)
                    if result is not None:
                        return result
            return None # If none of the characters work, return to prev depth and try next char
        

@log(2026, 9, 1)
def solution(lines : list[str]):
    total = 0

    lines = solve(lines)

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
