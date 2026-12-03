from data import data

# Store a pair: [how often the ID appears, the ID itself].
id_counts = []

for item_id in set(data):
    count = data.count(item_id)
    id_counts.append([count, item_id])

# Sorting puts the smallest counts first.
id_counts.sort()

least_common_ids = id_counts[:3]
most_common_ids = id_counts[-3:]

part_one = (
    most_common_ids[0][1]
    * most_common_ids[1][1]
    * most_common_ids[2][1]
)

part_two = (
    least_common_ids[0][1]
    * least_common_ids[1][1]
    * least_common_ids[2][1]
)

print("Part 1:", part_one)
print("Part 2:", part_two)
