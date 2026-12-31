# From the toric code to a sampling problem

The educational source is Barbara M. Terhal,
[Quantum Error Correction for Quantum Memories](https://arxiv.org/pdf/1302.3428v7),
arXiv version 7. Start with Sections II.B and II.B.1 on stabilizers and
decoding, then III.A.1 on the homological toric code and III.B on error
correction. Section II.G.3 explains tracking a logical Pauli frame.

## From checks to loops

The torus here has periodic boundaries in both directions. In the chain
notation of Section III.A.1 the physical qubits are on one-dimensional
cells, the edges. The boundary of a $`Z`$ error chain records vertices
where the star sign flips. The faces generate changes of chain that leave
the logical operation unchanged. For $`X`$ errors exchange faces and
vertices by passing to the dual graph.

A single horizontal edge changes two endpoint signs. Extending the chain
by one edge moves an endpoint. Going all the way around the torus closes
the chain, removes both endpoints and leaves a logical change. A vertical
cut sees exactly one crossing of this loop. A face boundary meets the
same cut an even number of times. This distinguishes the two possibilities
that the final syndrome alone might confuse.

## From rounds to readings

A Pauli frame records a correction classically, so the controller can
interpret later signs without applying a corrective gate. In the
[storage model](../science/README.md) data errors continue arriving and
each acquired sign can be corrupted. We count signs individually even
when many are obtained at one time. This differs from counting complete
rounds or the bits that ultimately reach a decoder.

The trusted terminal syndrome is what permits the
[strip calculation](../science/decoder.md). A full syndrome history
would also work but costs more in the polynomial-lifetime regime.
The [height construction](../science/packing.md) and
[conditional likelihood argument](../science/converse.md) supply the
other direction, bounding any causal schedule. The review supplies the
code framework while those arguments establish the acquisition law.

Continue with the [learning map](README.md).
