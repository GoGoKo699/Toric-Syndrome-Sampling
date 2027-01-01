from math import log,exp,tanh
from itertools import product
q=.12
for bits in product([0,1], repeat=6):
    odds=tanh(.000001/4)
    ratios=[((1-q)/q)**sum((2*b-1)*z for b,z in zip(bits,x)) for x in product([0,1],repeat=6)]
    assert odds*max(ratios)<1
for d in [1000,10000,100000]:
    h=1/d**2
    logp=d*d/3*log((1+exp(-h/2))/2)
    assert abs(logp+1/12)<1e-5
print('Posterior odds and terminal parity scale OK')
