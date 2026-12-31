# Four narrow strips suffice

Work in the [continuous-time model](README.md#noise-and-measurements).
Track the $`Z`$ component of each Pauli on the primal graph. Its boundary
is the star syndrome. The analogous $`X`$ chain lives on the dual graph
and has the plaquette syndrome as boundary. All chain additions below
are modulo two.

## What the final decoder needs

Fix a vertical and a horizontal cut winding around the torus. A vertical
cut crosses horizontal edges between two consecutive columns. The cut
parity of a chain is the number of its crossing edges modulo two.

Two primal chains with the same syndrome differ by a cycle. On a square
torus a cycle with zero parity on both cuts is a sum of plaquette
boundaries. One way to see this is to assign a bit to one face and
propagate it across adjacent faces, changing it exactly on crossing
edges of the cycle. The cycle condition gives consistency around each
vertex. The two cut parities give consistency around the two independent
periods, so the marked faces have precisely that cycle as boundary.
The same argument with primal and dual exchanged applies to $`X`$.

Consequently the perfect terminal syndrome and four true cut parities
determine the final Pauli modulo stabilizers. A recovery can solve the
linear parity constraints and apply any representative. A union bound
on the four individual mistakes bounds the logical infidelity.

## A strip and its time samples

For a vertical cut use $`w`$ consecutive columns of primal vertices
surrounding it, with $`2\le w\lt d/2`$, periodic in the vertical direction.
Include all edges incident to these vertices. Give each edge leaving
either side its own unconstrained boundary endpoint. The cut stays
strictly between the two sides.

Choose a constant $`p_0>0`$ with $`12\sqrt{p_0}<1`$. Divide the
storage into $`J=O(K)`$ equal intervals short enough that each net
$`Z`$ component flips with probability at most $`p_0`$. Sample the
strip stars at every interior time. Repeat each an odd constant number
of times and use a majority so that its error probability is at most
$`p_0`$. This is possible since the fixed report error is below one half.
Use zero syndrome at time zero and the trusted syndrome at the endpoint.

Within this strip and Pauli type, data flips on distinct edge intervals
and errors of the majority reports are all independent. Simultaneous
measurements are allowed. Reusing the construction on other strips needs
no independence between the resulting estimates.

## Fitting the observed differences

At each observed vertex take the difference of consecutive syndrome
bits. Build a graph with one layer per interval.

- A data flip in an interval is a spatial edge in that layer.
- A wrong intermediate report is a temporal edge joining the two
  consecutive layers in which it enters a difference.
- The incident edge parity equals the observed difference at each
  constrained vertex. Only the two spatial sides have free ends.

Find a set of edges of minimum cardinality satisfying those constraints.
Estimate cut parity by summing the fitted spatial crossings over the
layers. The true crossings summed in this way give the final physical
parity because all time increments add modulo two.

## A wrong estimate requires a crossing

The symmetric difference of the actual and fitted sets decomposes into
cycles and paths with endpoints on the sides. A cut separates these
sides in the strip. A cycle or a path ending on its starting side has
even crossing number. A wrong estimate therefore implies a simple path
between opposite sides, of length $`l\ge w`$.

At least half the edges of that path are actual faults. Otherwise more
than half would be fitted edges, since each is in the symmetric
difference. Toggling the whole path would preserve every constrained
parity and shorten the fit.

The maximum graph degree is six. From $`O(dwJ)`$ possible starting
vertices there are at most $`6^l`$ walks of length $`l`$ per start.
For each simple path, independence bounds the probability of having
at least half actual faults by $`2^l p_0^{l/2}`$. Summing the geometric
tail and then the four strips gives

```math
P_{\rm err}\le CdwK\sum_{l\ge w}(12\sqrt{p_0})^l
\le C' dK e^{-a w}
```

for fixed positive constants, absorbing the factor $`w`$ into the
exponential. Take $`w=\lceil C''\log(dK/\delta)\rceil`$ with the
constant large enough. The [range of the theorem](README.md#optimal-acquisition-cost)
ensures that the strip fits for large $`d`$. Counting each repetition
separately gives a deterministic cost of order at most $`dwK`$.

The [finite checks](../verification/README.md) include a small strip with
two layers and free boundary ends.
