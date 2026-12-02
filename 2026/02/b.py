import sys
from collections import defaultdict, Counter

states = "roygbv"

# rank states by distance
distmap = defaultdict(lambda: [])

for i, s in enumerate(states):
    for j in range(0, len(states)):
        distmap[s].append(states[(i - j) % len(states)]) 

# print(distmap)

for line in sys.stdin:
    program = line.strip()    


# might be possible to count + multiply, but going naive
counts = Counter(program)

newProgram = ""
t = 0
for step in program:
    current = states[t % len(states)]
    for d, better in enumerate(distmap[current]):        
        if counts[better] > 0:
            t += len(states) - d
            counts[better] -= 1
            newProgram += better
            break


print(newProgram)
print(t)


