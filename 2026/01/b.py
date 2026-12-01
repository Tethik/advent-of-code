import sys
import math
from collections import Counter

c = Counter()
for line in sys.stdin:
    i = line.strip()    
    c[int(i)] -= 1

# print(c.most_common(3))
print(math.prod(v for v, _ in c.most_common(3)))


