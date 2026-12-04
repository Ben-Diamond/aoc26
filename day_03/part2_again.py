with open("./aoc/2026/day_03/data.txt") as f:
    data = f.read().split("\n")


# iterate through all possible top right corners, then all sizes

M = len(data)
N = len(data[0])
total:int = 0

trees:set[tuple[int,int]] = set()
for y in range(M):
    for x in range(N):
        if data[y][x] == "#":
            trees.add((y,x))
print(trees)

for y in range(M):
    for x in range(N):
        if (y,x) not in trees:
            continue
        # iterate through every possible right corner
        for (y2,x2) in trees:
            if y2 >= y and x2 > x:
                dy = y2 - y
                dx = x2 - x
                if (y+dy+dx,x+dx-dy) in trees and (y+dx, x-dy) in trees:
                    total += 1

print(total)