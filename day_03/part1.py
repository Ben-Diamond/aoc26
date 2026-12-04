with open("./aoc/2026/day_03/data.txt") as f:
    data = f.read().split("\n")


# iterate through all possible top left corners, then all sizes

M = len(data)
N = len(data[0])
total:int = 0

for y in range(M):
    for x in range(N):
        if data[y][x] != "#":
            continue
        #x, y starting coords
        for box_size in range(1, min(M-y, N-x)):
            if data[y + box_size][x] == "#" \
            and data[y][x + box_size] == "#"\
            and data[y + box_size][x + box_size] == "#":
                total += 1
print(total)