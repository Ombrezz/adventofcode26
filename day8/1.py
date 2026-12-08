seed = ""
p_start = 0
p_len = 0

with open("in.txt") as f:
    lines = [l.strip() for l in f.readlines()]
    seed = lines[0].split()[1]
    p_start = int(lines[1].split()[2])
    p_len = int(lines[2].split()[2])

password = seed

n = 1
while len(password) < p_start + p_len:
    selection = password[n-1:n+n-1]
    password += "".join(reversed(selection))
    n += 1

# print(password)
print(password[p_start-1:p_start+p_len-1])