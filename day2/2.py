from collections import Counter

ROAD = "roygbv" 

def calc(prog):
    i = 0
    for char in prog:
        i += 1
        while char != ROAD[i % len(ROAD)]:
            i += 1
    print(i)

raw_program = ""
with open("in.txt") as f:
    raw_program = f.readline().strip()

c = Counter(raw_program)

new_program_parts = [char * c[char] for char in ROAD]
new_program = new_program_parts[0] + "".join(new_program_parts[5:0:-1])

calc(new_program)