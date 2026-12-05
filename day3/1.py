from itertools import product

def square_detect(x, y, s, g):
    points = product([x, x + s], [y, y + s])
    return all([g[point[0]][point[1]] == "#" for point in points])

with open("in.txt") as f:
    grid = [l.strip() for l in f]
    t = 0
    for i, line in enumerate(grid):
        for j, cell in enumerate(line):
            if cell == "#":
                expand = min(len(grid) - i, len(line) - j)
                for s in range(1, expand):
                    t += square_detect(i, j, s, grid)
    print(t)