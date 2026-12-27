---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2026/682.pdf","page":35,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"},{"url":"https://opencryptology.org/2023/754.pdf","page":23,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"}]
---

# Error tuning must account for query growth

This is an exact compatibility diagnostic for the published inequalities and the bounds proved in this run. It is not an impossibility result for the transformation or a refutation of S1.

## Eliminating Q from Theorem 7.2: a necessary condition

Put `h=1−α−η`. If both Theorem 7.2 inequalities hold for some `ε>0,Q>0`, then `ε<h`, `ε<1−2μ`, and

`Q>12k/(h−ε)`.

Substituting this strict lower bound into the second inequality gives

`√δ < (1−ε−2μ)(h−ε)² / (11520 q k³)`.

In particular, since both positive numerator factors decrease with `ε`,

`δ < [(1−2μ)h²/(11520 q k³)]²`.                 (N)

This is only a necessary condition: it omits the requirement that the margin and chosen `ε` be inverse polynomial, and optional integer rounding if one restricts `Q` to integers. It must not be used as a sufficient parameter theorem. Its point is that enlarging `Q` cannot compensate for a large `δ`; `Q` already has a lower bound from the completeness/knowledge gap.

Theorem 7.1 similarly requires, when its structural hypotheses hold,

`δ < (1−ε−2μ)/(2k q^{k+1})`.                  (C)

These are direct rearrangements of [AMPS Theorems 7.1 and 7.2, PDF p. 35](https://opencryptology.org/2026/682.pdf#page=35).

## The integer-Q criterion and a sufficient condition

The source inequalities allow a polynomially bounded `Q`; integer `Q` is a convenient optional convention used here. For a fixed `ε` with `0<ε<min(h,1−2μ)`, put `a=12k`, `b=80qk√δ`, `m=1−2μ`. The target inequalities are exactly

`Q>a/(h−ε)` and `bQ²<m−ε`.

Their admissible integer interval is nonempty if and only if

`b[⌊a/(h−ε)⌋+1]² < m−ε`.                    (I)

The smallest possible integer `Q` is the bracketed quantity, and the second left side increases with `Q`. This proves necessity and sufficiency for fixed `ε`; it also handles `δ=0`, where `b=0`. To meet the theorem's complexity requirements, `h−ε` must remain inverse polynomial so this choice of `Q` is polynomial. Mere strict positivity at a length, with a smaller-than-inverse-polynomial margin, does not suffice asymptotically.

There is also a convenient sufficient condition matching (N) up to an absolute constant. Suppose `h,m` are both inverse polynomial or larger and `k,q≥1` are polynomial. If

`√δ ≤ m h²/(100000 q k³)`,                  (S)

choose `ε=min(h,m)/4` and `Q=⌈24k/h⌉`. If an exact reciprocal-polynomial epsilon is required, replace this epsilon by any smaller reciprocal polynomial bounded by half this positive value. Since `h≤1` and `k≥1`,

`12k/Q≤h/2`, `Q≤25k/h`.

The first left side is at most `1−h/2<1−ε`. The second WI term is at most

`80qk(25k/h)² · [m h²/(100000qk³)] = m/2`.

Its complete left side is therefore at most `2μ+m/2=1−m/2<1−ε`. Both choices have the required polynomial bounds. Thus the feasibility scale is `q k³ √δ / [(1−2μ)h²]`, within the explicit constants 11520 and 100000; the two displayed conditions are not an exact replacement at their narrow boundary, where inverse-polynomial margins, and integer rounding when imposed, matter.

The case of a zero-query extractor can be treated separately: knowledge applied to the honest prover already supplies a witness-finding algorithm independent of the prover. The diagnostic on this page uses `q≥1`, as does its formal example below.

## A precise parameter regime where the current certificate fails

Consider the formal input bounds

`C_B(n,t)=n`, `q_B(n,t)+1=t`, `d_B=1`,

with `t≥16n`. These are a parameter illustration, not an asserted construction of an input BARG. In particular, we do not infer protocol existence, knowledge soundness, or an actual WI lower bound from these numbers.

The default header extractor gives `k=2`, `η=3/4`, `q=8t`. The convenient BKPRV24 certificate used in this run is `δ_cert=3√(n/t)`. Even setting `α=μ=0` optimistically cannot make these declared bounds satisfy the target inequalities. Actual nonnegative errors can only worsen the comparisons.

| Test | Necessary upper limit on δ in this regime, even as ε approaches 0 | Ratio of δ_cert to that limit |
|---|---|---|
| Theorem 7.1 numerical test, assuming full CWI were separately supplied | `1/(2048 t³)` | `6144 √n · t^{5/2}` |
| Theorem 7.2, condition (N) with h=1/4 | `1/(11796480 t)²` | `3·11796480² √n · t^{3/2}` |

Thus, for the specified declared bounds, no admissible choice of `ε` or `Q` repairs either numerical test. There is a separate full-CWI hypothesis gap before Theorem 7.1 can be used at all.

An independent check of the second row avoids eliminating `Q`. Its first inequality forces `Q>96`, while the WI term is

`80qkQ²√δ_cert = 1280√3 Q² n^{1/4} t^{3/4}`

`> 11796480√3 n^{1/4} t^{3/4} > 1`.

The right side of the second inequality is less than 1. For the first row, the WI term alone equals

`2k q^{k+1} δ_cert = 6144√n t^{5/2} > 1`.

## Why choosing a smaller sparse-minimax slack is insufficient in this estimate

The [BKPRV24 proof, p. 23](https://opencryptology.org/2023/754.pdf#page=23) certifies

`Δ_BK=√(2 ln(2) n/t)+τ`,

where `τ>0` is tunable. Sending `τ` to a smaller inverse polynomial removes its contribution but leaves `√(2 ln(2) n/t)` in the certificate. Since `ln(2)>1/2`, this retained term exceeds `√(n/t)`. Substituting even that smaller certificate into the same query regime still makes the two WI cost terms grow as `√n t^{5/2}` and `n^{1/4}t^{3/4}`, respectively.

This retained term is a **floor on this particular upper-bound certificate**, not a lower bound on achievable WI. An input protocol may have much smaller actual distance, another analysis may prove it, or another extractor may have a smaller query count. Padding an extractor with dummy queries also cannot establish a lower bound on the best extractor. None of these possibilities is excluded here.

Consequently the original question’s suggestion to choose `δ` after fixing `q` must be checked for self-consistency: increasing the batch size to tune the WI bound also changes the input size and potentially the query count. The restricted theorem solves that compatibility condition when `γ>4b+12e`. General strict polynomial time alone does not supply this exponent relation.

The [arithmetic checker](../artifacts/check.py), with [input constants](../artifacts/constants.json), verifies the denominators and exact coefficients in the table. The all-parameter and all-`Q` statements are proved by the displayed monotonic inequalities, not a finite parameter search.

The exact shared-checker stdout is archived in [check-output.txt](../artifacts/check-output.txt).
