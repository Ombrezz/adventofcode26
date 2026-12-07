from math import sqrt
from random import choice
from collections import defaultdict

connections = {}
grid = {}
saved_grid = {}
ids = []
remaining_ids = []

def neighbors4(r, c):
    for roff, coff in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        yield r + roff, c + coff

def remove_id(id):
    global grid, remaining_ids
    remaining_ids.remove(id)
    ret = []
    for cell in grid:
        if type(grid[cell]) == set:
            try:
                grid[cell].remove(id)
                ret.append(cell)
            except:
                pass
    return ret

def collapse():
    global grid, remaining_ids
    # print(grid)
    min_pos = min(grid, key=lambda k: len(grid.get(k)) if type(grid.get(k)) == set else 10000)
    possibilities = grid[min_pos].intersection(remaining_ids)
    # print(min_pos)
    grid[min_pos] = choice(list(possibilities))
    remove_id(grid[min_pos])
    

def get_connections(id):
    global connections
    try:
        return connections[id]
    except:
        return set()

def propogate(x, y):
    global connections, grid, prev_grid, ids, remaining_ids
    # prev_grid = {k: v.copy() if type(v) == set else v for k, v in grid.items()}
    id = grid[(x, y)]
    candidate_neighbors = ()
    if type(id) == set:
        if len(id) == 1:
            grid[(x, y)] = [i for i in id][0]
            id = grid[(x, y)]
            for i in remove_id(grid[(x, y)]):
                propogate(*i)
        else:
            candidate_neighbors = [set(get_connections(cand)) for cand in id]
            candidate_neighbors = candidate_neighbors[0].union(*candidate_neighbors[1:]).intersection(remaining_ids)
    if type(id) == int:
        candidate_neighbors = connections[id]
    for neighbor in neighbors4(x, y):
        if neighbor not in grid:
            grid[neighbor] = set(candidate_neighbors)
        elif type(grid[neighbor]) == set:
            temp = grid[neighbor]
            grid[neighbor].intersection_update(candidate_neighbors)
            if temp != grid[neighbor]:
                propogate(*neighbor)

with open("test.txt") as f:
    for l in f:
        k, v = l.split("-")
        connections[int(k)] = set([int(n) for n in v.split(",")])

to_add = defaultdict(set)
for k, v in connections.items():
    for id in v:
        if id not in connections:
            to_add[id].add(k)
        else:
            connections[id].add(k)
for id in to_add:
    connections[id] = to_add[id]
del to_add

while True:
    try:
        ids = set(connections.keys())
        remaining_ids = ids.copy()
        # grid = {k: v.copy() if type(v) == set else v for k, v in saved_grid.items()}
        # one layer of back propogation gets stuck
        grid = {}
        grid[(50,50)] = choice(list(ids))
        remaining_ids.remove(grid[(50,50)])
        while len(remaining_ids) > 0:
            to_iter = list(grid.keys())
            for cell in to_iter:
                propogate(*cell)
            # print(grid)
            collapse()
            for cell in grid:
                if type(grid[cell]) == set:
                    if len(grid[cell]) == 0:
                        raise Exception()
            saved_grid = {k: v.copy() if type(v) == set else v for k, v in grid.items()}
            print(len(remaining_ids))
        print(grid)
        break
    except:
        continue