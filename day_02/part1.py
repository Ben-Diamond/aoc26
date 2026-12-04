with open("./aoc/2026/day_02/data.txt") as f:
    data = f.read().split("\n")



# modulo problem; moves the difference % 6

modValues:dict[str, int] = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}

for instructions in data:
    current:str = "r"
    total:int = 0
    for i in instructions:
        diff:int = (modValues[i] - modValues[current])%6
        if diff == 0:
            total += 6
        else:
            total += diff
        current = i

        # print(diff)

    # roygbvroygbv
    print(total)