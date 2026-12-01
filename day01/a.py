from functools import reduce

with open("input.txt", "r") as f:
    lines = [int(l.strip()) for l in f.readlines()]

histogram = {}
for l in lines:
    histogram[l] = histogram.get(l, 0) + 1

histogram_list = sorted(list(histogram.items()), key=lambda x: x[1], reverse=True)

most_common_ids = [val for val, nb in histogram_list[:3]]

print(reduce(lambda x, y: x * y, most_common_ids))

least_common_ids = [val for val, nb in histogram_list[-3:]]

print(reduce(lambda x, y: x * y, least_common_ids))
