import sys
import utils.logger as logger_module
from utils import *

@log(2017, 9, 1)
def solution(lines : list[str]):
    stream = lines[0]

    garbage_removed = 0
    state = "NORMAL"
    save_state = "NORMAL"

    for char in stream:
        if state == "NORMAL":
            if char == "<": # Beginning of a garbage sequence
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
            else:
                garbage_removed += 1
        elif state == "CANCEL": # Don't use the current character, then return to prev state
            state = save_state 

    return garbage_removed

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day9_input.txt")

    print(solution(lines))
