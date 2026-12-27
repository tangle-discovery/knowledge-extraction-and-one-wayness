---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":22,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":35,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# A restricted composition when query growth is smaller than compression gain

This is a formal S1a parameter construction for a restricted quantitative class. A later [reply-budget barrier](reply-budget-barrier.md) proves that this class cannot exist for a language outside P/poly. Its arithmetic remains valid, but it is not a nonvacuous hard-language implication. Arbitrary polynomial query complexity in batch size does not satisfy its hypothesis.

Let `S=R∨R`. Suppose the input BARG for `S^{∧t}` has a uniform verifier and a polynomial-size honest prover, negligible completeness error `α_B`, black-box strict-time knowledge threshold `η_B≤1/2`, and negligible extraction failure `μ_B`. Suppose its weakly non-adaptive extractor's rewind indices depend only on the lengths, batch size and pre-sampled coins, not on the batch statement values. Response circuits use only their selected transcript branch. Assume the following uniform bounds for all polynomial batch sizes, for fixed nonnegative exponents and positive constants:

`C_B(n,t) ≤ A n^c t^{1−γ}`,

`q_B(n,t)+1 ≤ B n^a t^b`,

`d_B(n,t)+1 ≤ D n^d t^e`,

where `γ>0` is constant and

`γ > 4b+12e`.

Take the exponents to be fixed rational numbers, so all selected polynomial parameter bounds are effective. The general real-constant case can be bounded by rational exponents with a remaining positive slack. These are restrictions on the given extractor and round growth, not additional cryptographic hardness assumptions.

Then a BKPRV24 Figure 3.1 composition satisfies Theorem 7.2 with the explicit choices below. Its honest prover is non-uniform, as in BKPRV24. The use of Theorem 7.2 with that prover is justified separately in [the non-uniform-prover lemma](nonuniform-prover.md).

## Parameter choices

Put

`β = γ/4−b−3e > 0`,

`T = max(1, ⌈(a+3d+c/4+1)/β⌉)`,

and let `t(n)` be the smallest power of 2 at least `n^T`. Thus `n^T≤t<2n^T` for `n>1`. Define

`U(n)=A n^c t(n)^{−γ}`,

`τ(n)=√U(n)`.

Use the sparse minimax distribution with accuracy `τ`. Its advice is polynomial size, since `1/τ` and `t` are polynomial in `n`. For small exceptional lengths where `U≥1`, use arbitrary fixed finite protocol descriptions; all claims concern sufficiently large lengths.

Use the nonce-normalized header protocol of [the extraction lemma](header-extraction.md) with `s=8` and nonce length `ℓ=n+12`. Its exact derived parameters are

`α(n)=α_B(n,t(n))`,

`η(n)=3/4`,

`μ(n)=[(1+μ_B(n,t(n)))/2]^8+28·2^{−(n+12)}`,

`q(n)=8(q_B(n,t(n))+1)`,

`k(n)=d_B(n,t(n))+1`,

`δ(n)=3√U(n)`.

The extractor's success probability is at least `1−μ`; a larger `μ` bound may be used if the displayed expression exceeds 1 at an exceptional length. The honest transcript distance is at most

`√(2 ln(2) C_B/t)+τ ≤ (√(2 ln(2))+1)√U < 3√U = δ`.

Thus the strict distinguishing inequality is respected. This is honest-verifier statistical WI and therefore honest-verifier CWI. The header extraction lemma establishes the knowledge parameters and the required weakly non-adaptive shape. Ordinary computational soundness and completeness follow from BKPRV24 Lemma 3.2. No malicious-verifier upgrade or one-way function is assumed.

## Exact bounded-time sampling of the non-uniform advice

The sampling can use a fixed number of coins. The BKPRV24 minimax game's column set consists of triples `(x,y,z)`, so it has at most `2^{n+2m(n)}` elements. Let `v` be the game's value and sample `h` rows independently from an optimal row strategy. Hoeffding's bound and a union bound give

`Pr[∃ column whose empirical payoff exceeds v+τ] ≤ 2^{n+2m} exp(−2hτ²)`.

Choose `h` as the smallest power of two at least

`max(1,[(n+2m)ln(2)+1]/(2τ²))`.

The displayed failure probability is at most `exp(−1)<1`, so a multiset of exactly that power-of-two size exists. Store it as non-uniform prover advice. Its row data have exactly `h t(n+2m)` bits under the fixed-length encoding. This gives an explicit polynomial bound, using

`h < 2 max(1,[(n+2m)ln(2)+1]/(2τ²))`.

