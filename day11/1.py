prg = []
acc = 2026

def cond(o, n):
    match o:
        case "<":
            return acc < n
        case ">":
            return acc > n

def exec(o, n):
    global acc
    match o:
        case "add":
            acc += n
        case "sub":
            acc = n - acc

with open("in.txt") as f:
    for l in f:
        l = l.split()
        instruction = ()
        condition = ()
        if len(l) == 9:
            condition = (l[7], int(l[8]))
        if l[4].removeprefix("-").isnumeric():
            instruction = ("add", int(l[4]))
        elif l[2].removeprefix("-").isnumeric():
            instruction = ("sub", int(l[2]))
        prg.append((*instruction, *condition))

for instruction in prg:
    if len(instruction) == 4:
        if cond(instruction[2], instruction[3]):
            exec(instruction[0], instruction[1])
    else:
        exec(instruction[0], instruction[1])

print(acc)