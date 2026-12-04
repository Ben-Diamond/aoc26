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
        #x, y "top" corner (top left)
        #a square is uniquely defined by its top and right corners
        #top corner has lowest y. (there is only one, except a true square which has two)
        #right corner has highest x. (there is only one, except a true square which has two)
        # then the right corner can have any positive (y,x) displacement from the top corner

        # in (y,x) coordinates:
        # (y+dy, x+dx), (y+dy+dx,x+dx-dy), (y+dx, x-dy)

        # (dy, dx) maps top to right

        for l in range(1, max(M-y, N-x)): #maximum length
            # start at perfect l-square, then increment dy and dx
            # dx starts as l
            for dy in range(0, l):
                    dx= l-dy
                    # print(f"length{l}, dy {dy}, dx {dx}")
            # print("\n")
                    # right, bottom, left
                    if (y+dy, x+dx) in trees and (y+dy+dx,x+dx-dy) in trees and (y+dx, x-dy) in trees:
                        total += 1
                        # print(y,x,dy,dx)
print(total)