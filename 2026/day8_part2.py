import sys
import utils.logger as logger_module
import re
import math
from utils import *

seed = None

def min_steps(constant : int) -> int:
  global seed
  constant -= len(seed)
  if constant <= 0:
    return 0
  return (math.isqrt(8 * constant - 1) + 1) // 2

def string_size_at(n : int) -> int:
    global seed
    return (n * (n + 1)) // 2 + len(seed)

def character_was_at(i):
    global seed
    '''
    Can we say which character i came from in step n -1?
    To get all the characters in step N, we looked at str[n : n + n] reversed
    So, how offset is character i from where we took the last step: i - SumTo(n - 1)
    then, i came from str[n : n + n] (reversed) [offset]
    '''
    n = min_steps(i)
    offset = i - string_size_at(n)

    # Base case
    if n == 0:
        return seed[offset-1]
    else:
        new_string_length = string_size_at(n) + len(seed)
        old_string_length = string_size_at(n - 1) + len(seed)

        return character_was_at(new_string_length - old_string_length - offset)

@log(2026, 8, 2)
def solution(lines : list[str]):
    global seed

    colon_index = lines[0].index(":")
    seed = lines[0][colon_index + 2 :]
    password_start = int(re.findall(r'[-+]?\d+', lines[1])[0])
    password_length = int(re.findall(r'[-+]?\d+', lines[2])[0])

    string = ""
    
    for i in range(password_start + 100000000000000, password_start + 100000000000000 + password_length):
        string += character_was_at(i)
    return string

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day8_input.txt")

    print(solution(lines))
