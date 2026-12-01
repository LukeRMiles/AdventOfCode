import sys
import utils.logger as logger_module
from utils import *

@log(2017, 9, 1)
def solution(lines : list[str]):
    stream = lines[0]

    score = 0
    state = "NORMAL"
    save_state = "NORMAL"
    depth = 0

    for char in stream:
        if state == "NORMAL":
            if char == "{": # Start a new group
                depth += 1
            elif char == "}": # End a group
                score += depth # I think?
                depth -= 1
            elif char == "<": # Beginning of a garbage sequence
                state = "GARBAGE"
            elif char == "!": # Ignore the next character
                save_state = "NORMAL"
                state = "CANCEL"
        elif state == "GARBAGE":
            if char == ">": # End of a garbage sequence
                state = "NORMAL"
            elif char == "!": # Ignore the next character
                save_state = "GARBAGE"
                state = "CANCEL"
        elif state == "CANCEL": # Don't use the current character, then return to prev state
            state = save_state 

    return score

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day9_fakeinput.txt")

    print(solution(lines))
