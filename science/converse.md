# Why adaptive timing cannot remove the logarithm

Take a protocol of finite expected cost $`M`$ in the
[storage model](README.md#noise-and-measurements). We give the recovery
additional information to isolate a residual ambiguity in one logical
sign. Extra information can only help recovery.

## Equal-prior toggles

Partition the storage into $`K`$ successive length-$`B`$ windows.
Call a window good if the [packing construction](packing.md) succeeds.
Choose its subgraphs deterministically from the event times, resolving
any choices by a fixed ordering.

For each subgraph toggle the $`Z`$ component of the **last event** on
each of its edges in this window. This is a prior-preserving involution
of the uniform Pauli marks. Disjoint supports give independent binary
directions before conditioning on observations. At the end of the window
each toggle adds that same logical $`Z`$ class. It preserves every
stabilizer value from then on, even in the presence of later Pauli errors.

Condition on event times, independent controller coins and a complete
record of noisy reports. The schedule, including any stopping rule, is now
fixed. Tracked corrections are also fixed. Along this record each report
likelihood depends on at most $`b`$ directions. Earlier windows contribute
only complete logical changes and later windows have not begun. Inside
the current window each physical edge of the check can belong to at most
one of its disjoint supports.

## A set of bits with a product posterior

Write $`L`$ for the total number of directions and $`N`$ for the actual
number of queries. Suppose $`L>0`$. At least half the directions touch
at most $`2bN/L`$ reports because the sum of all incidences is at most
$`bN`$. Retain those directions. Join two retained directions when some
report touches both. The maximum degree is at most $`2b(b-1)N/L`$.
Greedily picking a vertex and removing it and its neighbors gives an
independent set of size at least

```math
s\ge \frac{L}{2(1+2b(b-1)N/L)} .
```

The independent set is essential. A noisy observation of the parity of
two fair bits leaves each fair while revealing information about their
product sign.

A genie now supplies all Pauli marks modulo the selected toggles, meaning
the orbit of the realized marks under those toggles. For the record
already fixed, selection depends only on the known event times, coins
and report sequence. Every point of that orbit has the same prior weight
and would induce the same selection if the same sequence were reported.
Thus the posterior on this orbit is proportional to the product of the
individual report likelihoods. No extra schedule probability is incurred.
The terminal syndrome is identical throughout the orbit.

Every likelihood factor involves at most one selected bit. Their posterior
therefore factorizes. With $`R=(1-q)/q`$ each bit has posterior odds in
$`[R^{-2bN/L},R^{2bN/L}]`$. Its absolute bias is at most

```math
1-\frac{2}{1+R^{2bN/L}}
\le 1-e^{-C N/L},\qquad C=2b\log R .
```

The parity bias is the product of those biases. It is at most
$`\exp[-s e^{-C N/L}]`$. The elementary inequality $`1+x\le e^x`$
absorbs the independent-set denominator, giving the upper bound

```math
\exp\left[-\frac L2 e^{-C' N/L}\right],
\qquad C'=C+2b(b-1).
```

## From parity to entanglement infidelity

Undo the known frame given by an orbit representative. The remaining
channels on the code are identity and a fixed nontrivial logical Pauli,
selected by the unknown parity. A common recovery has entanglement
fidelities against these two alternatives summing to at most one.
Indeed, take its normalized Choi state on the logical space. Composing
with the two possible input unitaries makes the two fidelities its
expectations on orthogonal maximally entangled vectors, since the Pauli
has zero trace.

The conditional failure probability in entanglement fidelity is therefore
at least the smaller posterior parity weight, which equals half of one
minus the absolute parity bias. This argument permits arbitrary final
quantum recovery.

## Random query counts

The expected fraction of bad windows is exponentially small in $`d`$.
By Markov's inequality at least half of the windows are good except with
exponentially small probability, independently of the number of windows.
Also $`N\le4M`$ with probability at least three quarters, including the
case $`M=0`$. For large enough $`d`$ both events hold with probability
at least two thirds. On this event $`L\ge dK/8`$. Averaging yields

```math
P_{\rm err}\ge \frac13
\left[1-\exp\left(-\frac{dK}{16}e^{-32C'M/(dK)}\right)\right].
```

For error at most $`\delta\le1/10`$ the inner exponent magnitude is at
most $`-\log(1-3\delta)\le5\delta`$. Rearranging gives

```math
M\ge\frac{dK}{32 C'}\log\frac{dK}{80\delta}.
```

This has the [claimed order](README.md#optimal-acquisition-cost)
uniformly for large $`d`$. The bound uses positive report noise. With
perfect reports a single read could have infinite likelihood ratio and
the odds argument would no longer apply.
