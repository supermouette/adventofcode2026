with open("input.txt") as f:
    map = [l.strip() for l in f.readlines()]


def check_square(map, i, j, d):
    # check dimension
    max_i = len(map) - 1
    max_j = len(map[0]) - 1
    if i + d > max_i or j + d > max_j:
        return False, True
    return (
        map[i][j] == "#"
        and map[i][j + d] == "#"
        and map[i + d][j] == "#"
        and map[i + d][j + d] == "#",
        False,
    )


squares = 0

for i in range(len(map)):
    for j in range(len(map[0])):
        for d in range(1, len(map)):
            is_square, should_stop = check_square(map, i, j, d)
            if should_stop:
                break
            if is_square:
                squares += 1

print(squares)


def check_square_2(map, i, j):
    if map[i][j] != "#":
        return 0
    map_size = [len(map), len(map[0])]
    squares = 0
    for di in range(map_size[0] - i):
        for dj in range(1, map_size[1] - j):
            if map[i + di][j + dj] == "#":  # square potential (2 point validated)
                x2, y2 = (i + dj, j - di)
                x3, y3 = (i + di + dj, j + dj - di)
                if (
                    x2 < map_size[0]
                    and y2 >= 0
                    and x3 < map_size[0]
                    and 0 <= y3 < map_size[1]
                ):  # dimentional check
                    if map[x2][y2] == "#" and map[x3][y3] == "#":  # square check
                        squares += 1
    return squares


squares = 0
for i in range(len(map)):
    for j in range(len(map[0])):
        squares += check_square_2(map, i, j)

print(squares)
