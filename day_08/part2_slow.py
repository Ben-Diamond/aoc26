with open("./aoc/2026/day_08/data.txt") as f:
    data = f.read().split("\n")

# it's just about fast enough (20 seconds or so)

seed = data[0].split(": ")[1]
pw_start = int(data[1].split(": ")[1]) + 100000000000000
pw_end = pw_start + int(data[2].split(": ")[1]) - 1

# N = 1,2,3,...
# at step N, take the first N letters from location N (N:2N-1), and append them to the end, but reversed (inclusive!)
# N=1 gives (1:1) added, N=2 gives (2:3), 3 gives (3:5)

# define a series of ranges, with a corresponding data value which tells us where they copied from
# seed = 'abcde'
# e.g. (1, 5) -> ORIGINAL, (6,6) -> (1,1), (7,8) -> (2,3), (9,11) -> (3,5)
# the values are easy to generate. the total length of the string after step N is length(seed) + sum_(n=0 to N) N = length(seed) + (N+1)N/2
# then the next data point is L+1 -> L+N

L:int = len(seed) #current length of the pattern
ranges:list[tuple[int, int]] = [(1,5)] # ORDERED list of ranges
# range_mappings:dict[tuple[int, int], tuple[int, int]] = {} #tells us where those ranges are mapped to
range_mappings:list[tuple[int, int]] = [(-1, -1)]
N:int = 0
while L < pw_end:
    N += 1
    next_range = (L+1,L+N)
    ranges.append(next_range)
    range_mappings.append((N,(2*N)-1))
    L += N

#want location 60 (for example); find the range it's in, and the range that points to
#if n is mapped from somewhere in (x,y) -> (a,b) then if n = x + r, n -> b-r
# e.g. 13 in (12, 15) -> (4,7) then 13 = 12 + 1 -> 7-1=6
# repeat until we hit an oringal letter (mapping = (-1, 1))

def find_index_of(n:int, max_i:int) -> int:
    i:int = max_i
    while ranges[i][0] > n:
        i -= 1
    return i


def find_letter(n, i):
    while True:
        i = find_index_of(n, i)
        x, y = ranges[i]
        a, b = range_mappings[i]
        if a == -1: #original!
            return seed[n-1]

        n = b - (n-x)
print("finding now")
pw = ""
for n in range(pw_start, pw_end + 1):
    pw += find_letter(n, len(ranges) - 1)
print(pw)