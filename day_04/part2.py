with open("./aoc/2026/day_04/data.txt") as f:
    data = f.read().split("\n")


print(data)

colours:set[str] = set("roygbv")

line = "".join(data)
print(line)


# algorithm works for big patterns too!
total:int = 0
    
for length in range(1,len(line)+1):
    pattern = ["?"]*length
    for l in range(len(line)):
        colour:str = line[l]
        if colour == "?":
            continue
        if pattern[l%length] != "?" and pattern[l%length] != colour:
            #invalid: assigned colour does not match new colour
            break
        pattern[l%length] = colour
    else: #lol
        total += length
        print(length,line,pattern)
        break
print(total)

# 7202 is too low!