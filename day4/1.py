from itertools import islice
from collections import Counter

# https://stackoverflow.com/a/22045226
def chunk(it, size):
    it = iter(it)
    return iter(lambda: tuple(islice(it, size)), ())

def get(a, b, c):
    try:
        return a[b][c]
    except:
        return "?"

with open("in.txt") as f:
    cost = 0
    for l in f:
        l = l.strip()
        got_cost = False
        for i in range(1, len(l)):
            chunked = list(chunk(l, i))
            failed = False
            for j in range(i):
                col = []
                for c in range(len(chunked)):
                    col.append(get(chunked, c, j))
                c = Counter(col)
                if len(c) == 1 or (len(c) == 2 and "?" in c):
                    continue
                else:
                    failed = True
                    break
            if not failed:
                cost += len(chunked[0])
                got_cost = True
                break
        if not got_cost:
            cost += len(l)
print(cost)
