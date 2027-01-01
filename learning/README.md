# A route through the argument

Twelve milestones connect a single Pauli error to a memory with a
measurement budget. Eighteen more trace the strip decoder and the limit
on any adaptive protocol. The [reading bridge](bridge.md) translates
between code geometry and the cost counted here.

## Background and preliminaries

### M01 · What does a stabilizer reveal?

Interpret a sign as a parity constraint on a subspace.
A check can reveal a disturbance while leaving encoded amplitudes intact.

Prerequisites — None · [From checks to loops](bridge.md#from-checks-to-loops)

### M02 · How do the two Pauli components behave?

Track X and Z components modulo two.
A Y event contributes to both so their histories can be correlated.

Prerequisites — M01 · [From checks to loops](bridge.md#from-checks-to-loops)

### M03 · What does a star detect?

Connect a Z error on an edge to the two incident vertices.
Cancellation at an internal vertex makes endpoints visible.

Prerequisites — M01, M02 · [From checks to loops](bridge.md#from-checks-to-loops)

### M04 · How can two chains give identical signs?

Subtract their chains modulo two and obtain a cycle.
This local ambiguity is the starting point for a logical failure.

Prerequisites — M03 · [Cut parities](../science/decoder.md#what-the-final-decoder-needs)

### M05 · Which loops are harmless?

Explain why face boundaries act as stabilizers.
Compare them with a cycle winding once around the periodic lattice.

Prerequisites — M04 · [From checks to loops](bridge.md#from-checks-to-loops)

### M06 · How many parities settle a closed chain?

Propagate a face bit around both periods.
Two cut tests remove the obstruction to a consistent assignment.

Prerequisites — M04, M05 · [Cut parities](../science/decoder.md#what-the-final-decoder-needs)

### M07 · Why are there four cut bits?

Apply the chain argument both on the primal graph and on its dual.
Account for the complete Pauli frame on two logical qubits.

Prerequisites — M02, M06 · [Cut parities](../science/decoder.md#what-the-final-decoder-needs)

### M08 · What does a ringing clock do?

Condition on whether an interval contains any event.
Uniform Pauli marks give the exact flip probability on an edge.

Prerequisites — M02 · [Noise model](../science/README.md#noise-and-measurements)

### M09 · Why distinguish data and report noise?

A changed Pauli can persist into later samples.
A wrong classical report changes just one recorded sign.

Prerequisites — M01, M08 · [Noise model](../science/README.md#noise-and-measurements)

### M10 · What is supplied at the terminal time?

Recognize that a perfect final syndrome fixes the physical endpoints.
This leaves a smaller historical task for noisy measurements.

Prerequisites — M07, M09 · [From rounds to readings](bridge.md#from-rounds-to-readings)

### M11 · What makes a recovery successful?

Use an untouched reference to test a logical channel on half of a
maximally entangled state. A Pauli ambiguity can destroy this test.

Prerequisites — M01, M10 · [Noise model](../science/README.md#noise-and-measurements)

### M12 · What is the optimization over schedules?

Distinguish arbitrary causal timing, noisy acquisition and terminal recovery.
The cost is the expected number of readings over the whole experiment.

Prerequisites — M08, M09, M10, M11 · [Cost theorem](../science/README.md#optimal-acquisition-cost)

## Narrative and implications

### M13 · Why monitor only a strip?

Put a cut inside measured columns with two unconstrained sides.
Correcting its parity will suffice alongside the terminal syndrome.

Prerequisites — M07, M10 · [Sampling interval](../science/decoder.md#a-strip-and-its-time-samples)

### M14 · Can both local fault rates be made small?

Shorten each time interval and use a fixed odd majority.
Both choices change the constant cost per sampled location.

Prerequisites — M08, M09, M13 · [Sampling interval](../science/decoder.md#a-strip-and-its-time-samples)

### M15 · What do successive differences record?

Place data increments on spatial edges and one bad report on a temporal
edge. Their boundary equals the record of syndrome changes.

Prerequisites — M09, M14 · [Parity fit](../science/decoder.md#fitting-the-observed-differences)

### M16 · What can a minimum-size fit decide?

Recover the total crossing parity from a chain matching all constrained
vertices, leaving the lateral endpoints free.

Prerequisites — M13, M15 · [Parity fit](../science/decoder.md#fitting-the-observed-differences)

### M17 · How can the estimate fail?

Compare the fitted and actual chains. An odd crossing forces a
side-to-side path and excludes a purely local cycle as the cause.

Prerequisites — M16 · [Path bound](../science/decoder.md#a-wrong-estimate-requires-a-crossing)

### M18 · Why does a long crossing require many faults?

Toggle the whole path to test minimality.
More fitted than actual edges on that path would shorten the fit.

Prerequisites — M17 · [Path bound](../science/decoder.md#a-wrong-estimate-requires-a-crossing)

### M19 · How wide should a strip be?

Count paths, pay for faults, and sum over time and four strips.
The logarithmic width offsets the number of possible starting locations.

Prerequisites — M14, M18 · [Path bound](../science/decoder.md#a-wrong-estimate-requires-a-crossing)

### M20 · Where can the noise hide a change?

Mark edges with at least one event in a long window.
Their final marks can be changed without changing their prior weight.

Prerequisites — M08, M12 · [Open edges](../science/packing.md#open-edges)

### M21 · Why price dual walks?

Bound rare low-cost cycles by counting possible simple paths.
Winding then forces cost even for a walk that repeats vertices.

Prerequisites — M05, M20 · [Open edges](../science/packing.md#open-edges)

### M22 · Can a periodic grid sustain a height increase?

Lift the dual lattice to a grid without identified sides.
Use the walk cost to extend integer heights with fixed increments.

Prerequisites — M21 · [Height extension](../science/packing.md#an-integer-height-on-the-cover)

### M23 · How can the flow split without sharing edges?

Separate unit height jumps by their residue and rotate differences to
primal edges. Every resulting flow has the same winding parity.

Prerequisites — M06, M22 · [Disjoint flows](../science/packing.md#splitting-a-flux-into-individual-cycles)

### M24 · What changes if the last event is toggled?

A completed toggle alters a logical sign and preserves all future
stabilizer answers. Its effect on reports is confined to one window.

Prerequisites — M20, M23 · [Toggles](../science/converse.md#equal-prior-toggles)

### M25 · What does an adaptive schedule reveal?

Condition on the record and the controller coins.
The prescribed queries are now fixed and each touches few directions.

Prerequisites — M12, M24 · [Toggles](../science/converse.md#equal-prior-toggles)

### M26 · Why discard some hidden bits?

One parity report can correlate bits on disjoint supports.
Exclude shared reports by a greedy independent set after limiting incidence.

Prerequisites — M25 · [Posterior](../science/converse.md#a-set-of-bits-with-a-product-posterior)

### M27 · What does an informed decoder still lack?

Reveal the noise modulo the chosen toggles.
Posterior odds are bounded per bit and the remaining parity bias multiplies.

Prerequisites — M24, M26 · [Posterior](../science/converse.md#a-set-of-bits-with-a-product-posterior)

### M28 · Can quantum recovery bypass an unknown sign?

Compare the two conditional entanglement fidelities on orthogonal
Bell states. Their sum bound forces an error at least the smaller weight.

Prerequisites — M11, M27 · [Logical infidelity](../science/converse.md#from-parity-to-entanglement-infidelity)

### M29 · How does a random count become a cost bound?

Use a typical fraction of good windows and a moderate query count.
Invert the parity error bound to recover the logarithm.

Prerequisites — M21, M28 · [Random cost](../science/converse.md#random-query-counts)

### M30 · Where do sparse measurements save resources?

Reconcile the two bounds for polynomial and exponential lifetimes.
Explain why perfect reports or a noisy final syndrome change the question.

Prerequisites — M19, M29 · [Scope](../science/README.md#interpreting-the-cost)

## The cost of returning to the code space

How can a single edge flip invalidate a recovery even when it leaves both winding numbers unchanged?

[Starting result](../science/README.md) · [Solution](../science/paid-endpoint.md) · [Finite example](../verification/check_paid_endpoint.py)

## How fast must the last toric reports arrive?

Draw one edge and mark its neighboring stars and faces. An X error changes one pair, a Z error changes the other, and a Y error changes both. For the same amount of evidence a Y error needs only half the observation time. Average the three deadlines before taking the probability of no late marks.

[Follow the argument](../science/terminal-spacing.md) · [Check the example](../verification/check_terminal_spacing.py)
