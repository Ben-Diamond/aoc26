sample = "data"
import numpy as np
with open(f"./aoc/2026/day_06/{sample}.txt") as f:
    data = f.read().split("\n")
NEW_COORDS:list[tuple[int, int]] = [
    # (47,30), (29, 59), (56, 35)
    (11, 20), (10, 22), (12, 20)
]
if sample == "data":
    NEW_COORDS = [
        (47,30), (29, 59), (56, 35)
    ]

# first, get connections
graph:dict[int, set[int]] = {}

for line in data:
    l1 = int(line.split("-")[0])
    others = list(map(int, line.split("-")[1].split(",")))

    if l1 not in graph:
        graph[l1] = set()
    for l2 in others:
        graph[l1].add(l2)
        if l2 not in graph:
            graph[l2] = set()
        graph[l2].add(l1)

# find the corners
corners:list[int] = []
for light in graph:
    if len(graph[light]) == 2:
        corners.append(light)

grid:list[list[int]] = []
coords:dict[int, tuple[int, int]] = {}

l1 = corners[0]
coords[l1] = (0,0)
t:int = 0
max_t:int = 0

while True:
    # travel "straight" until a corner is reached
    # "straight" travel if the neighbour has 3 (or 2 if corner) neighbours
    t += 1
    for l2 in graph[l1]:
        if len(graph[l2]) == 2:
            coords[l2] = (t, 0)
            l1 = l2
            break
        elif l2 not in coords and len(graph[l2]) == 3: # on the side
            coords[l2] = (t, 0)
            l1 = l2
            break
    if len(graph[l1]) == 2: #corner
        max_t = t
        break

def has_two_neighbours_in_coords(l:int) -> bool:
    count:int = 0
    for light in graph[l]:
        if light in coords:
            count += 1
            if count == 2:
                return True
    return False

# find each other row
t2:int = 1
first_in_row:int = corners[0]
for t2 in range(1, int(len(graph)/len(coords))):
    t:int = 0
    l1 = first_in_row

    # get the first item of the row
    for t in range(max_t+1):
        # t from 0 until max_t
        # travel "straight" until we cannot
        # "straight" travel if its neighbour is in coords (but it is not)
        
        # get first one
        if t == 0:
            for l2 in graph[l1]:
                if l2 not in coords:
                    coords[l2] = (t, t2)
                    first_in_row = l2
                    l1 = l2
                    break
            continue
        

        for l2 in graph[l1]:
            # print(f"last {last}, l1 {l1}, l2 {l2}")
            if l2 not in coords and has_two_neighbours_in_coords(l2):# l2 has a neighbour in coords
                # print("next row is up! and it's",l2)
                coords[l2] = (t, t2)
                l1 = l2
                
                break


# some rotation & reflection of coords[1,2,3] will leave constant mapping

X = np.array((coords[1],coords[2],coords[3])).T
originalX = X.copy()
C = np.array(NEW_COORDS).T

rotation = np.array([[0,-1],[1,0]])
target = np.array(coords[2026 if sample == "data" else 7])
I = np.eye(2)
flips = [I,np.array([[1,0],[0,-1]]),np.array([[-1,0],[0,1]]),np.array([[0,1],[1,0]]),np.array([[0,-1],[-1,0]])]
for r in range(4):
    for f,flip in enumerate(flips):
        X2 = (np.linalg.matrix_power(rotation, r)) @ (flip@X)
        T2 = (np.linalg.matrix_power(rotation, r)) @ (flip@target)
        diff = C - X2

        if np.array_equal(diff[:,0], diff[:,1]) and np.array_equal(diff[:,0], diff[:,2]):
            print(T2 + diff[:,0])
            exit()