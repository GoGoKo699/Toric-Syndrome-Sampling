# How fast must the last toric reports arrive?

**For fixed duration and noisy ordinary checks, the best encoded fidelity tends to exp(−5c/(4D)) when τd² ln d tends to c, where D is the Bernoulli divergence between opposite signs.**

Use the [paid encoded endpoint](paid-endpoint.md) and the [spacing constraint](last-window.md). The square torus has 2d² edges. Each receives an independent rate-one Poisson process of uniform marks I, X, Y, Z. Read ordinary stars and faces with independent error q in (0,1/2), repeating any one check no faster than every τ units of time. Different checks may be simultaneous. Storage lasts fixed T > 0. Count fidelity with the original encoded state and its reference after a single final Pauli based on the transcript. Fix 0 < c < ∞ and use natural logarithms.

Write D = (1−2q) ln((1−q)/q). At q = 0.1 the largest spacing attaining at least 99% fidelity, multiplied by d² ln d, tends to

> (4D/5) ln(100/99) ≈ 0.01413.

This follows by monotonicity, sandwiching the optimum between any two fixed scaled spacings on opposite sides. At zero scaled spacing the limiting fidelity is one by the same argument. At infinity it is zero. There is no claim about the sign of the finite-size correction at equality.

## A deadline for each kind of fault

Changing an individual mark toggles a signature of k checks, where k is two for X and Z and four for Y. Different nonidentity single marks on the torus have distinct, nonempty signatures for d ≥ 3. A reading of a changed sign has mean log likelihood ratio D against the unchanged sign. One unknown event competes with order d² locations. Define

> hₖ = 2τ ln d / (kD).

The count of nonidentity marks within their respective final intervals of length hₖ is Poisson of mean

> (2d²/4)(2h₂ + h₄) → 5c/(4D).

We show that shrinking these windows slightly bounds performance above by their void probability, and enlarging them slightly gives an attainable lower bound.

## Converse with adaptive reading times

Fix 0 < ε < 1. Keep hidden only the marks in the last (1−ε)hₖ of their respective types. Partition edges by the location of their starting vertex into boxes of side about ln d, deleting a constant-width boundary strip so signatures from different boxes are disjoint. Reveal all removed marks and all other noise except the report flips. Reveal also which boxes had more than one hidden mark, with their full contents. The deleted fraction is o(1) and the expected number of colliding pairs in boxes is O((ln d)²/d²). With probability tending to one no relevant mark was removed or collided.

Conditional on this extra information and private coins, the remaining boxes have independent priors restricted to zero or one mark. Each possible nonempty final signature in a box identifies its mark type and edge. A successful Pauli must remove that final syndrome. For a stopped transcript the posterior factors across boxes. Settings are determined from the earlier record, and each report depends on at most one box after subtracting known changes. For any given mark its prior odds against an empty box are (1−ε)hₖ/4, of order d⁻². The conditional time of this mark is uniform.

Suppose the mark actually occurred. For any proposed time in its allowed interval the log likelihood ratio against absence sums at most k(1+(1−ε)hₖ/τ) bounded increments. Their means under the actual history are D or −D. More explicitly, preassign each affected generator a stream of independent flips beginning at the left endpoint of the window. The changed observations form suffixes of the sampled streams. For each generator the nominal log ratios are independent ±ln((1−q)/q) variables of mean D under a changed sign. Before the actual event the signs of those variables are reversed. With probability 1−o(1), every partial sum of each centered stream through O(ln d) readings is o(ln d), for instance at most (ln d)^(2/3) by Hoeffding and a union bound. Splitting at the actual event gives this control for every possible suffix even under adaptive scheduling.

Thus the integrated likelihood ratio has logarithm at most 2(1−ε) ln d + o(ln d). Multiplying by the prior odds leaves the true nonempty alternative less likely than empty. The expected number of hidden events stays bounded, so with probability 1−o(1) every actual hidden mark loses this comparison. Optimal syndrome guessing, even with the extra information, succeeds at most on the event of no hidden marks plus o(1).