Sampling its row uses `log₂ h` coins; sampling the coordinate uses `log₂ t` coins; choosing one of the two stored witnesses in every coordinate uses `t` coins. A circuit can select a row in time polynomial in the stored advice size. There is no unbounded rejection loop. The verifier and extractor do not read this advice. If the relation has no valid length-n instances, completeness and WI are vacuous at that length; arbitrary dummy honest-prover advice suffices, while the extractor lemma is unchanged.

This is the standard probabilistic proof of the sparse-minimax sampling step, with a power-of-two sample count chosen explicitly. It does not claim a new uniform minimax algorithm.

## Substitution into Theorem 7.2

For all sufficiently large `n`, `α_B≤1/16` and `μ_B≤1/4`. The exact extraction bound above is then less than `1/32`. Choose

`ε=1/8`, `Q(n)=384k(n)`.

The first inequality is

`α+η+12k/Q ≤ 1/16+3/4+1/32 = 27/32 < 28/32 = 1−ε`.

For the second inequality, retain all factors:

`80qkQ²√δ`

`= 80·8(q_B+1)·k·384²k²·√3·U^{1/4}`

`≤ 640·384²√3·B D³ A^{1/4} · n^{a+3d+c/4} t^{b+3e−γ/4}`.

Let the fixed constant

`M = 640·384²√3·B D³ A^{1/4}`.

Since `t≥n^T` and `b+3e−γ/4=−β<0`, this is bounded by

`M n^{a+3d+c/4−Tβ} ≤ M/n`.

Consequently for every sufficiently large `n>2M`,

`2μ+80qkQ²√δ < 1/16+1/2 = 9/16 < 7/8 = 1−ε`.

All of `k,q,Q` are polynomial in the original instance length, since `T` is a fixed constant. Also `Tγ>c`, so `U→0` and eventually the compression hypothesis `C_B/t<1` of BKPRV24 holds. The construction therefore meets every mathematical parameter condition of Theorem 7.2. As a formal application this would give AI-OWFs under `L(R)∉ioP/poly`; however, the reply-budget barrier already contradicts that complexity premise for this class, so no hard-language instantiation is supplied.

## The SNARG specialization

View the input SNARG as one CRS/proof pair. Require a fully non-adaptive black-box strict-time sequence of CRS queries, as discussed in the unique-SNARG lemma. Here `d_B=1`, `k=2`, and one can take `D=2`, `d=e=0`. The remaining restricted hypothesis is

`C_B(n,t)≤A n^c t^{1−γ}`, `q_B(n,t)+1≤B n^a t^b`, `γ>4b`.

Use

`β=γ/4−b`, `T=max(1,⌈(a+c/4+1)/β⌉)`, `Q=768`.

The same substitution applies with `M=640·384²√3·8B A^{1/4}`. This is an **interactive** construction with `k=2`; it does not invoke or identify the two modes of BKPRV24 Theorem 3.12. General adaptive CRS-query extraction is outside this specialization.

## Why this is not S1 in full

BKPRV24's compression condition gives `γ>0`. Strict polynomial-time extraction only gives some polynomial query bound, which can have `b≥γ/4`. It also does not impose the required weakly non-adaptive, statement-oblivious rewind indices. Neither extra property has been derived from the general hypothesis.

The displayed estimate scales as `t^{b+3e−γ/4}`. If this exponent is nonnegative, increasing batch size alone no longer makes this particular certified estimate vanish. This is a limitation of the sufficient estimate proved here. It is not a lower bound on actual transcript distance or on every possible extractor, so it is not a refutation of S1 or of all BKPRV24-shaped transformations.

Theorem 7.1 is not used: the construction provides honest-verifier WI, and no claim of full CWI is made.

## Arithmetic certificate and independent check

The [checker](../artifacts/check.py), with [input constants](../artifacts/constants.json), verifies the exact rational margins and the symbolic exponent identity. The independent hand calculation is `q·k·Q²` proportional to `q k³`, and `√δ` proportional to `(C_B/t)^{1/4}`. Their batch-size exponents are respectively `b+3e` and `−γ/4`, giving exactly `−β`; the numerator exponent in `n` is exactly `a+3d+c/4`. The bound uses the lower bound on `t` only after this exponent has been shown negative. No factor of 2 from rounding `t` is discarded in a favorable direction.

The exact shared-checker stdout is archived in [check-output.txt](../artifacts/check-output.txt).

Source anchors: [BKPRV24 minimax game, PDF p. 22](https://opencryptology.org/2023/754.pdf#page=22), and [AMPS Theorem 7.2, PDF p. 35](https://opencryptology.org/2026/682.pdf#page=35).
