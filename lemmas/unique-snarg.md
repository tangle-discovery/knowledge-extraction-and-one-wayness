---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2026/682.pdf","sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b","page":35},{"url":"https://opencryptology.org/2026/682.pdf","sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b","page":23},{"url":"https://opencryptology.org/2026/682.pdf","sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b","page":18}]
---

# Unique accepting proofs suffice for the restricted SNARG case

This proves S1a for the following restricted class, and consequently S1 for that class. It does not prove S1 for arbitrary SNARGs or BARGs.

Fix `S=R∨R`. Suppose a CRS-based SNARG for `S` has a uniform polynomial-time honest prover, deterministic verifier, negligible completeness error `α_B`, and at most one accepting proof for each `(crs,x)`. View it as a one-round interactive protocol: the verifier samples the CRS by the prescribed setup algorithm and sends it; the prover sends the SNARG proof. Assume this interactive protocol has the black-box strict-time `(η_B,μ_B)` extractor of AMPS Definition 2.8, with polynomial query bound `q_B≥1` (pad the bound if necessary), negligible `μ_B`, a noticeable gap `1−α_B−η_B`, and a fully non-adaptive sequence of CRS queries fixed from `x` and the extractor's coins before any prover response. This last assumption concerns the entire CRS interaction; a trapdoor-only or non-black-box extraction definition is not substituted for it.

Then the same protocol has

`(k,α,η,μ,q,δ) = (1, α_B, η_B, μ_B, q_B, 2α_B+2^{−n})`,

where privacy is honest-verifier CWI and the extractor is weakly non-adaptive because its CRS queries are fully non-adaptive. These parameters meet Theorem 7.2. No compression rate is needed for this restricted implication. In particular, it applies to any sufficiently compressing unique SNARG satisfying these assumptions.

## 1. Uniqueness gives honest-verifier WI (known observation)

The same uniqueness argument already appears, in the stronger form of inefficient transcript simulation, in AMPS ePrint 2026/2956, Appendix A, Lemma A.3, PDF p. 25. We credit that observation and spell out its direct distance bound here.

Fix an instance `x` of length `n`, and two valid witnesses `w₀,w₁` for `S`. Write `c` for the CRS. Let `a_b(c)` be the rejection probability of the honest prover using `w_b`, conditional on `c`. Whenever an accepting proof exists, call its unique value `π*(c,x)`. On successful generation both witness choices therefore produce that same value.

For fixed `c`, couple the two proof distributions by matching their probability mass on `π*(c,x)`. The unmatched mass is at most `a₀(c)+a₁(c)`. If no accepting proof exists, both conditional rejection probabilities are 1 and the same inequality is trivial. Thus

`SD(Π₀ | c, Π₁ | c) ≤ a₀(c)+a₁(c)`.

The CRS has the same distribution in both experiments. Averaging conditional distances gives

`SD((C,Π₀),(C,Π₁)) ≤ E_C[a₀(C)+a₁(C)] ≤ 2α_B(n)`.

The transcript is precisely `(C,Π_b)`. Statistical distance bounds every computational distinguisher's advantage. Taking the strictly larger `δ(n)=2α_B(n)+2^{−n}` meets the strict inequality in Definition 2.13. This proof only uses completeness for honestly sampled CRSs. It does not assume completeness or privacy for maliciously selected CRSs.

## 2. Extractor shape, and the restriction that is necessary here

Every live query in a one-round protocol starts from the empty transcript. For the restricted extractor assumed here, its complete sequence of CRS messages is sampled from `x` and its random coins before any prover response. Set every rewind index to `l_j=0`, and take `V^(j)` to be the constant circuit outputting the j-th CRS query. Padding to the polynomial bound uses fixed dummy queries whose replies are ignored. This is a fully non-adaptive extractor and hence a special case of Definition 2.11. Its query count and output distribution are unchanged.

This argument does **not** convert an arbitrary one-round adaptive extractor. The selected-prefix input in the proof of AMPS Lemma 4.5, PDF p. 23, Step 4, is `V^(j_i)(tr_<i)`. In particular, a root-query circuit cannot inspect replies from other root branches. Replaying an arbitrary extractor using the entire oracle-answer history inside each response circuit would violate that branch-local use of the definition. The fixed-query restriction is therefore part of the theorem proved on this page, not an inferred property of all SNARG extractors.

## 3. Substitution into Theorem 7.2

By the noticeable-gap hypothesis choose a fixed polynomial `p≥4` such that

`g(n)=1/p(n) ≤ 1−α_B(n)−η_B(n)`

for all sufficiently large `n`. Set

`ε(n)=g(n)/4`, `Q(n)=⌈48/g(n)⌉`.

These have the required inverse-polynomial and polynomial bounds, respectively. The first inequality follows term by term:

`α+η+12k/Q = α_B+η_B+12/Q`

`≤ 1−g+g/4 = 1−3g/4 < 1−g/4 = 1−ε`.

