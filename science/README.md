# Sampling a toric memory during storage

A trusted final syndrome identifies the endpoints of the two types of
Pauli error chain. What remains ambiguous is how often those chains wind
around the torus. A sparse schedule can focus on this ambiguity.
Conversely, every long enough time window can hide many independent ways
to change one logical parity.

## How closely must the last readings be spaced?

With a charged noisy endpoint and standard checks, the largest repeat spacing compatible with 99% encoded fidelity scales as 1/(d² log d).

[Read the argument](last-window.md) · [Check the example](../verification/check_last_window.py)

## Noise and measurements

Put one qubit on every edge of a periodic square lattice of side $`d`$.
Star generators are products of $`X`$ on incident edges, and plaquette
generators are products of $`Z`$ around faces. Start with the two logical
qubits already encoded in the common positive eigenspace.

Each edge has its own independent rate-one Poisson process. At every event
multiply the edge Pauli by an independent uniform element of
$`\{I,X,Y,Z\}`$. Event times and marks are hidden. Overall Pauli phases
are irrelevant. After an interval of duration $`u`$ each component has
probability $`(1-e^{-u})/2`$ of a net flip. Conditional on at least one
event the net Pauli is uniform.

One reading measures any Pauli stabilizer of weight at most a fixed integer
$`b\ge 4`$ instantaneously. Its reported sign is independently reversed
with fixed probability $`0\lt q\lt 1/2`$. A Pauli error on an encoded state
leaves it a stabilizer eigenstate, so this measurement does not disturb the
logical input. The controller may adapt times and stabilizers to the past
record, randomize, repeat checks immediately and use unrestricted classical
processing. Pauli corrections may be tracked in a frame. No other quantum
operations occur during storage.

The terminal syndrome is perfect and free, followed by unrestricted
recovery. Charge the expected count of individual **noisy binary readings**
before that terminal measurement. The controller knows the storage
duration. Error is one minus entanglement fidelity for a maximally mixed
logical input, equivalently infidelity of a maximally entangled logical
state with an untouched reference after recovery.

## Optimal acquisition cost

Fix $`B\ge 8`$ and store for time $`BK`$, where $`K\ge1`$ is an integer.
For all sufficiently large $`d`$, $`0\lt \delta\le1/10`$ and
$`\log(dK/\delta)\le c d`$ with sufficiently small fixed $`c>0`$,
the minimum expected cost to achieve error at most $`\delta`$ satisfies

```math
M^*(d,K,\delta)=\Theta\!\left(dK\log(dK/\delta)\right).
```

Logs are natural. The constants may depend on $`B,b,q`$. The lower
bound continues to hold without the logarithm restriction.

The [upper bound](decoder.md) measures ordinary weight-four generators
on four strips. The [geometric argument](packing.md) and
[statistical converse](converse.md) apply to arbitrary stabilizers of
the allowed weight, including disconnected supports. The noise in a
single report remains positive throughout the converse.

## Interpreting the cost

For a fixed small target error and a polynomial number of windows, the
schedule uses order $`d\log d`$ readings per unit time. An entire
syndrome round already costs order $`d^2`$ readings. With a sufficiently
small exponential target error or a sufficiently small exponential
lifetime exponent the logarithm itself becomes proportional to $`d`$.

This count excludes computation time and terminal syndrome extraction.
The proof needs independent report flips, instantaneous measurements and
an initially encoded memory. It provides no gate-noise threshold or
guarantee about the quality of a physical residual before the terminal
syndrome. See [related work](../references/README.md) for different
choices of resource and endpoint.

## The cost of returning to the code space

At fixed positive duration, replacing the free terminal syndrome by noisy readings and a record-based Pauli correction raises the cost of returning the encoded state to order d² log d at 1% infidelity. See the [derivation and assumptions](paid-endpoint.md).

## [How fast must the last toric reports arrive?](terminal-spacing.md)

For fixed duration and noisy ordinary checks, the best encoded fidelity tends to exp(−5c/(4D)) when τd² ln d tends to c, where D is the Bernoulli divergence between opposite signs.
