# Toric syndrome sampling

A toric memory stores two logical qubits on a square of side length $`d`$.
How many noisy stabilizer readings are needed to preserve them until a
trusted final readout?

**Four narrow strips suffice.** For storage time proportional to $`K`$
and entanglement infidelity at most $`\delta`$, the optimal expected
number of individual noisy readings has order

```math
dK\log(dK/\delta).
```

The order holds for fixed positive report noise, independent depolarization
and a free perfect terminal syndrome, when the logarithm is at most a
sufficiently small constant times $`d`$. Even adaptive choices of checks
and times obey the lower bound.

| Regime | Readings per unit time |
| --- | --- |
| Polynomial lifetime and fixed small error | Order $`d\log d`$ |
| Exponential lifetime with sufficiently small exponent | Order $`d^2`$ |
| Fixed lifetime and exponentially small error with sufficiently small exponent | Order $`d^2`$ |

The resource is physical acquisition. Repeats count individually. The
memory starts encoded, and the model supplies no intermediate quantum
operations beyond bounded-weight stabilizer measurements and Pauli frame
updates.

## How closely must the last readings be spaced?

With a charged noisy endpoint and standard checks, the largest repeat spacing compatible with 99% encoded fidelity scales as 1/(d² log d).

[Read the argument](science/last-window.md) · [Check the example](verification/check_last_window.py)

Run `python3 verification/check_last_window.py` from the repository root.

## Follow the argument

- [Model and theorem](science/README.md) fix the noise and timing assumptions.
- [Four-strip decoder](science/decoder.md) explains which measurements suffice.
- [Packing logical toggles](science/packing.md) finds many hidden choices in the noise.
- [Adaptive lower bound](science/converse.md) shows why noisy reports must resolve their parity.
- [Learning map](learning/README.md) builds the argument from stabilizer basics.
- [Sources and comparisons](references/README.md) separate acquisition from decoding and communication.

## Reproduction

Run `python3 verification/check.py` from the repository root with the
Python standard library. The [verification guide](verification/README.md)
explains the three finite checks.

## The cost of returning to the code space

At fixed positive duration, replacing the free terminal syndrome by noisy readings and a record-based Pauli correction raises the cost of returning the encoded state to order d² log d at 1% infidelity.

[Proof and scope](science/paid-endpoint.md) · [Reproduce the calculation](verification/README.md#paid-endpoint)

## How fast must the last toric reports arrive?

For fixed duration and noisy ordinary checks, the best encoded fidelity tends to exp(−5c/(4D)) when τd² ln d tends to c, where D is the Bernoulli divergence between opposite signs.

[Derivation](science/terminal-spacing.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_terminal_spacing.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
