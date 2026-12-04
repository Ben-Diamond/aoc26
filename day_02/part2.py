with open("./aoc/2026/day_02/data.txt") as f:
    data = f.read().split("\n")



# modulo problem; moves the difference % 6

modValues:dict[str, int] = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}

for instructions in data:
    #put all instructions in order. all the r, v, b,... backwards
    # total = 6*number of duplicates...

    counts = {modValues[x]:instructions.count(x) for x in "roygbv"}
    total:int = 0

    last_used:int = 0
    total = 6*(counts[0])
    for c in (5,4,3,2,1):
        if counts[c] == 0:
            continue
        total += (c - last_used)%6  #jump from last_used to c
        total += 6*(counts[c]-1)
        last_used = c
    print(total)
    
