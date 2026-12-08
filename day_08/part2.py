import numpy as np
with open("./aoc/2026/day_08/data.txt") as f:
    data = f.read().split("\n")

# many off by one things beause L was only assigned at the end of my of my loop instead of the start

seed = data[0].split(": ")[1]
pw_start = int(data[1].split(": ")[1]) + 100000000000000
pw_end = pw_start + int(data[2].split(": ")[1]) - 1

############### reference loop ############
# N:int = 0
# while L < pw_end:
#     N += 1
#     next_range = (L+1,L+N)
#     ranges.append(next_range)
#     range_mappings.append((N,(2*N)-1))
#     L += N
############################################


# closed form expression?
# (L+1, L+N) -> (N,2N-1) is known!
# L + 1 + r -> 2N-1 - r
# note that L_0 = len(seed), L_N = L_(n-1) + n => L_N = len(seed) + (N+1)N/2 = L_0 + (N+1)N/2 = L_0 + 0.5*(N^2 + N)

# L_0 + 0.5*(N^2 + N) + 1, L_0 + 0.5*(N^2 + 3N) -> (N, 2N-1)
# L_0 + 0.5*(N^2 + N) + 1 +r -> 2N-1-r
# find the N where n falls between (L+1, L+N) by finding an exact root
# N^2 + N + 2 + 2L_0 - 2n = 0
# N = (-1 +- sqrt(1-4(2 + 2L_0-2n)))/2
# = (-1 +- sqrt(-7 + 8n - 8L_0))/2
# this gives a solution for N-1!!! (because L+1 is assigned to the range BEFORE incrementing L)

L_0:int = len(seed)
disc = lambda n: -7 + 8*n - 8*L_0
find_N = lambda n, disc: 1 + int((-1 + np.sqrt(disc))/2)

def find_letter(n):
    while True:
        d = disc(n)
        if d < 0:
            # found original!
            i = 0
            return seed[n-1]
            
        else:
            i = find_N(n, d) - 1
        L = L_0 + int((i+1)*i/2)
        r = n - L - 1
        n = 2*(i+1) - 1 - r
print("finding now")
pw = ""
for n in range(pw_start, pw_end + 1):
    pw += find_letter(n)
print(pw)