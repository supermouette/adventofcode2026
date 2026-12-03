path = "roygbv"
path_2 = path + path
dists = {}

for i, start in enumerate(path):
    dist = {}
    for j, end in enumerate(path_2[i:]):
        if dist.get(end):
            break
        dist[end] = j
    dists[start] = dist

with open("input.txt") as f:
    program = "r" + f.readline().strip()

distance = 0
for i in range(1, len(program)):
    start = program[i - 1]
    end = program[i]
    distance += dists[start][end]

print(distance)

longest_path_order = "rvbgyo"
order = {pos: i for i, pos in enumerate("rvbgyo")}
order_reverse = {i: pos for i, pos in enumerate("rvbgyo")}

program_order = [order[p] for p in program]
program_order.sort()

new_program = [order_reverse[p] for p in program_order]

distance = 0
for i in range(1, len(new_program)):
    start = new_program[i - 1]
    end = new_program[i]
    distance += dists[start][end]

print(distance)
