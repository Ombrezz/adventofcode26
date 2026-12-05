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

with open("in.txt") as f:
    l = f.readline().strip()
    buttons_raw = l.split()
    buttons = [b[1:-1] for b in buttons_raw]

    reachable = set()
    for i in range(4):
        for perm in product(buttons, repeat=i):
            n = "0"
            for b in perm:
                n = normalize(button(n, b))
            reachable.add(int(n))
    print(sum(reachable))