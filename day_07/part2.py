import numpy as np
with open("./aoc/2026/day_07/data.txt") as f:
    data = f.read().split("\n")

# identical to part 1.
# find LHS
coord_indices:dict[str, int] = {}
i:int = 0
for line in data:
    label = line.split(" ")[0]
    if label not in coord_indices:
        coord_indices[label] = i
        i += 1

    # other variables are only on the RHS!
    if "from" in line:
        label = line.split("from ")[1]
        if label not in coord_indices:
            coord_indices[label] = i
            i += 1
    elif "between" in line:
        label = line.split("between ")[1].split(" ")[0]
        if label not in coord_indices:
            coord_indices[label] = i
            i += 1
        label = line.split("between ")[1].split(" ")[2]
        if label not in coord_indices:
            coord_indices[label] = i
            i += 1

# assemble matrix!
M = np.zeros((len(data),i))
bX = np.zeros((len(data)))
bY = np.zeros((len(data)))

# print(i, len(data), coord_indices)

for i,line in enumerate(data):
    label = line.split(" ")[0]
    # e.g 'C is +10, -5 from D' -> C - D = 10 in X, and C - D = -5 in Y

    j = coord_indices[label]
    if "is at" in line:
        x,y = tuple(map(int,line.split("is at")[1].split(",")))
        

        M[i, j] = 1
        bX[i] = x
        bY[i] = y
    # underdetermined system? - ignore duplicate equations...?
    elif "from" in line:
        x,y = tuple(map(int,line.split("is ")[1].split(" from")[0].split(",")))
        label2 = line.split("from ")[1]
        j2 = coord_indices[label2]

        # A = (x,y) + B => A - B = (x,y)
        M[i, j] = 1
        M[i, j2] = -1
        bX[i] = x
        bY[i] = y
    elif "between" in line:
        label2 = line.split("between ")[1].split(" ")[0]
        label3 = line.split("between ")[1].split(" ")[2]

        j2 = coord_indices[label2]
        j3 = coord_indices[label3]

        # A = (B + C)/2 => A - B/2 - C/2 = 0
        M[i, j] = 1
        M[i, j2] = -0.5
        M[i, j3] = -0.5
    else:
        raise ValueError(f"No instruction for {line}")

X = np.round(np.linalg.lstsq(M, bX, -1)[0]).astype(int)
Y = np.round(np.linalg.lstsq(M, bY, -1)[0]).astype(int)
print(X[coord_indices["X"]], Y[coord_indices["X"]])