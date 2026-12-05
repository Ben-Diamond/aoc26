from typing import Callable
with open("./aoc/2026/day_05/data.txt") as f:
    data = f.read().split("\n")

data:list[str] = data[0].split(" ")
instructions:dict = {}
args:dict = {}

print(data)

for inst in data:
    if len(inst) == 3: #[A]
        args[inst] = inst[1]
        instructions[inst] = lambda t, v: v if t=="0" else t+v
    elif inst[1] == "*": #[*A]
        args[inst] = int(inst[2])
        instructions[inst] = lambda t, v: str(v*int(t))
    elif inst[1] == "/": #[/A]
        args[inst] = int(inst[2])
        instructions[inst] = lambda t, v: str(int(t)//v)
    elif inst[2:4] == "->": #[A -> B] (they are single digits!)
        args[inst] = (inst[1], inst[4])
        instructions[inst] = lambda t,v: t.replace(v[0],v[1])
    elif inst == "[oct]":
        args[inst] = ""
        instructions[inst] = lambda t,_: oct(int(t))[2:]
    elif inst == "[bksp]":
        args[inst] = ""
        instructions[inst] = lambda t,_: "0" if len(t)==1 else t[:-1]
    else:
        raise ValueError(f"The instruction {inst} has no mapping!")

discovered:set[str] = {"0"}
print(instructions)

queue:set[str] = {"0"}
# try every instruction on every item in the queue 3 times
while True:
    newq:set[str] = set()
    for t in queue:
        for inst in instructions:
            t2:str = instructions[inst](t, args[inst])
            if t2 not in discovered and len(t2) <= 4:
                discovered.add(t2)
                newq.add(t2)
    queue = newq.copy()
    if len(queue) == 0:
        break
    
print(sorted(list(map(int, discovered))))
print(sum(list(map(int, discovered))))
