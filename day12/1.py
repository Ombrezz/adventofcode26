from collections import deque

rooms = {}
room_weights = {}

def recurse(id, mundane=True):
    global rooms
    room = rooms[id][0]
    side_length = len(room)
    out = ["" for _ in range(side_length ** 2)]
    for i, row in enumerate(room):
        for other in row:
            other_room = rooms[other][int(mundane)]
            for j, o_row in enumerate(other_room):
                out[5 * i + j] += o_row
    return out

def neighbors4(r, c):
    for roff, coff in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        yield r + roff, c + coff

def in_bounds(r, c, s):
    return r >= 0 and r < s and c >= 0 and c < s

def walkable(r, c, g, i, dir):
    if g[c][r] == "#":
        return False
    return g[c][r] == "." or room_weights[(g[c][r], i, dir)] != ()

def weight(r, c, g, i, dir):
    global room_weights
    return 1 if g[c][r] == "." else room_weights[(g[c][r], i, dir)]

def dfs(graph, starts, weight_layer, dir):
    side_length = len(graph)
    visited = set()
    queue = deque(starts)

    dists = {start: 0 for start in starts}

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            neighbors = neighbors4(*node)
            neighbors = filter(lambda n: in_bounds(*n, side_length), neighbors)
            neighbors = filter(lambda n: walkable(*n, graph, weight_layer, dir), neighbors)
            for neighbor in neighbors:
                if neighbor not in visited:
                    queue.append(neighbor)
                    dists[neighbor] = dists[node] + weight(*neighbor, graph, weight_layer, dir)

    elligible_ending_dists = ()
    if dir:
        elligible_ending_dists = map(lambda d: dists[d] if d[1] == side_length - 1 else 1 + side_length ** 2, dists)
    else:
        elligible_ending_dists = map(lambda d: dists[d] if d[0] == side_length - 1 else 1 + side_length ** 2, dists)    
    return min(elligible_ending_dists)

def analyze(graph, weight_layer, dir):
    side_length = len(big_room)
    starts = ()
    if dir:
        starts = [(i, 0) for i in range(side_length) if big_room[0][i] == "."]
    else:
        starts = [(0, i) for i in range(side_length) if big_room[i][0] == "."]    
    res = dfs(big_room, starts, weight_layer, dir)
    return res if res <= side_length ** 2 else ()

with open("test.txt") as f:
    cycle = 0
    id = ()
    recursive = []
    mundane = []
    for l in f:
        l = l.strip()
        if l:
            match cycle:
                case 0:
                    id = l.split('"')[1]
                    recursive = []
                    mundane = []
                case 1:
                    recursive.append(l)
                case 2:
                    mundane.append(l)
        else:
            cycle += 1
            cycle %= 4
            if cycle == 2:
                rooms[id] = (recursive, mundane)
                side_length = len(recursive)
print(rooms)
for room in rooms:
    big_room = recurse(room)
    print(room)
    print(big_room)
    room_weights[(room, 0, False)] = analyze(big_room, 0, False)
    room_weights[(room, 0, True)] = analyze(big_room, 0, True)
for i in range(1, 2): # test small vals
    print(room_weights)
    for room in rooms:
        big_room = recurse(room, mundane=False)
        room_weights[(room, i, False)] = analyze(big_room, i, False)
        room_weights[(room, i, True)] = analyze(big_room, i, True)
print(room_weights)

### BAD!!!! This assumes each sub unit can be solved in isolation, then chains them to create compound paths
### Doesn't work because some tiles can't be solved in isolation and need other tiles next to them to make valid paths
### This whole programs works PERFECTLY for the wrong problem!!!