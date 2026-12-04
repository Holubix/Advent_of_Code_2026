from pathlib import Path

data_path = Path(__file__).with_name("data.txt")
data = data_path.read_text().splitlines()

def match(line: str, candidate_length: int) -> bool:
    for slot in range(candidate_length):
        known_char = None
        for i in range(slot, len(line), candidate_length):
            if line[i] == "?":
                continue
            if known_char is None:
                known_char = line[i]
            elif line[i] != known_char:
                return False
    return True

def solve_task_1(data: list[str]) -> int:
    instructions: int = 0
    
    for line in data:
        candidate_length: int = 1
        while candidate_length <= len(line):
            if match(line, candidate_length):
                instructions += candidate_length
                break
            candidate_length += 1

    return instructions

def solve_task_2(data: list[str]) -> int:
    big_data: str = "".join(data)
    return solve_task_1([big_data])
 
print(solve_task_1(data))
print(solve_task_2(data))