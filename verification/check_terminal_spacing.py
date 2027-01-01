"""How fast must the last toric reports arrive?"""
from math import log, exp, isclose

d = 7
signatures = {}
for x in range(d):
    for y in range(d):
        for dx, dy in ((1, 0), (0, 1)):
            stars = {("s", x, y), ("s", (x+dx)%d, (y+dy)%d)}
            faces = {("f", x, y), ("f", (x-dy)%d, (y-dx)%d)}
            for op, support in (("X", faces), ("Z", stars), ("Y", stars | faces)):
                signatures[x, y, dx, dy, op] = frozenset(support)
assert len(set(signatures.values())) == 6*d*d
for a in signatures.values():
    for b in signatures.values():
        if a != b:
            assert 2*len(a & b)-len(b) < len(a)
factor = sum(2/len(v) for v in signatures.values())/(4*d*d)
assert factor == 1.25
q = 0.1
D = (1-2*q)*log((1-q)/q)
spacing = -D*log(.99)/factor
assert .014 < spacing < .0143 and isclose(exp(-factor*spacing/D), .99)
print("Coefficient for 99% fidelity", spacing)
print("OK")
