from itertools import product

def square_detect(x, y, s, g):
    points = product([x, x + s], [y, y + s])
    return all([g[point[0]][point[1]] == "#" for point in points])

def safe_fetch(x, y, g):
    if x < 0 or y < 0:
        return "."
    try:
        return g[x][y]
    except:
        return "."

def squares_detect(x, y, s, g):
    subs = []
    for i in range(s):
        a, b = i, s - i
        deltas = [[a, b], [b, -a], [-a, -b]]
        points = [[x, y]]
        for i in range(3):
            points.append([points[i][0] + deltas[i][0], points[i][1] + deltas[i][1]])
        subs.append(all([safe_fetch(point[0], point[1], g) == "#" for point in points]))
    return sum(subs)

with open("in.txt") as f:
    grid = [l.strip() for l in f]
    t = 0
    for i, line in enumerate(grid):
        for j, cell in enumerate(line):
            if cell == "#":
                expand = max(len(grid) - i, len(line) - j)
                for s in range(1, expand):
                    t += squares_detect(i, j, s, grid)
    print(t)