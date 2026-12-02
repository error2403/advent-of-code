### Day 2: Fulminating Farmland ###

def read_file(file_path: str) -> list[str]:
    """Open the provided file and output its contents.
    Base helper function that should be useable for all days.
    
    Args:
    file_path -- the path to the file to read. 

    Outputs:
    lines -- the lines as a list of strings.
    """
    lines: list[str] = []
    with open(file_path, 'r') as input:
        for line in input.readlines():
            lines.append(line.strip())

    return lines


def traverse(instructions: str) -> int:
    """Traverse the repeating pattern 'roygbv', counting
    the distance travelled when stopping at each instruction
    character. 
    Ex: 'obbvb' should travel 15 chars.
    
    Args:
    instructions -- the chars to stop at along the pattern.
    
    Outputs:
    dist -- the total distance traveled.
    """
    pattern = ['o', 'y', 'g', 'b', 'v', 'r']
    dist = 0
    for char in instructions:
        to_next = pattern.index(char)
        dist += to_next + 1

        # advance pattern to next destination by splitting and appending
        pattern1 = pattern[:to_next + 1]
        pattern2 = pattern[to_next + 1:]
        pattern = pattern2 + pattern1

    return dist


def sort_instructions(instructions: str) -> str:
    """Apply a weighted sorting so that the instructions cause
    the robot to always travel the farthest distance.
    
    Args:
    instructions -- the instructions to sort.

    Outputs:
    sorted_inst -- the instructions after sorting.
    """
    weighted_order = ['r', 'v', 'b', 'g', 'y', 'o']
    sorted_instructions = ""

    for char in weighted_order:
        sorted_instructions = sorted_instructions + char * instructions.count(char)

    return sorted_instructions


def main():
    """Core function that runs on file execution."""
    file_path = "day_2/input.txt" 
    file_contents = read_file(file_path)
    dist_traveled = traverse(file_contents[0])
    print("part 1:", dist_traveled)

    sorted_instructions = sort_instructions(file_contents[0])
    dist_traveled = traverse(sorted_instructions)
    print("part 2:", dist_traveled)


if __name__ == "__main__":
    main()