"""Finite toric packing, correlated reports and a two-layer decoding test."""
from itertools import product
from fractions import Fraction as Q

d = 2
vertices = list(product(range(d), repeat=2))
edges = [(x, y, j) for x, y in vertices for j in range(2)]


def has_flux(mask):
    """An even subgraph with horizontal winding 1 and vertical winding 0 mod 2."""
    odd = set()
    horizontal = vertical = 0
    for k, (x, y, j) in enumerate(edges):
        if not mask >> k & 1:
            continue
        odd.symmetric_difference_update({(x, y), ((x + 1 - j) % d, (y + j) % d)})
        horizontal ^= j == 0 and x == 0
        vertical ^= j == 1 and y == 0
    return not odd and horizontal and not vertical


cycles = [m for m in range(1 << len(edges)) if has_flux(m)]


def packing(mask, m):
    if m == 0:
        return True
    return any(packing(mask ^ c, m - 1) for c in cycles if c & mask == c)


def height(mask, m):
    # Directed difference constraints on dual faces at their lower-left corners.
    arcs = []
    for k, (x, y, j) in enumerate(edges):
        cost = int(bool(mask >> k & 1))
        a = ((x - j) % d, (y - 1 + j) % d)
        z = (x, y)
        shift = m * int(j == 0 and y == 0)
        arcs.extend([(a, z, cost - shift), (z, a, cost + shift)])
    h = {a: 0 for a in vertices}
    for _ in vertices:
        changed = False
        for a, z, c in arcs:
            if h[z] > h[a] + c:
                h[z] = h[a] + c
                changed = True
        if not changed:
            return True
    return False


for m in (1, 2):
    masks = list(range(1 << len(edges)))
    assert all(height(mask, m) == packing(mask, m) for mask in masks)
    count = sum(height(mask, m) for mask in masks)
    assert count == {1: 126, 2: 16}[m]
    print("flux", m, "feasible masks", count)

# A shared even-parity report has likelihoods in ratio 9 to 1.
states = [(a, b, 9 if a == b else 1) for a, b in product(range(2), repeat=2)]


def signed(moment):
    return Q(sum(w * (-1)**moment(a, b) for a, b, w in states),
             sum(w for a, b, w in states))


joint = signed(lambda a, b: a + b)
marginal_product = signed(lambda a, b: a) * signed(lambda a, b: b)
assert joint == Q(4, 5) and marginal_product == 0
print("shared-report bias", joint, "product of individual biases", marginal_product)

# A transverse slice of a strip with two constrained columns and two layers.
# Each layer has three spatial edges, followed by two temporal edges.
# None denotes a free boundary endpoint.
slice_edges = [(None, 0), (0, 1), (1, None),
               (None, 2), (2, 3), (3, None), (0, 2), (1, 3)]


def boundary(mask):
    syndrome = 0
    for k, pair in enumerate(slice_edges):
        if mask >> k & 1:
            for x in pair:
                if x is not None:
                    syndrome ^= 1 << x
    return syndrome


def cut(mask):
    return ((mask >> 1) ^ (mask >> 4)) & 1


fits = {}
for x in sorted(range(256), key=int.bit_count):
    fits.setdefault(boundary(x), x)
mistakes = []
for actual in range(256):
    fitted = fits[boundary(actual)]
    if cut(actual) != cut(fitted):
        diff = actual ^ fitted
        assert diff.bit_count() >= 3
        assert 2 * (actual & diff).bit_count() >= diff.bit_count()
        mistakes.append(actual)
assert len(fits) == 16 and len(mistakes) == 128
assert min(x.bit_count() for x in mistakes) == 2
print("two-layer syndromes", len(fits), "minimum faults for a wrong cut", 2)
