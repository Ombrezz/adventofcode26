from collections import defaultdict

locations = defaultdict(set)

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])

### b to a
def diff(a, b):
    return (a[0] - b[0], a[1] - b[1])

def between(a, b):
    c = add(a, b)
    return (c[0] // 2, c[1] // 2)

def loc_equality(a, b):
    if a == b:
        return True
    if a[0] == b[0] and a[0] == "between":
        return a[1] == b[2] and a[2] == b[1]

def find(l, delta=(0, 0), search_stack=set()):
    global locations
    if l not in locations:
        raise Exception(l)
    locs = locations[l]
    for loc in locs:
        if loc[0] == "at":
            return add((loc[1], loc[2]), delta)
    for loc in locs:
        match loc[0]:
            case "between":
                if loc[1] in search_stack or loc[2] in search_stack:
                    continue
                try:
                    a = find(loc[1])
                    b = find(loc[2])
                except:
                    continue
                search_stack.union({loc[1], loc[2]})
                return add(between(a, b), delta, search_stack)
            case "from":
                if loc[3] in search_stack:
                    continue
                search_stack.add(loc[3])
                try:
                    return add(find(loc[3], delta=(loc[1], loc[2]), search_stack=search_stack), delta)
                except:
                    continue
    raise Exception(l)

with open("in.txt") as f:
    for l in f:
        l = l.split()
        loc = l[0]
        match l[2]:
            case "at":
                locations[loc].add(("at", *[int(x) for x in l[3].split(",")]))
            case "between":
                locations[loc].add(("between", l[3], l[5]))
            case _:
                locations[loc].add(("from", *[int(x) for x in l[2].split(",")], l[4]))

# to_add = defaultdict(set)
# for l, locs in locations.items():
#     for loc in locs:

# for l in to_add:
#     for loc in to_add[l]:
#         locations[l].add(loc)



for i in range(5):
    for l in list(locations):
        try:
            loc = find(l)
            locations[l].add(("at", *loc))
        except:
            continue
    to_add = defaultdict(set)
    for l, locs in locations.items():
        for loc in locs:
            for lo, locos in locations.items():
                for loco in locos:
                    if loc_equality(loc, loco) and l != lo:
                        if l == "PVDV" or lo == "PVDV":
                            print(l, lo, locations[l], locations[lo])
                        to_add[l].add(("from", 0, 0, lo))
                        to_add[lo].add(("from", 0, 0, l))
            match loc[0]:
                case "at":
                    continue
                case "between":
                    a = loc[1]
                    b = loc[2]
                    if "PCH" in [l]:
                        print(l, a, b)
                    if a not in locations and b not in locations:
                        continue
                    if a not in locations:
                        try:
                            c = find(l)
                            delta = diff(c, b)
                            to_add[a].add(("from", *add(c, delta), l))
                        except:
                            pass
                    if b not in locations:
                        try:
                            # print(l)
                            c = find(l)
                            delta = diff(c, a)
                            to_add[b].add(("from", *add(c, delta), l))
                        except:
                            pass
                case "from":
                    to_add[loc[3]].add(("from", -loc[1], -loc[2], l))
                    # if i == 0 and "PVDV" in to_add:
                    #     print(to_add["PVDV"])
                    #     exit()
    for l in to_add:
        for loc in to_add[l]:
            locations[l].add(loc)


# print(locations)
print(locations["X"]) # {('from', 0, 0, 'CD'), ('between', 'PCH', 'FTH'), ('from', 0, 0, 'TGKW')}
print(locations["PVDV"]) # {('from', -80, -71, 'TGKW'), ('from', -80, -71, 'CD')}
# for l in locations:
#     for loc in locations[l]:
#         if len(loc) == 4 and loc[3] == "from":
#             print(loc)
print(find("X"))