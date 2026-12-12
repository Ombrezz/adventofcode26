prg = []
acc_table = [ 412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
        448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
        478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507 ]
acc = 0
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

step_table = [set() for i in range(len(prg))]

for a in acc_table:
    acc = a
    for i, instruction in enumerate(prg):
        if len(instruction) == 4:
            if cond(instruction[2], instruction[3]):
                # print(acc, "", end="")
                exec(instruction[0], instruction[1])
                # print(instruction, acc)
                print(i, acc)
                step_table[i].add(acc)
            # else:
                # print(acc, "", end="")
                # print(instruction, acc, "X")
        else:
            print(i, acc)
            exec(instruction[0], instruction[1])
            # print(instruction, acc)
            step_table[i].add(acc)
    print("--> ", acc)
print("\n".join([" ".join([str(i) for i in line]) for line in step_table]))
# print(step_table)