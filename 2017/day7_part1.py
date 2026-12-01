import sys
import utils.logger as logger_module
from utils import *

seen_programs = dict()

class Program:
    def __init__(self, name, children):
        self.name = name
        self.parent = None
        self.add_children(children)
    
    def add_children(self, children):
        for child_name in children:
            if child_name in seen_programs.keys():
                # Was already generated earlier, just need to set the parent
                seen_programs[child_name].parent = self
            else:
                # New program, need to instantiate and set parent
                child = Program(child_name, []) # children not known yet
                child.parent = self
                seen_programs[child_name] = child
            
@log(2017, 7, 1)
def solution(lines : list[str]):
    for line in lines:
        name = line.split(" ")[0]
        children = line.split("-> ")[1].split(", ") if line.find(">") > 1 else []

        if name in seen_programs.keys():
            # Was already generated as a child of a previous program, 
            # just need to update children 
            seen_programs[name].add_children(children)
        else:
            # First time encountering this program, need to make a spot for it
            seen_programs[name] = Program(name, children)

    # Start from any program, recurse up the parent tree until no parent found
    curr = seen_programs[list(seen_programs.keys())[0]]
    while (curr.parent):
        curr = curr.parent
    return curr.name


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/day7_input.txt")

    print(solution(lines))
