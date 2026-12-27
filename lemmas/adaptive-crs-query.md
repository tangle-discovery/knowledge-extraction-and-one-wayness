---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2026/682.pdf","page":15,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"},{"url":"https://opencryptology.org/2026/682.pdf","page":18,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# An adaptive setup-query limitation for unambiguous proofs

This is a limitation on instantiating the direct unique/unambiguous SNARG partial. It neither supplies a generic weakly non-adaptive extractor nor settles S1. It strengthens the earlier honest-CRS domination observation: computationally indistinguishable query marginals also suffice for a contradiction, even for an adaptive extractor, by a different proof.

Let S=R∨R. Consider the one-pair CRS/proof protocol from [the unambiguity lemma](unambiguous-snarg.md), with honest setup G, deterministic public verification, completeness error α, and strict-time black-box knowledge extractor E using at most q≥1 queries. Its knowledge threshold is η<1−α and its failure is μ. Here q and all probabilities are evaluated at the encoded S-input length. The honest prover may first be normalized to return a fixed abort symbol on malformed CRS lengths; honest completeness is unchanged.

For each valid x,w₀,w₁, let

`r(n)=2α(n)+χ(n)`,

where χ upper-bounds the maximum honest probability of two different accepting proofs. Statistical uniqueness gives χ=0; computational unambiguity against non-uniform PPT gives negligible χ by the previously proved maximizing-adversary argument.

Define an efficient, randomized test, with x,w₀,w₁ as non-uniform advice:

`T(c)=[P(c,x,w₀)≠P(c,x,w₁)]`,

using independent fresh honest-prover coins in the two evaluations. Then

`Pr_{c←G}[T(c)=1]≤r(n)`.                   (1)

Every disagreement either has a rejecting proof or consists of two different accepting proofs. This proves (1), including possible abort outputs.

## Adaptive marginal bound

Run E against the normalized honest prover P₀=P(x,w₀). Let Qᵢ be the marginal distribution of its i-th well-formed root CRS query. A one-pair protocol has no nonterminal prover prefixes, so all other queries can be answered locally by their fixed abort response. Pad a halted extraction run with fresh honest CRS queries, whose answers are ignored, to define exactly q marginals. This padding is for the analysis; it does not alter the extractor's output.

Put

`νᵢ=max(0,Pr_{Qᵢ}[T=1]−Pr_G[T=1])`.

Then, without any restriction on the adaptivity of the CRS choices,

`SD(E^{P(x,w₀)}(x),E^{P(x,w₁)}(x))`

`≤sum_{i=1}^q Pr_{Qᵢ}[T=1]≤q r(n)+sum_{i=1}^q νᵢ`.     (2)

Crucially Qᵢ is the marginal in the all-P₀ run, rather than a conditional distribution given a shared coupled history. No pointwise density domination and no joint indistinguishability of extractor coins or trapdoors is assumed.

To prove (2), couple the extractor's random tape in its two executions. Until a first disagreement, their histories and next queries coincide. At such a query c, independently sample the two fresh root replies. The chance of a disagreement is exactly Pr[T(c)=1]. The event that the first disagreement occurs at step i is bounded by the same disagreement event in the full P₀ run with an independent shadow P₁ reply at that step. Its probability is Pr_{Qᵢ}[T=1]. Union bound and post-processing give (2). After a disagreement, finish both experiments with their correct marginal laws. This uses the fresh root transition randomness in [AMPS Definition 2.7, PDF p.15](https://opencryptology.org/2026/682.pdf#page=15).

There is a separate hybrid verification. Let Hᵢ use P₀ for its first i root replies and P₁ thereafter. H_q is the first execution and H₀ the second. In Hᵢ versus Hᵢ₋₁, the first i−1 replies are all from P₀, so the i-th query has precisely Qᵢ, also when correlated with the extractor's private tape. Condition on that tape and prefix. The two possible next replies have statistical distance at most their independent disagreement probability Pr[T(c)=1], and both suffixes use the same P₁ transition algorithm. Averaging, post-processing, and the triangle inequality give exactly (2) for every q.

## Consequences for hard NP relations

If uniformly over valid x,w₀,w₁ and indices i the query marginals Qᵢ are computationally indistinguishable from G, then each νᵢ is negligible: T is an efficient non-uniform test. A non-uniform adversary may hardcode maximizing x,w₀,w₁,i at each length; finding those values is unnecessary. Thus the maximum νᵢ is negligible, so polynomial q and negligible α,χ,μ make the right side of (2) negligible.

Knowledge soundness applies to each normalized honest prover since its acceptance is at least 1−α>η. [AMPS Lemma 3.1, PDF p.18](https://opencryptology.org/2026/682.pdf#page=18), applied to (2), now gives L(R)∈P/poly. Accordingly no such extractor with all of these hidden CRS marginals can instantiate this unambiguous-proof class under L(R)∉P/poly. This statement concerns the direct one-pair protocol; it does not assert a general BARG impossibility.

There is a quantitative pointwise version. At balanced encoded lengths, define

`ν_max=max_{x,w₀,w₁,i} νᵢ`.

The pointwise circuit proof of the same source lemma shows that every length satisfying

`2μ+q r+q ν_max≤1/2`                         (3)

has polynomial-size deciding circuits for the original R-length, with one fixed polynomial size bound. Consequently, if L(R)∉ioP/poly, (3) can hold at only finitely many balanced original lengths. Once 2μ≤1/8 and qr≤1/8, it follows eventually that

`ν_max>1/(4q)`.                              (4)

Thus some adaptive query marginal must be noticeably distinguishable from honest setup by the particular efficient two-prover disagreement test. This is an existence statement about a valid pair and an index, not a procedure for finding that pair without witnesses. Under only L(R)∉P/poly it yields infinitely many such lengths, rather than an eventual conclusion.

The hypothesis about computational query marginals is genuinely additional. An extractor can choose conspicuously non-honest CRSs. The argument neither bounds those queries nor converts their use to an OWF. General BARG proofs need not be unambiguous, so (1) need not be small for them.

## Verification and scope

The [program](../artifacts/check.py), [input](../artifacts/constants.json), and [stdout](../artifacts/check-output.txt) include an exact finite audit of (2): two keys, two adaptive queries, Bernoulli proof-reply probabilities in {0,1/2,1}, both first keys, and every map from the first reply to the next key. All648 cases pass. The program also checks the exact 1/2,1/8,1/4 margins in (3)–(4). These finite checks cover only that toy family, and do not establish the universal security statement. The two general proofs above, by first disagreement and by hybrids, independently establish the bound for arbitrary polynomial q.

This is an elementary consequence of the stated uniqueness coupling and the cited AMPS circuit lemma. It is not claimed as a first-priority result or an unrestricted S1a proof.
