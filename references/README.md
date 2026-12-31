# Origins of the decoder and scope of the lower bound

The [bibliography](bibliography.bib) gives identifiers and author lists.

## Code geometry and noisy readout

[Terhal's review](https://arxiv.org/pdf/1302.3428v7) is the educational
source. The [bridge](../learning/bridge.md) points to the stabilizer,
homology and Pauli-frame sections.
[Dennis, Kitaev, Landahl and Preskill](https://arxiv.org/abs/quant-ph/0110143)
develop a spacetime description of data and measurement faults and
bounds based on minimum-weight chains. The [strip decoder](../science/decoder.md)
uses that method with two unconstrained spatial sides and perfect
syndrome information at the endpoints in time. Its output is one
historical cut parity per strip.

## Which resource is scarce?

| Work | Quantity studied | Boundary relevant here |
| --- | --- | --- |
| [My et al.](https://arxiv.org/html/2512.14255v2) | Syndrome information reaching a decoder | An acquired check is charged here even if compressed away. |
| [Nie et al.](https://arxiv.org/html/2612.30517v1) | Adaptive check selection in rotated-code simulations | Our lower bound ranges over causal schedules in the stated idealized noise model. |
| [Zhang and Liu](https://arxiv.org/abs/2612.31101) | Rounds needed for an encoded block before reuse | Our endpoint permits a free perfect terminal syndrome. |
| [Scavino Alfaro](https://arxiv.org/abs/2612.08578) | Classical communication across a modular boundary | Our controller has unlimited classical processing and communication. |

The last two comparisons use the authors' abstract-level task descriptions.
Changing any of these accounting rules can change the attainable cost.
The [packing construction](../science/packing.md) uses the specific
uniform marks of depolarization. The [posterior argument](../science/converse.md)
also depends on genuine report noise and bounded check weight.
