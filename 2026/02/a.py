import sys

states = "roygbv"


for line in sys.stdin:
    program = line.strip()    
    

t = 0
s = 0
for step in program:
    # seek
    t += 1
    s = (s + 1) % len(states)
    while states[s] != step:
        t += 1
        s = (s + 1) % len(states)
    print(step, states[s], t)

print(t)


