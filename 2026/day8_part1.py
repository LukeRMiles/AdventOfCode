import sys
import utils.logger as logger_module
from utils import *
import re

@log(2026, 8, 1)
def solution(lines : list[str]):
    total = 0

    colon_index = lines[0].index(": ")
    seed = lines[0][colon_index + 1 :]
    password_start = int(re.findall(r'[-+]?\d+', lines[1])[0])
    password_length = int(re.findall(r'[-+]?\d+', lines[2])[0])

    password = seed

    n = 1
    while len(password) < password_start + password_length:
        password = password + password[n : n + n][::-1]
        n += 1

    return password[password_start : password_start + password_length]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/fake_day8_input.txt")

    print(solution(lines))
