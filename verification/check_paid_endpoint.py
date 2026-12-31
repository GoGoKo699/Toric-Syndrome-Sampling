from itertools import product
from math import exp, log, prod

q = .13
bits = list(product(range(2), repeat=4))
def walk(path, counts, likelihood):
    if len(path) == 6:
        mass = max(likelihood)/sum(likelihood)
        a = log((1-q)/q)
        assert mass <= 1/(1+sum(exp(-a*k) for k in counts))+1e-12
        return 1
    i = sum(path) % 4
    j = (i+1+len(path)%2) % 4
    c = [v+int(k in (i,j)) for k,v in enumerate(counts)]
    return sum(walk(path+[y],c,[w*(1-q if x[i]^x[j]==y else q)
                    for x,w in zip(bits,likelihood)]) for y in range(2))

assert walk([], [0]*4, [1.]*16) == 64
print("Adaptive parity records checked: 64")
