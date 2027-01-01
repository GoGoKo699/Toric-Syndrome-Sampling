# How closely must the last readings be spaced?

Use the [paid endpoint](paid-endpoint.md), fixed storage time T > 0, rate-one uniform Pauli events per edge and fixed independent report error 0 < q < 1/2. The decoder sees the noisy reports only. The error flags stay hidden. Restrict to ordinary stars and faces. Distinct generators can be read simultaneously. Consecutive readings of the same generator must be at least τ apart. With unrestricted classical control and only a final transcript-based Pauli, the supremum feasible spacing for 1% encoded infidelity has order 1/(d² log d). If τ d² log d diverges, optimal fidelity tends to zero.

## Construct a schedule

Use the constant number of interval endpoints in the [full readout proof](paid-endpoint.md). At each take an odd number B of readings of each generator, ending exactly at the endpoint and spaced by τ. Take B proportional to log d with a large enough coefficient. For τ ≤ c/(d² log d), bursts fit disjointly for large d. The probability of even one physical event in all bursts is at most twice d² times their total duration, below 0.003 by taking c small. Otherwise every burst samples its terminal sign. All majority mistakes together cost below 0.003 by the binomial tail bound. The original winding bound applies unconditionally to actual endpoint errors and is eventually below 0.003. No independence of these failures is needed.

## Ambiguity in the final interval

Take a matching of M ≥ c₀d² edges with distinct star endpoints. Thin each marked process into independent X-only, Y-only, Z-only and identity processes. Keep all independent report flips hidden, including from the stronger decoder. Reveal all physical Pauli events except the Z-only events on matching edges during the last

    h = min(T, 1/d, c τ log d)

units of time. A stronger decoder can subtract every other sign contribution. The unknown processes have rate 1/4. Their final parities must all be inferred correctly since distinct vectors change distinct star syndromes.

Condition on revealed data and controller coins. A stopped transcript fixes all settings and timing choices. Its likelihood factors over hidden trajectories since each star touches at most one matching edge and plaquettes reveal no Z error. Thus the posterior factors. At most 2(1+h/τ) signs involve one edge. Any two trajectories have likelihood ratio at most exp(A), where A=2(1+h/τ) log((1−q)/q). The bound survives averaging paths conditional on either parity.

Choose c small so exp(A) ≤ C√d. Prior odds for odd versus even are tanh(h/4), below exp(−A) for large d. On **every** transcript the optimal vector guess is therefore all even. Its unconditional success is

    [(1 + exp(−h/2))/2]^M ≤ exp(−c₁ d² h).

This proves the vanishing claim and excludes 99% fidelity for a sufficiently large constant multiple of the threshold. Arbitrary products of generators under separate clocks would require a new incidence bound.

[Run the finite check](../verification/check_last_window.py) · [Project home](../README.md)
