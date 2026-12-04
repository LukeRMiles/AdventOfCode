import sys
import utils.logger as logger_module
from utils import *

@log(2026, 4, 1)
def solution(lines : list[str]):
    total = 0

    for line in lines:
        barcode_length = len(line)

        for offset in range(1, barcode_length + 1):
            subsequence = line[:offset]

            sets : dict[int, set] = {}

            working = True  
            for i, char in enumerate(subsequence):
                sets[i] = set(char)

                index = i + offset

                while index < barcode_length:
                    sets[i].add(line[index])
                    index += offset

                if len(sets[i] - {"?"}) > 1:
                    working = False
                    break

            if working:
                total += offset
                break

    return total

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2026/day4_input.txt")

    print(solution(lines))
