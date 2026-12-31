# The cost of returning to the code space

[Overview](../README.md) · [Starting result](README.md) · [Finite check](../verification/check_paid_endpoint.py)

## Endpoint contract

Keep the independent data noise, weight bound b, and independent readout error q of the [storage model](README.md). Store for fixed time T > 0. Charge every reading, including instantaneous repeats at T. The only final action is a Pauli determined by the classical transcript. Score entanglement fidelity against the original **encoded** state with its untouched reference. A residual syndrome fails even when some further recovery could fix it.

For sufficiently large d and 0 < δ ≤ 0.1 with log(d/δ) ≤ c d for a sufficiently small constant c, the minimum expected count at infidelity at most δ is

```math
\Theta(d^2\log(d/\delta)).
```

Constants can depend on T, b and q. No positive lower bound on the time between measurements is imposed.

## Full readout suffices

Divide T into a constant number of intervals so short that a fixed Pauli component has net error probability p with 6√p < 1. Read all stars and faces by odd majorities at each right endpoint. With O(log(d/δ)) repeats per sign the chance of any report error is at most δ/2 by Hoeffding and a union bound. Difference successive syndromes and choose a minimum-length correction for each component. Compose all corrections in the classical frame.

If correction fails with true syndromes, a cycle in the symmetric difference winds around the torus. Decompose into simple cycles. At least one noncontractible cycle has length l ≥ d, with at least half its edges faulty by minimality on flipping that cycle. Its probability is at most 2ˡ p^(l/2). There are at most 4d² 3^(l−1) candidate walks on each lattice. The sum over lengths, lattices and intervals is at most δ/2 in the stated range, decreasing c if necessary.

## An adaptive reader still has to exclude every neighbor

Choose a matching of Θ(d²) edges with distinct endpoints. Reveal all event times, all other errors and, on each matching edge hit at least once, all marks except the Z bit of its last mark. Condition also on private coins. There are M hidden fair independent bits. With probability tending to one exponentially fast in d², M ≥ c_T d², since each edge is hit with probability 1−exp(−T). Different bit strings have different star syndromes. Thus each successful correction identifies the entire string. Giving the extra information to the decoder cannot lower its best probability.

Fix a complete stopped record of L noisy checks. Adaptivity fixes the same sequence of settings, times and stopping decisions for every candidate explaining this record. A change of bit i can change a true report only after that event and only on a check touching the edge. Let lᵢ count such checks. Their sum is at most bL. Each one-bit neighbor of the most likely string therefore has posterior weight at least exp(−a lᵢ) times its weight, where a = ln((1−q)/q). Independent sign flips ensure all these neighbors have positive likelihood. Consequently the maximum posterior mass is at most

```math
\frac{1}{1+\sum_i e^{-a\ell_i}}\le\frac{1}{1+M e^{-abL/M}}.
```

The bound needs no independence in the posterior. If mean failure is at most δ, the optimal conditional failure is at most 2δ on at least half the records. On their intersection with the typical event for M, a set of probability bounded below, rearrangement forces

```math
L\ge\frac{M}{ab}\ln\frac{M(1-2\delta)}{2\delta}.
```

Taking expectations proves the claim. Weight control, positive readout noise and the encoded endpoint are essential. An unrestricted physical decoder could measure a final syndrome itself, reintroducing the original free resource.
