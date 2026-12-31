# Many disjoint changes of one logical sign

The lower bound needs a family of equally likely changes of the noise
that all affect the same logical bit. They must affect disjoint sets of
physical events. This section constructs such a family from the event
times alone.

## Open edges

During one window of length $`B`$, call a primal edge open if its
Poisson clock rings at least once. Different edges are independent and the
closed probability is $`e^{-B}`$. Give the dual edge crossing an open edge
cost one and all other dual edges cost zero.

With probability $`1-e^{-\Omega(d)}`$, every simple noncontractible dual
cycle has cost at least half its length. Such a cycle of length $`l`$
uses distinct edges and has $`l\ge d`$. For it to violate the bound at
least half its edges must have cost zero. A union bound gives failure
probability at most

```math
\sum_{l\ge d}4d^2\,3^{l-1}2^l e^{-Bl/2},
```

which decays exponentially for $`B\ge8`$. The first step has four
choices, and a simple continuation never immediately backtracks.

Put $`m=\lfloor d/2\rfloor`$. Every closed dual walk of vertical
winding $`v`$ now costs at least $`m|v|`$. Split the walk at repeated
vertices until simple cycles and backtracks remain. Each simple cycle
of vertical winding $`v_i`$ has length at least $`d|v_i|`$, winding
adds, and backtracks have zero winding and nonnegative cost.

## An integer height on the cover

Lift the dual graph to the infinite square grid and choose one face
center $`o`$. Prescribe the height $`mv`$ at $`o+(ud,vd)`$ for all
integers $`u,v`$. With $`D`$ the minimum path cost, extend the height by

```math
h(x)=\min_{u,v\in\mathbb Z}
\left[mv+D\big(o+(ud,vd),x\big)\right].
```

Every path between prescribed points projects to a closed walk. The
winding bound makes the prescriptions consistent. Appending any fixed
path from $`x`$ to $`o`$ also gives a finite lower bound on the displayed
integers, so their minimum exists. The height agrees with the prescriptions
and changes by at most the cost of any traversed edge. Periodicity of the
costs gives

```math
h(x+(ud,vd))=h(x)+mv .
```

## Splitting a flux into individual cycles

For each residue $`a=0,\ldots,m-1`$ define

```math
H_a(x)=\left\lfloor\frac{h(x)-a}{m}\right\rfloor .
```

Use the difference of $`H_a`$ across a dual edge as the flow on the
crossed primal edge, rotating the gradient by a quarter turn with a
consistent sign. These differences are periodic because the height
increments under deck translations are constant. Their divergence
vanishes around each primal vertex by telescoping.

A dual edge of cost zero has no height jump. A unit jump belongs to
exactly one residue. The resulting flows have disjoint supports, all on
open edges. The vertical period increment of $`H_a`$ is one and the
horizontal increment is zero. Summing along the two dual periods gives
these two fluxes, up to the choice of overall orientation.

Reduce each flow modulo two. Its support is an even subgraph of the
primal grid with odd horizontal and even vertical winding. The subgraph
may have several connected components. Its homology class is the same
nonzero class for every residue. This is all the
[statistical converse](converse.md#equal-prior-toggles) needs.

The construction also explains the finite feasibility test in
[verification](../verification/README.md). A finite set of height
inequalities on one period can encode the prescribed increment across
the seam.