For the second inequality, `δ=2α_B+2^{−n}` is negligible. Its square root is negligible as well: for any polynomial `h`, eventually `δ≤1/h²` and hence `√δ≤1/h`. Since `q_B` and `Q` are polynomial, eventually

`μ_B≤1/32` and `δ≤1/(160q_BQ²)²`.

Therefore

`2μ+80qkQ²√δ = 2μ_B+80q_BQ²√δ`

`≤ 1/16 + 80q_BQ²/(160q_BQ²)`

`= 9/16 < 15/16 ≤ 1−ε`.

The last inequality uses `g≤1/4`, so `ε≤1/16`. All inequalities hold at every sufficiently large input length, as required for the asymptotic security statement. Finite exceptional lengths can be handled by fixed finite tables without changing polynomial time.

If `L(R)∉ioP/poly`, Theorem 7.2 now gives auxiliary-input one-way functions. The original source is [AMPS, Theorem 7.2, printed p. 33](https://opencryptology.org/2026/682.pdf#page=35); its extractor definition appears on PDF p. 15, and its branch-local use appears in [Lemma 4.5, PDF p. 23](https://opencryptology.org/2026/682.pdf#page=23). All its protocol hypotheses here concern the direct uniform-prover one-round protocol, so BKPRV24's non-uniform minimax prover is not used.

## A limitation on instantiating this restricted class

Here is a useful check on the query distribution, separate from the positive consequence. Suppose each of the `q_B` non-adaptive CRS queries has marginal distribution at most `M(n)` times the honest CRS distribution, pointwise, for a polynomial `M`. This includes exactly honest CRS marginals, with `M=1`. Then these unique SNARGs for `R∨R` already imply `L(R)∈P/poly`; under the original question’s complexity assumption this subclass is empty. Computational indistinguishability does not imply pointwise domination. The separate [adaptive query lemma](adaptive-crs-query.md) proves that it also gives a contradiction here, through an efficient disagreement test rather than through density domination, and allows adaptive queries.

To see this, fix `x,w₀,w₁`. Conditional on the extractor's complete random tape, its query CRSs are fixed and each root reply uses fresh prover randomness, as in AMPS Definition 2.7. Couple the two replies to a query CRS `c` on their common unique accepting proof. The chance of disagreement is at most `a₀(c)+a₁(c)`. A union bound over the queries, followed by the pointwise domination bound, gives

`SD(E^{P(x,w₀)}(x), E^{P(x,w₁)}(x)) ≤ 2q_B(n)M(n)α_B(n)`.

The extractor's private coins and any CRS trapdoors remain in this coupling; they are sampled independently of the witness, so revealing them does not invalidate the argument. The output distance is negligible, while the honest prover clears the knowledge threshold and `μ_B` is negligible. Apply [AMPS Lemma 3.1, PDF p. 18](https://opencryptology.org/2026/682.pdf#page=18), choosing a constant inverse-polynomial margin at sufficiently large lengths, to conclude `L(R)∈P/poly`. This is an elementary consequence of that known lemma and uniqueness, not an impossibility for every query distribution.

There is a further perfect-completeness case that does not need non-adaptivity. Suppose the honest CRS distribution has full support on all strings of its prescribed length, and completeness is perfect. Modify the honest prover to return a fixed rejection symbol on malformed CRS lengths. On every well-formed CRS, both witness choices always output the same unique accepting proof. On malformed lengths the modified replies also agree. Consequently the two complete prover oracles are identical, even under arbitrary adaptive black-box queries. The modified prover still has perfect honest completeness and is PPT. Knowledge soundness and Lemma 3.1 again imply `L(R)∈P/poly`.

These observations delimit plausible instantiations. The positive theorem above permits non-adaptive extraction queries far from the honest CRS distribution and permits negligible completeness error. It must not be read as validating a natural unique-SNARG construction or a generic trapdoor extractor with honest CRS marginals.

## Verification scope

The [arithmetic checker](../artifacts/check.py), with [exact constants](../artifacts/constants.json), verifies the rational margins and symbolic cancellation used above. It is not a machine verification of the cryptographic reductions. The independent check is the displayed algebra: `12/Q≤g/4`, the first-inequality margin is `g/2`, and the second left side is at most `9/16` while its right side is at least `15/16`. The fixed-query schedule and uniqueness coupling are mathematical proofs, not finite experiments.

This is an elementary restricted consequence of the cited theorem and the uniqueness observation in [AMPS ePrint 2026/2956, Lemma A.3](https://opencryptology.org/2026/2956.pdf#page=25). No claim of a new general cryptographic implication is made.

The exact shared-checker stdout is archived in [check-output.txt](../artifacts/check-output.txt).

## Broader honest-proof condition

The [computational-unambiguity extension](unambiguous-snarg.md) only needs negligible disagreement between two efficiently generated accepting proofs. It adds that negligible term to δ and retains the same numerical proof. It does not extend the enumerative simulation claim for statistical uniqueness.
