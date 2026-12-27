---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2026/682.pdf","sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b","page":35},{"url":"https://opencryptology.org/2026/881.pdf","page":4,"sha256":"8e953b2045151d3cdd2a53930a3aa3527229880192e905c1cb40ed20427b10b0"}]
---

# Computational unambiguity suffices for the direct SNARG consequence

This broadens the elementary unique-SNARG partial. It is a restricted S1a result and remains UNKNOWN for unrestricted S1. Computational unambiguity is an extra protocol hypothesis; fully non-adaptive strict-time black-box CRS extraction remains another.

Fix `S=R∨R`. Suppose the input CRS SNARG for S has uniform PPT honest prover P, deterministic verifier V, negligible completeness error α_B, and the specified strict-time black-box `(η_B,μ_B)` knowledge guarantee, negligible μ_B and noticeable gap. Assume its CRS-query list is fixed from x and extractor coins before any reply. Let `q=max(1,q_B)` by harmless fixed-query padding.

In place of statistical uniqueness, assume **computational unambiguity**: every non-uniform PPT adversary, given an honest CRS, has negligible probability of outputting the same statement x and two different accepting proofs. Even the version restricted to fixed statements suffices. [Freitag–Wichs 2026/881, PDF p. 4](https://opencryptology.org/2026/881.pdf#page=4) distinguishes this computational notion from statistical uniqueness; no claim is made that their constructions have the specified black-box extractor.

## The honest-proof collision bound

Let χ(n) be the maximum, over all valid `(x,w₀),(x,w₁)` at length n, of

`Pr[π₀≠π₁ and V(C,x,π₀)=V(C,x,π₁)=1]`,

where `C←G(1^n)` and the two honest provers use independent coins. Then χ is negligible. Indeed, a non-uniform adversary can hardcode a maximizing triple `(x,w₀,w₁)` at every length and run the two honest provers. These triples have polynomial length, so this is one polynomial-size adversary family. Applying computational unambiguity to that family bounds the entire maximum sequence. Finding the maximum efficiently is unnecessary; the unambiguity quantifier is non-uniform.

Couple two honest transcript experiments by using the same CRS and independent prover coins. Their messages differ only if at least one proof rejects or two different accepting proofs are found. Thus

`SD((C,P(C,x,w₀)),(C,P(C,x,w₁)))≤2α_B(n)+χ(n)`.

This is statistical honest transcript WI, despite using computational unambiguity as the hypothesis. The adversary needed to witness a failure of this particular collision bound is efficient and has both honest witnesses as advice. The argument does not assert statistical uniqueness of all accepting proofs.

## Exact parameter substitution

Keep the same one-pair argument and extractor. Its parameters are

`(k,α,η,μ,q,δ)=(1,α_B,η_B,μ_B,max(1,q_B),2α_B+χ+2^{−n})`.

The final positive term enforces the strict CWI advantage bound. The fixed root queries are fully non-adaptive, hence weakly non-adaptive. No batch transformation or prover non-uniformity is introduced.

Choose `g=1/p≤min(1/4,1−α_B−η_B)`, `ε=g/4`, `Q=ceil(48/g)`. Then

`α+η+12/Q≤1−g+g/4=1−3g/4<1−ε`.

The function δ is negligible, so eventually μ_B≤1/32 and `δ≤(160qQ²)^{−2}`. Therefore

`2μ+80qQ²√δ≤1/16+1/2=9/16<15/16≤1−ε`.

These are [AMPS Theorem 7.2's inequalities, PDF p. 35](https://opencryptology.org/2026/682.pdf#page=35). Consequently, under `L(R)∉ioP/poly`, AI-OWFs exist for this restricted class. Compression is not used, so sufficiently compressing unambiguous SNARGs satisfying these extractor conditions are included.

## Scope and relation to the uniqueness observation

The [unique-proof page](unique-snarg.md) is the special case χ=0 under perfect statistical uniqueness; negligible statistical uniqueness error may also be included in χ. Its known source observation, AMPS 2026/2956 Lemma A.3, constructs an inefficient simulator by enumerating accepting proofs. That specific `2^{proof length}poly(n)` simulator is **not** claimed under computational unambiguity: an inefficient enumeration might find an accepting proof that honest provers never efficiently produce. The coupling above proves only the pairwise honest transcript distance needed here.

The honest-CRS domination limitation extends as well: if fixed extraction-query marginals are pointwise bounded by M times the honest CRS measure, the same coupling yields extractor-output distance at most `qM(2α_B+χ)`. Polynomial q,M then give `L(R)∈P/poly` through AMPS Lemma 3.1. Thus the broader class still needs appropriate non-honest extraction queries under a hard-language assumption.

No known all-NP SNARG is verified here against both computational unambiguity and this strict fully non-adaptive black-box extraction requirement. This is an elementary restricted theorem, not a claim of a new general necessity result or a verified construction.

## Verification

The [program](../artifacts/check.py), [input](../artifacts/constants.json), and [exact stdout](../artifacts/check-output.txt) verify the first/second inequality constants from the unique case and the pointwise Boolean union bound for all eight possible rejection/disagreement event states. Since that bound is linear under expectation, checking its Boolean states covers arbitrary probability distributions over those states. Independently, the analytical coupling and the non-uniform maximizing-adversary argument above establish the security claim. The arithmetic artifact does not assume that a known construction supplies the additional extractor.


The [adaptive setup-query audit](adaptive-crs-query.md) strengthens this instantiation limitation. For arbitrary adaptive extraction, the output distance is at most q(2α_B+χ)+sum_i ν_i, where ν_i is the positive gap between the i-th P₀-run CRS marginal and honest setup under the efficient test that independently generates the two honest proofs and compares them. Computational indistinguishability of all such marginals therefore also gives P/poly. Under L(R)∉ioP/poly, some marginal has test gap>1/(4q) eventually at balanced lengths. This is not a weak-non-adaptivity conversion or an unrestricted SNARG impossibility.
