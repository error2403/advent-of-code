### Day 1: Dusty Shed ###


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


def get_ids(lines: list[str]) -> dict[int, int]:
    """Count the instances of each ID in the provided list.

    Args:
    lines -- list of the parsed file lines as strings. 

    Outputs:
    IDs -- a dict of IDs sorted in descending order by appearance count [ID, count].
    """
    ids: dict[int, int] = {}

    # get all IDs in the list & count them
    for line in lines:
        id_num = int(line)
        if id_num in ids:
            ids[id_num] += 1
        else:
            ids[id_num] = 1

    # sort IDs by count
    sorted_ids = dict(sorted(ids.items(), key=lambda item: item[1], reverse=True))
    return sorted_ids


def main():
    """Core function that runs on file execution."""
    file_path = "day_1/input.txt" 
    file_contents = read_file(file_path)

    ids = get_ids(file_contents)

    # part 1 answer: multiply 3 largest ids together
    part_1_ans = 1
    for idx, id_num in enumerate(ids):
        if idx > 2:
            break
        part_1_ans *= id_num
    print(part_1_ans)

    # part 2 answer: multiply 3 smallest ids together
    reverse_ids = dict(sorted(ids.items(), key=lambda item: item[1]))
    part_2_ans = 1
    for idx, id_num in enumerate(reverse_ids):
        if idx > 2:
            break
        part_2_ans *= id_num
    print(part_2_ans)


if __name__ == "__main__":
    main()