with open("./aoc/2026/day_06/data.txt") as f:
    data = f.read().split("\n")

# first, get connections
graph:dict[int, set[int]] = {}

for line in data:
    # e.g. "5-7,6,2"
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

# the middle point is equidistant to all the corners

def get_distances(start:int) -> dict[int, int]: #bfs

    queue:set[int] = {start}
    distances:dict[int, int] = {start:0}
    t:int = 0

    while True:
        t += 1
        newq:set[int] = set()
        for l1 in queue:
            for l2 in graph[l1]:
                if l2 not in distances:
                    newq.add(l2)
                    distances[l2] = t
        if len(newq) == 0:
            break
        queue = newq.copy()
    return distances 

tied_distances:dict[int, int] = {}
for x in range(len(corners)):
    distances = get_distances(corners[x])
    if x == 0:
        tied_distances = distances.copy()
    else:
        # find the ones that are the same
        for light in distances:
            if light in tied_distances and tied_distances[light] != distances[light]:
                del tied_distances[light]

for d in tied_distances:
    print(d)