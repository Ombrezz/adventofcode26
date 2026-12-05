ROAD = "roygbv" 

with open("in.txt") as f:
    i = 0
    for char in f.readline().strip():
        i += 1
        while char != ROAD[i % len(ROAD)]:
            i += 1
    print(i)