## Find reliable earlier syndromes

Here is a nonadaptive schedule with offline decoding. Sample all checks on a regular grid ending at T with step τ. Partition the storage time by finitely many fixed internal landmarks and the endpoint T. Make all nominal intervals short enough that the probability p of at least one physical hit per edge over twice the largest interval satisfies 6√p < 1.

Just before each landmark, including T, use ⌈ln d⌉ disjoint triples of consecutive windows of B readings each, where B is an odd integer just above C ln d. Leave the last such triple before T at least (1+ε)h₂ away from T. These neighborhoods each last O(ln d/d²). For large fixed C the following facts hold jointly with probability 1−o(1).

1. All window majorities for generators unchanged in their window are correct by a union bound over O(d² (ln d)²) votes.
2. In each neighborhood, extended to its landmark, no two marks occur within a fixed lattice distance of each other. The expected number of such pairs is O((ln d)²/d²) for any fixed distance.
3. Some triple in each neighborhood has no faults. Its probability of being clean stays bounded below by a positive constant because d²Bτ is bounded, and disjoint trials are independent.

Pick a triple with the same majority vector in all three windows. Its middle syndrome is exact at the midpoint. Any nontrivial change in the middle window would cause a disagreement between the first and third windows on its touched generators by isolation. Endpoint time coincidences have probability zero.

Difference successive recovered midpoints from time zero and use the [minimum-chain argument](paid-endpoint.md) for both components. The selected times can depend on noise. Cover each possible interval by one deterministic interval of at most twice the nominal maximum duration. A winding failure still requires hits on at least half of some noncontractible cycle in the cover. Summing 4d² times 3 to the power ℓ−1 times 2^ℓ p^(ℓ/2) over ℓ ≥ d gives o(1). This avoids assuming independence conditional on the chosen endpoints.

## Scan backwards from the terminal reading

Start from the exact last midpoint syndrome. There are at most O((ln d)²) remaining grid times. For every nonidentity single mark, maximize its log likelihood ratio against no change over all possible suffixes of this tail, using just its signature. Keep scores above 2 ln d + 6 ln ln d. Form clusters by intersecting signatures of retained candidates, including transitive intersections. In each cluster apply only the largest-scoring candidate.

For signatures disjoint from every actual tail event the probability of any false score crossing is o(1). For each fixed suffix the likelihood ratio has expectation one under no change. Union bound over O(d² (ln d)²) candidates and suffixes. This argument can use the true sign at each possible midpoint for each fixed physical trajectory and bound all possible choices at once, with no conditioning on the selected reports.

With high probability there are at most (ln d)² actual tail events and they are separated, say by more than 20 lattice steps. A candidate touching a true signature can then touch only one. If the true signature has k checks, the candidate k′ and the intersection j, its expected score at a suffix of l readings, for an actual event with m readings left, is

> D [2j min(l,m) − k′l].

The true optimum is kDm. Every other candidate has expected maximum at most Dm max(0,2j−k′), strictly smaller by at least Dm because the signatures are distinct. Suppose no mark lies in its last (1+ε)hₖ. Then m ≥ (1+ε)2 ln d/(kD) up to rounding. For l ≤ 3m the fluctuations are o(m) uniformly by bounded independent flips and Hoeffding, taking for example a deviation of m^(2/3). For l > 3m the mean is at most −k′Dl/3, so a positive score has exponentially small probability in l. There are only polynomially many in ln d local comparisons, including all candidate midpoints. These estimates hold simultaneously with probability 1−o(1). Each true mark wins its cluster above threshold. All remaining corrections can be composed in a Pauli frame.

The lower and upper void probabilities have exponents differing by factors 1±ε. Sending ε to zero proves the limit. The schedule spends many more total reports than a protocol optimized only for the number of readings. The conclusion concerns the repeat spacing and uses no free terminal syndrome.

## A reproducible check

Enumerate all 294 single marks on a side-seven torus, compare every intersecting alternative and recover the spacing from the three signature sizes. Run `python3 verification/check_terminal_spacing.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_terminal_spacing.py)
