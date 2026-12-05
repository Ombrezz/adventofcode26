from collections import Counter

with open("in.txt") as f:
    l = [int(x) for x in f]
    c = Counter(l)
    p = 1
    for i in range(3):
        m = max(c, key=c.get)
        print(m)
        p *= m
        del c[m]
    print(p)