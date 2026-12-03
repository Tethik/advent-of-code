import sys

lines = list[str]()

for line in sys.stdin:
    lines.append(line.strip())
    print(line.strip())
print()


def isTree(y, x):
    if x < 0 or x >= len(lines[0]):
        return False
    if y < 0 or y >= len(lines):
        return False
    return lines[y][x] == "#"


# squares starting if pos is nw corner
def squares(y: int, x: int):   
    if y == len(lines) - 1:
        return 0

    if x == len(lines[0]) - 1:
        return 0
    
    c = 0
    for size in range(1, len(lines)):
        # nw implicit
        ne = (y, x+size)
        sw = (y+size, x)
        se = (y+size, x+size)
        if all(isTree(*p) for p in [ne, sw, se]):
            c += 1

    return c


s = 0
for y, row in enumerate(lines):
    for x, c in enumerate(row):
        if c != '#':
            continue

        s += squares(y, x)
        print(y,x,s)

            
print(s)