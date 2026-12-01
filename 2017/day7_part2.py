import sys
import utils.logger as logger_module
from utils import *

seen_programs = dict()
sibling_sets : list[list[str | int]] = []

class Program:
    def __init__(self, name, weight, children):
        self.name = name
        self.parent = None
        self.weight = weight
        self.add_children(children)
    
    def add_children(self, children):
        for child_name in children:
            if child_name in seen_programs.keys():
                # Was already generated earlier, just need to set the parent
                seen_programs[child_name].parent = self
            else:
                # New program, need to instantiate and set parent
                child = Program(child_name, "None", []) # children not known yet
                child.parent = self
                seen_programs[child_name] = child 

@log(2017, 7, 2)
def solution(lines : list[str]):
    for line in lines:
        name = line.split(" ")[0]
        children = line.split("-> ")[1].split(", ") if line.find(">") > 1 else []
        weight = int(line[line.index("(") + 1 : line.index(")")])

        if name in seen_programs.keys():
            seen_programs[name].add_children(children)
        else:
            seen_programs[name] = Program(name, weight, children)

        if children:
            for i, child_name in enumerate(children):
                if type(seen_programs[child_name].weight) == int:
                    children[i] = seen_programs[child_name].weight
                else:
                    children[i] = child_name # Not needed
            print("Sibling set found:", children, end = " ")

            if all(type(sib_value) == int for sib_value in children):
                if len(set(children)) > 1: # Not all equal
                    print("Not all equal, solution found")
                    return max(children) - min(children) # Return the difference between the siblings
                else:
                    print("All equal though, not adding to contention")
            else:
                print("Not complete yet")
                sibling_sets.append(children)

        for sibling_set in sibling_sets:
            if name in sibling_set: # If we've updated a weight in this set, otherwise couldn't be fixed
                print("Updating a known sibling set:", sibling_set)
                sibling_set[sibling_set.index(name)] = weight
                if all(type(sib_value) == int for sib_value in sibling_set): # All weighed
                    if len(set(sibling_set)) > 1: # Not all equal
                        print("Not all equal, solution found")
                        return max(sibling_set) - min(sibling_set) # Return the difference between the siblings
                    else:
                        print("All equal though, removing from contention")
                        sibling_sets.remove(sibling_set) # All equal, remove
                        
def solution2(lines : list[str]):
    for line in lines:
        print("Checking line:", line)
        name = line.split(" ")[0]
        children = line.split("-> ")[1].split(", ") if line.find(">") > 1 else []
        weight = int(line[line.index("(") + 1 : line.index(")")])

        if name in seen_programs.keys():
            seen_programs[name].add_children(children)
        else:
            seen_programs[name] = Program(name, weight, children)

        if children:
            # Update the weights of the children with their known weights 
            for i, child_name in enumerate(children):
                if type(seen_programs[child_name].weight) == int:
                    children[i] = seen_programs[child_name].weight
            print("Sibling set found:", children, end = " ")

            # Do a check to see if this child set contains the solution
            weighed_siblings = [sib for sib in children if type(sib) == int]
            if len(weighed_siblings) != 0:
                if max(weighed_siblings) != min(weighed_siblings): # Different weights, must be problem set
                    print("OORAH")
                    return max(weighed_siblings) - min(weighed_siblings) # Not right
                elif len(weighed_siblings) != children: # Not all weighed, need to check future adds
                    sibling_sets.append(children)
                    print("Not all children weighed, no differences so far.")
                else:
                    print("All children weighed, all equal. Discarding.")
            else:
                print("No children weighed yet.")
            

        for i, sibling_set in enumerate(sibling_sets):
            if name in sibling_set: # Need to update a weight and then check for equality
                sibling_set[sibling_set.index(name)] = weight

                weighed_siblings = [sib for sib in sibling_set if type(sib) == int]
                if len(weighed_siblings) == 0: break

                if max(weighed_siblings) != min(weighed_siblings): # Different weights, must be problem set
                    return max(weighed_siblings) - min(weighed_siblings)
                elif len(weighed_siblings) == sibling_set: # All weighed, all equal: discard
                    sibling_sets.remove(sibling_set)
                    break

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        logger_module.MODE = "benchmark"
        
    lines = read_input("2017/fake_input_day7.txt")

    print(solution2(lines))
