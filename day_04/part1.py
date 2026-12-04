with open("./aoc/2026/day_04/data.txt") as f:
    data = f.read().split("\n")


print(data)

colours:set[str] = set("roygbv")

total:int = 0
for line in data:
    
    for length in range(1,len(line)+1):
    #line[l] fixes pattern[l%3] (unless it's a ?)
    #the pattern length is invalid if we have multiple assignments to the same l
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