# leaving the remnant corpse of the previous work and the scratchpad in the folder to show the world i am the next ramanujan

from math import sqrt, floor

seed = ""
p_start = 0
p_len = 0

def triangle_number(n):
    return n*(n+1)//2

def inverse_triangle_number(n):
    return (sqrt(8*n + 1) - 1)/2

def find_root_index(x, l):
    shift = x - l
    base = floor(inverse_triangle_number(shift - 1)) + 1
    roof = triangle_number(base)
    offset = roof - shift
    index = base + offset
    if index > l:
        return find_root_index(index, l)
    else:
        return index

with open("in.txt") as f:
    lines = [l.strip() for l in f.readlines()]
    seed = lines[0].split()[1]
    p_start = int(lines[1].split()[2])
    p_len = int(lines[2].split()[2])

p_start += 100000000000000
# password = seed

# n = 1
# while len(password) < p_start + p_len:
#     selection = password[n-1:n+n-1]
#     # password += selection
#     password += "".join(reversed(selection))
#     # print(n, 2*n)
#     # print(password)
#     n += 1

# print(password)
# print(password[p_start-1:p_start+p_len-1])
# for i in range(6, 70):
#     print(find_root_index(i, len(seed)))
# print(find_root_index(33, len(seed)))
# print(find_root_index(43, len(seed)))
for i in range(p_start, p_start + p_len):
    # print(find_root_index(i, len(seed)))
    print(seed[find_root_index(i, len(seed)) - 1], end="")
print()