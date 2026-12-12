prg = []
acc = 2026
inputs = set()
verified = set()

def cond(o, n, acc):
    match o:
        case "<":
            return acc < n
        case ">":
            return acc > n


def exec(o, n, acc):
    match o:
        case "add":
            return acc + n
        case "sub":
            return n - acc


def r_exec(o, n, acc):
    match o:
        case "add":
            return acc - n
        case "sub":
            return n - acc

with open("test.txt") as f:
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

# for instruction in prg:
#     if len(instruction) == 4:
#         if cond(instruction[2], instruction[3]):
#             exec(instruction[0], instruction[1])
#     else:
#         exec(instruction[0], instruction[1])

def analyze(acc, i):
    global prg
    # print(acc, i)
    ins = prg[i]
    if i < 0:
        inputs.add(acc)
        return
    before = r_exec(ins[0], ins[1], acc)
    if len(ins) == 2:
        analyze(before, i - 1)
    else:
        if cond(ins[2], ins[3], before):
            if not cond(ins[2], ins[3], acc):
                analyze(acc, i - 1)
            analyze(before, i - 1)
        else:
            analyze(acc, i - 1)

analyze(acc, len(prg) - 1)

for inp in inputs:
    acc = inp
    for instruction in prg:
        if len(instruction) == 4:
            if cond(instruction[2], instruction[3], acc):
                acc = exec(instruction[0], instruction[1], acc)
        else:
            acc = exec(instruction[0], instruction[1], acc)
    if acc == 2026:
        verified.add(inp)


print(verified)
print(len(inputs))
print(len(verified))