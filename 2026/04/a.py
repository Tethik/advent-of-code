import sys
import re
import itertools

def match(patt, barcode):    
    for i, c in enumerate(barcode):
        if c == "?":
            continue
        if patt[i % len(patt)] != c:
            return False
    return True

assert match("rgb", "rgbrgbrgbr")
assert match("vr", "?rv")
assert match("ovyvo", "o??v???y")
assert match("r", "???")
assert match("b", "??b?????")
assert match("rov", "r???ov?")
assert match(["r","o","v"], "r???ov?")


def shortestPatt(barcode) -> list[str]:
    chars = set(barcode) - set(["?"])
    if len(chars) == 0: # null case for full ???? cases
        chars = set(["r"])

    # By length
    for i in range(1, len(barcode)+1):                
        trial = list(barcode[:i])
        unknowns = [u for u in re.finditer(r"\?", barcode[:i])]
        if len(unknowns) == 0:            
            if match(trial, barcode):            
                return trial            
            continue

        combos = [c for c in itertools.permutations(chars, len(unknowns))] # undo this later               

        for c in combos:                                    
            for j, u in enumerate(unknowns):                                  
                trial[u.start()] = c[j]

            # print(trial, barcode)
            if match(trial, barcode):                
                return trial

    return "wut"
                

assert len(shortestPatt("r???ov?")) == 3
assert len(shortestPatt("?????")) == 1
assert len(shortestPatt("a????")) == 1
assert len(shortestPatt("aa???")) == 1
assert len(shortestPatt("aaa??")) == 1
assert len(shortestPatt("baa?c")) == 5
assert len(shortestPatt("vbr")) == 3
assert len(shortestPatt("vbb")) == 3
assert len(shortestPatt("vvv")) == 1
assert len(shortestPatt("bo?v?")) == 4

s = 0
for line in sys.stdin:
    barcode = line.strip()
    if barcode == "":
        continue
    
    patt = shortestPatt(barcode)
    print(barcode, patt, len(patt))    
    s += len(patt)
    
print()
print(s)
print()

# 7856 too low, 86?? too high

