with open("./aoc/2026/day_01/data.txt") as f:
    data = f.read().split("\n")


id_counts:dict[int, int] = {}


for line in data:
    id:int = int(line)
    if id not in id_counts:
        id_counts[id] = 0
    id_counts[id] += 1


total:int = 1
for x in range(3):
    highest_num:int = -1
    highest_count:int = 0

    for id in id_counts:
        if id_counts[id] > highest_count:
            highest_count = id_counts[id]
            highest_num = id

    total *= highest_num
    del id_counts[highest_num]


print(total)