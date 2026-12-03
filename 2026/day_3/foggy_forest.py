### Day 3: Foggy Forest ###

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


def create_forest_matrix(input: list[str]) -> list[list[str]]:
    """Take a list of strings and convert it into a 2d matrix
    for each line and char in line.
    
    Args:
    input -- the list of strings to convert. 

    Outputs:
    forest_matrix -- 2d matrix of the provided lines.
    """    
    forest_matrix: list[list[str]] = []

    for line in input:
        char_list = []
        for char in line:
            char_list.append(char)
        forest_matrix.append(char_list)
    return forest_matrix


def count_tree_squares(forest: list[list[str]]) -> int:
    """take a 2d matrix and count all instances of trees
    in a square pattern.
    
    Args:
    forest -- the 2d matrix to hunt for tree squares in. 

    Outputs:
    count -- the number of tree squares in the forest.
    """
    count = 0
    tree = '#'
    for row_idx, row in enumerate(forest):
        # find all instances of trees in the row
        tree_idx = [i for i, val in enumerate(row) if val == tree]

        while tree_idx:
            col_idx = tree_idx.pop(0)
            for i in tree_idx:
                diff = i - col_idx
                try:
                    if (forest[row_idx][col_idx + diff] == tree 
                    and forest[row_idx + diff][col_idx] == tree 
                    and forest[row_idx + diff][col_idx + diff] == tree):
                        count += 1
                except IndexError:
                    # for when trying to index past last row
                    break


    return count


def main():
    """Core function that runs on file execution."""
    file_path = "day_3/input.txt" 
    file_contents = read_file(file_path)
    forest = create_forest_matrix(file_contents)
    count = count_tree_squares(forest)
    print("part 1:", count)


if __name__ == "__main__":
    main()