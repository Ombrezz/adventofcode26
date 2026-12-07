locations = {}

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def between(a, b):
    c = add(a, b)
    return (c[0] // 2, c[1] // 2)

def find(l, delta=(0, 0)):
    global locations
    loc = locations[l]
    match loc[0]:
        case "at":
            return add((loc[1], loc[2]), delta)
        case "between":
            a = find(loc[1])
            b = find(loc[2])
            return add(between(a, b), delta)
        case "from":
            return add(find(loc[3], delta=(loc[1], loc[2])), delta)

with open("in.txt") as f:
    for l in f:
        l = l.split()
        loc = l[0]
        match l[2]:
            case "at":
                locations[loc] = ("at", *[int(x) for x in l[3].split(",")])
            case "between":
                locations[loc] = ("between", l[3], l[5])
            case _:
                locations[loc] = ("from", *[int(x) for x in l[2].split(",")], l[4])

print(find("SHOVEL"))