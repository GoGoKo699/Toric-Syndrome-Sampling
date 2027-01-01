# Three finite checks

Use Python 3.10 or newer. No external libraries are required. From the
repository root, run with assertions enabled.

```sh
python3 verification/check.py
```

The expected output is

```text
flux 1 feasible masks 126
flux 2 feasible masks 16
shared-report bias 4/5 product of individual biases 0
two-layer syndromes 16 minimum faults for a wrong cut 2
```

## Independent geometric descriptions

The two-by-two torus is a periodic multigraph with eight labelled edges.
For every one of its 256 open masks the program enumerates even subgraphs
in the prescribed class and recursively seeks disjoint packings. It also
solves the dual height difference constraints by relaxing directed edges.
The seam offset encodes the prescribed vertical increment. On this small
graph the two feasibility tests agree for increments one and two.
Only the direction from a feasible height to a packing is needed in
[the proof](../science/packing.md). The test supplies no large-distance
percolation estimate.

## Coupled report

For two independent fair bits a single reported even parity with flip
probability one tenth gives posterior weights proportional to 9, 1, 1, 9.
The program compares the exact rational parity bias with the product
of the two individual biases. Their difference illustrates the role of
the [independent set](../science/converse.md#a-set-of-bits-with-a-product-posterior).

## Boundary decoding

A transverse slice has two constrained columns, two time layers and four
free ends. Every subset of its eight spatial and temporal edges is tested
against a minimum-size parity fit. The program checks the cut ambiguity
and the half-fault count. This slice exercises the
[boundary rule](../science/decoder.md#fitting-the-observed-differences).
It omits the periodic direction and cannot estimate a toric threshold.

## Paid endpoint

[Proof](../science/paid-endpoint.md) · [Script](check_paid_endpoint.py)

Enumerates every stopped leaf at depth six for adaptive noisy parity observations of four hidden bits. This tests the posterior inequality independently of the torus geometry.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_paid_endpoint.py
```

Expected output follows.

```text
Adaptive parity records checked: 64
```

## How fast must the last toric reports arrive?

From the project root run `python3 verification/check_terminal_spacing.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/terminal-spacing.md) explains the finite example and its limits.
