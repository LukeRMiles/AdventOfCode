import sys
import utils.logger as logger_module
from utils import *

def do_comparison(registers : dict, register : str, comparator : str, value : int):
    existing_value = registers[register] if register in registers.keys() else 0

    if comparator == ">":
        return existing_value > value
    elif comparator == ">=":
        return existing_value >= value
    elif comparator == "==":
        return existing_value == value
    elif comparator == "<=":
        return existing_value <= value
    elif comparator == "<":
        return existing_value < value
    elif comparator == "!=":
        return existing_value != value
    
@log(2017, 8, 1)
def solution(lines : list[str]):
    biggest_ever = 0

    registers = dict()

    for line in lines:
        register, instruction, number, _, other_register, equality, condition = tuple(line.split())
        number = int(number)

        if do_comparison(registers, other_register, equality, int(condition)):
            if instruction == "inc":
                registers[register] = registers[register] + number if register in registers.keys() else number
            elif instruction == "dec":
                registers[register] = registers[register] - number if register in registers.keys() else -number
        
        if len(registers) and max(registers.values()) > biggest_ever:
            biggest_ever = max(registers.values()) 

    return biggest_ever

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day8_input.txt")

    print(solution(lines))
