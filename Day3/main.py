from data import data


height = len(data)
width = len(data[0])

# A set makes checking whether a coordinate contains a tree very quick.
trees = {
    (row, column)
    for row in range(height)
    for column in range(width)
    if data[row][column] == "#"
}


# Part 1: try every possible top-left corner and side length.
grid_aligned_squares = 0

for row, column in trees:
    largest_side = min(height - row - 1, width - column - 1)

    for side in range(1, largest_side + 1):
        top_right = (row, column + side)
        bottom_left = (row + side, column)
        bottom_right = (row + side, column + side)

        if top_right in trees and bottom_left in trees and bottom_right in trees:
            grid_aligned_squares += 1


# Part 2: use any two trees as a possible side of a square.
rotated_square_count = 0

for row, column in trees:
    for other_row, other_column in trees:
        if (row, column) == (other_row, other_column):
            continue

        # Turn the side vector 90 degrees to get the other two corners.
        row_change = other_row - row
        column_change = other_column - column
        third_corner = (row - column_change, column + row_change)
        fourth_corner = (
            other_row - column_change,
            other_column + row_change,
        )

        if third_corner in trees and fourth_corner in trees:
            rotated_square_count += 1

# Each square has four sides, so the loop above finds every square four times.
rotated_square_count //= 4


print("Part 1:", grid_aligned_squares)
print("Part 2:", rotated_square_count)
