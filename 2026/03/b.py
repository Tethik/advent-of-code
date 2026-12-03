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



def getLines(y, x, size): 
    t = "".join(lines[y][x:x+size])
    r = "".join([lines[y+i][x+size-1] for i in range(size)])
    l = "".join([lines[y+i][x] for i in range(size)][::-1])
    b = "".join(lines[y+size-1][x:x+size][::-1])

    # print("t",t)
    # print("r",r)
    # print("b",b)
    # print("l",l)    
    # print()

    return [t,r,l,b]

# squares starting if pos is nw corner
def squares(y: int, x: int):   
    if y == len(lines) - 1:
        return 0

    if x == len(lines[0]) - 1:
        return 0
    
    c = 0    
    for size in range(2, len(lines)+1):
        try:
            ls = getLines(y,x,size)            
            for i in range(size-1):
                if all(l[i] == "#" for l in ls):
                    print(i, ls)
                    c += 1            
        except:
            # print("err", x, y, size)
            pass
        

    return c


s = 0
for y, row in enumerate(lines):
    for x, c in enumerate(row):
        s += squares(y, x)
        print(y,x,s)


print()
print()
getLines(0,0,5)
            
print(s)



