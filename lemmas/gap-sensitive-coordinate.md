---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":19,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":35,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# Coordinate composition with a shrinking input knowledge gap

This extends the restricted coordinate-extractor theorem to arbitrary noticeable input knowledge gaps. It is still **U3, not unrestricted S1**: a cheap coordinate extractor and a statement/index-oblivious branch-local schedule are additional hypotheses. The theorem exposes an extra batch-size exponent that is hidden by assuming η_B≤1/2.

## Hypotheses and parameters

Let S=R∨R. There is a BARG for S^{∧t}, with a uniform verifier, polynomial-size possibly non-uniform honest prover, and negligible completeness and knowledge failures α_B(n,t),μ_B(n,t). Its full-vector black-box strict-time extractor is part of the input premise. In addition, assume the coordinate interface E_C(Y,j) from [coordinate-composition.md](coordinate-composition.md): at acceptance probability greater than η_B(n,t), it returns a valid witness for Y_j with failure at most μ_B(n,t), using at most q_C(n,t) oracle queries in strict polynomial time.

Its query schedule is weakly non-adaptive in the branch-local sense of AMPS Definition2.11 as used in Lemma4.5: the chosen previous-prefix indices depend only on lengths and extractor coins, independently of the batch contents Y and the requested j. Response circuits may depend on Y,j and on their selected prefix. All statements and witnesses have fixed polynomial bounds, and oversized header/reply handling is bounded as in the original header lemma.

Suppose fixed constants A,B,D>0, A_g∈(0,1], γ>0 and nonnegative exponents a,b,c,d,e,h,u satisfy, on the chosen polynomial batch sizes,

`C_B(n,t)≤A n^c t^{1−γ}`,

`q_C(n,t)+1≤B n^a t^b`,

`k(n,t)=d_B(n,t)+1≤D n^d t^e`,

`g(n,t):=A_g n^{−h}t^{−u}≤1−η_B(n,t)`.

Assume

`γ>4b+12e+8u`.

Set

`β=γ/4−b−3e−2u>0`,

`T=max(1,ceil((a+3d+2h+c/4+1)/β))`,

`t(n)=the smallest power of two at least n^T`,

`U=A n^c t^{−γ}`, `τ=√U`, `ℓ=n+12`.

All these choices are explicit functions of input parameter bounds. Since t<2n^T and all exponents are fixed, every algorithm, parameter, header and advice length remains polynomial in n. The source power-saving compression coefficient is γ; its requirement here is stronger by the displayed query, round, and gap exponents.

## Knowledge and honest-verifier privacy

Use [BKPRV24 Figure3.1, PDF p.19](https://opencryptology.org/2023/754.pdf#page=19), instantiated with S. Prepend the ignored verifier nonce for prefix normalization. Apply the [header extraction lemma](header-extraction.md) with θ=1/2 and s=8, replacing only its full-vector call by E_C. The derived tuple is

`α=α_B`,

`η=(1+η_B)/2`,

`μ≤((1+μ_B)/2)^8+28·2^{−(n+12)}`,

`q=8(q_C+1)`, `k=d_B+1`,

`δ=3√U`.

The honest privacy advantage is at most `√(2ln(2)C_B/t)+τ<3√U`. The strict inequality is valid because `√(2ln(2))+1<3`. The sparse-minimax distribution has the same polynomial advice cost in 1/τ and t as the source; it is not an efficient uniform advice-generation claim. The [non-uniform honest-prover extension](nonuniform-prover.md) carries this fixed advice through AMPS Theorem7.2.

For extraction, p>η implies that the mass of header states whose conditional batch acceptance exceeds η_B is greater than 1/2. Each of the eight independently sampled header attempts therefore returns the requested coordinate except with probability at most (1+μ_B)/2; prefix-nonce collisions contribute at most 28·2^{−ℓ}. This uses no rejection sampling of rare states. The extractor runs all eight attempts, with their rewind schedules fixed before interaction. Its response circuits read Y and j from the selected header prefix, which is precisely why independence of the scheduled indices from Y,j is required. Thus the resulting extractor is strict polynomial time, black-box, and weakly non-adaptive.

Eventually μ_B≤1/4 and n≥1. The exact rational estimate already checked in the header lemma gives μ<1/32. Also α_B≤g/8 eventually: g is inverse polynomial along this fixed t(n), whereas α_B is negligible.

## Theorem7.2, with every term substituted

Choose

`ε=g/16`, `Q=ceil(96k/g)`.

Here ε is inverse polynomial and Q is polynomial. Since k≥1 and 0<g≤1,

`96k/g≤Q≤97k/g`.

Using η≤1−g/2 and eventual α≤g/8, the first inequality is

`α+η+12k/Q≤g/8+1−g/2+g/8`

`=1−g/4<1−g/16=1−ε`.

For the second inequality, its WI term satisfies

`80qkQ²√δ`

`≤640·97²√3·(q_C+1)k³ g^{−2} U^{1/4}`

`≤M n^{a+3d+2h+c/4}t^{b+3e+2u−γ/4}`,

where

`M=6021760√3 · B D³ A^{1/4} A_g^{−2}`.

The exponent of t is −β. The definition of T and t≥n^T give

`n^{a+3d+2h+c/4}t^{−β}≤n^{−1}`.

Thus the actual retained upper bound is

`2μ+80qkQ²√δ≤2[((1+μ_B)/2)^8+28·2^{−(n+12)}]+M/n`.

Eventually μ<1/32 and n>2M, so

`2μ+80qkQ²√δ<1/16+1/2=9/16`

`<15/16≤1−g/16=1−ε`.

These are exactly the two inequalities of [AMPS Theorem7.2, PDF p.35](https://opencryptology.org/2026/682.pdf#page=35). It follows that, under L(R)∉ioP/poly, **AI-OWFs exist for this restricted class**. No full-CWI upgrade or Theorem7.1 application is asserted.

## SNARG specialization and interpretation

For a CRS/proof input the header protocol has k=2, regardless of how η_B approaches1. The same formula specializes with d=e=0 and any D≥2. Its sufficient exponent condition is

`γ>4b+8u`,

and one may take

`T=max(1,ceil((a+2h+c/4+1)/(γ/4−b−2u)))`.

The explicit output parameters are η=(1+η_B)/2, q=8(q_C+1), k=2, ε=A_g n^{−h}t^{−u}/16, Q=ceil(192/g), and α,μ,δ as above. If the coordinate interface is supplied by the earlier indexed-trapdoor model, η_B=1/2 allows g=1/2 (h=u=0); the original sharper constant-gap corollaries remain valid.

The added factor is g^{−2} in Q². A batch-dependent gap g≈t^{−u} therefore charges eight u units against the compression exponent γ. For example, formally setting b=e=0,γ=1,u=1 violates this sufficient condition, even with constant coordinate query cost. That arithmetic diagnoses the gap-sensitive condition; it is not an impossibility theorem for those parameters or an asserted BARG construction.

The theorem does not rescue the old full-vector query regime: setting q_C=q_B still conflicts with the general reply-budget lower bound under the hard-language premise. The additional index-dependent coordinate routine is essential, and its existence is not proved from the specified generic extractor.

## Verification

The [program](../artifacts/check.py), [exact input](../artifacts/constants.json), and [stdout](../artifacts/check-output.txt) verify the coefficients after cancelling the universally positive g: first deficit1/4 versus required1/16, integer second-term factor6021760, exponent margin γ−4b−12e−8u, and the universal exponent cancellation to−1. The independent analytic derivation is displayed above. The finite arithmetic does not certify the extra extraction interface or remove its scope restriction.
