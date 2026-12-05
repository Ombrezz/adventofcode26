from itertools import product

def normalize(n):
    if n == "":
        return "0"
    return str(int(n))

def button(n: str, b: str):
    if b == "oct":
        return oct(int(n)).removeprefix("0o")
    elif b == "bksp":
        return n[:-1]
    elif b[0] == "*":
        return str(int(n) * int(b[1:]))
    elif b[0] == "/":
        return str(int(n) // int(b[1:]))
    elif "->" in b:
        f, t = b.split("->")
        return n.replace(f, t)
    elif b.isdigit():
        return str(int(n + b)) # conversion to clear leading zeros
    else:
        print("UH OH")
        exit()

def capped_button(n, b):
    old_n = n
    n = normalize(button(n, b))
    if len(n) > 4:
        n = old_n
    return n

with open("in.txt") as f:
    l = f.readline().strip()
    buttons_raw = l.split()
    buttons = [b[1:-1] for b in buttons_raw]

    reachable = set([0])
    count = 0
    # this is NOT the right way to solve this
    # original loop was bounded at 10000, then i saw when the length stopped climbing
    while len(reachable) != 8790:
        count += 1
        if count & 1023 == 0:
            print("c", count, len(reachable))
        for b in buttons:
            to_add = []
            for r in reachable:
                to_add.append(capped_button(str(r), b))
            [reachable.add(int(a)) for a in to_add]
    print(len(reachable))
    print(sum(reachable))