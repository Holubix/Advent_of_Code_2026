from collections import Counter

from data import data


waypoints = "roygbv"


def move_distance(current_colour, next_colour):
    """Find the distance to the next waypoint of next_colour."""
    current_index = waypoints.index(current_colour)
    next_index = waypoints.index(next_colour)

    distance = (next_index - current_index) % len(waypoints)

    # The next waypoint of the same colour is one full pattern away.
    if distance == 0:
        distance = len(waypoints)

    return distance


# Part 1: follow the instructions in their original order.
current_colour = "r"
part_one_distance = 0

for instruction in data:
    part_one_distance += move_distance(current_colour, instruction)
    current_colour = instruction


# Part 2: at every step, use the remaining instruction with the biggest move.
remaining_instructions = Counter(data)
current_colour = "r"
part_two_distance = 0

while remaining_instructions:
    best_instruction = max(
        remaining_instructions,
        key=lambda instruction: move_distance(current_colour, instruction),
    )

    part_two_distance += move_distance(current_colour, best_instruction)
    current_colour = best_instruction

    remaining_instructions[best_instruction] -= 1
    if remaining_instructions[best_instruction] == 0:
        del remaining_instructions[best_instruction]


print("Part 1:", part_one_distance)
print("Part 2:", part_two_distance)
