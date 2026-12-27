---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":20,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2023/754.pdf","page":22,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":18,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# An entropy-rate reply-budget barrier

This strengthens the full-vector reply-budget lemma from a fixed Pinsker constant to an asymptotically unit reply rate. It does not provide a lower bound for an arbitrary index-dependent coordinate extractor.

Let S=R∨R and take the same input assumptions as [the full-vector reply-budget lemma](reply-budget-barrier.md): polynomial batch size t, uniform verifier, polynomial-size honest prover, negligible α_B,μ_B, noticeable completeness/knowledge gap, and a strict polynomial-time black-box full-vector extractor using at most q_B queries. Let C_B≥1 be the capped per-conversation prover-communication bound. Its exactly encoded reply string has length

`L*=q_B(C_B+1)`.

For every fixed inverse-polynomial ε∈(0,1), if L*/t≤1−ε eventually, then L(R)∈P/poly. If this holds at infinitely many balanced original input lengths, then L(R)∈ioP/poly. Hence under L(R)∉ioP/poly, for every such ε, eventually

`q_B(C_B+1)/t>1−ε`.                         (ER)

In particular the positive part of the deficit below rate 1 is negligible. Zero-communication lengths have the separate trivial circuit consequence already proved. All round counts and adaptive extraction strategies are allowed in (ER).

## 1. Exact entropy-to-distance inequality

Let B=(B₁,…,B_t) be independent uniform bits and Z=f(B) any randomized L-bit encoding. For each j let δ_j be the statistical distance between Z conditioned on B_j=0 and on B_j=1. Write H₂ for binary entropy and

`g(d)=1−H₂((1−d)/2)`, for d∈[0,1].

Conditioned on a value z, let p_z=Pr[B_j=0|Z=z]. Then

`δ_j=E_Z|2p_Z−1|`,

`I(B_j;Z)=1−E_Z H₂(p_Z)≥g(δ_j)`.

The last step is concavity of binary entropy, using H₂(p)=H₂(min(p,1−p)). Independence and entropy subadditivity give

`sum_j I(B_j;Z)≤I(B;Z)≤H(Z)≤L`.

The function g is increasing and convex: g(0)=0,g(1)=1, and on its interior `g''(d)=1/[ln(2)(1−d²)]>0`. Jensen therefore yields

`g((1/t)sum_j δ_j)≤L/t`.

The same proof holds with independent public coins R: condition on R, apply the argument, then average over j,R and apply convexity once more. In particular, for every ρ<1,

`E_{j,R} δ_j(R)≤g^{-1}(ρ)` if L/t≤ρ.        (E)

This replaces the square-root bound in [BKPRV24 Lemma 3.4, PDF p.20](https://opencryptology.org/2023/754.pdf#page=20). It is derived here directly rather than attributed to a different statement in the source.

## 2. An explicit noticeable distance margin

Put β=ε²/64. For 0<ε≤1, elementary logarithm inequalities give

`H₂(β)≤β log₂(1/β)+2β`

`≤(ε²+ε)/16≤ε/8`.

Indeed, `−(1−β)ln(1−β)≤β`, `ln(2)≥1/2`, and `ln(1/ε)≤1/ε−1`. Substituting log₂(1/β)=6+2log₂(1/ε) gives the middle bound explicitly. Therefore

`g(1−2β)=1−H₂(β)≥1−ε/8>1−ε`.

Under L/t≤1−ε, (E) and monotonicity imply

`E_{j,R} δ_j(R)<1−2β`.

Thus a noticeable gap below encoding rate 1 guarantees a noticeable gap below perfect distinguishability, without using Pinsker's inequality.

## 3. Minimax, knowledge preservation, and circuits

Apply the same [BKPRV24 exchangeability/minimax game, PDF pp.22–23](https://opencryptology.org/2023/754.pdf#page=22) to the virtual sampler of the full extractor reply string. Its game value is now at most g^{-1}(L*/t), because the compression inequality used in Proposition 3.8 has been replaced by (E). The row/column strategies and the sparse-minimax argument are unchanged. This sampler remains strict polynomial time and independent of the later planted index. Arbitrary extractor adaptivity is already encoded in its reply string and independent coins.

Choose sparse slack τ=β/4 and one outer extraction attempt with θ=1−β/8. The non-uniform advice remains polynomial since 1/β is polynomial. The actual Figure 3.1 header uses the original batch verifier; the virtual sampler is only the device for choosing this advice. The preserved parameters are

`η_H=1−β(1−η_B)/8`,

`μ_H≤β/8+(1−β/8)μ_B`,

`q_H=q_B+1`, `k=d_B+1`, `α_H=α_B`.

Eventually μ_B≤β/8, hence μ_H≤β/4. The extractor-output distance, by the same reply-replay and post-processing argument, is bounded by

`Δ_E≤1−2β+τ=1−7β/4`.

Consequently

`2μ_H+Δ_E≤1−5β/4<1−β`.

The honest acceptance clears η_H because α_B is negligible and the original gap is noticeable. Apply the pointwise proof of [AMPS Lemma 3.1, PDF p.18](https://opencryptology.org/2026/682.pdf#page=18), with margin β, exactly as in the earlier reply-budget argument. It gives the stated eventual or infinitely-often circuit consequence. Balanced OR lengths are evaluated at original input lengths as in that argument. This proves (ER).

## 4. Sharper actual inherited-strategy obstruction

Use the masked-majority augmented input from [the actual-distance lemma](masked-majority-obstruction.md), in its compression regime. Let ρ=C₀/t∈(0,1), C₊≤2C₀, and let m=q_B be any full-vector query bound for that augmented input. Its actual distinguishing floor is δ≥(1/2)√ρ for every header distribution.

Choose ε=1/16 in (ER). It gives `m(C₊+1)/t>15/16`. Since C₊+1≤3C₀,

`mρ>5/16`.

Also m≥1 at these hard lengths: an extractor with no queries would have violated (ER). An inherited header bound has q≥m+1. Write a=5/16. For all k≥1,

`2kq^{k+1}δ≥q²√ρ>(m+1)²√(a/m)`

`≥4√a=√5>2`.

The last step uses `(m+1)²≥4m` and m≥1. Hence Theorem 7.1's second inequality fails, even before adding 2μ.

If Theorem 7.2's first inequality holds, Q>12k. Its WI term then satisfies

`80qkQ²√δ>(11520/√2) k³ (m+1)ρ^{1/4}`

`>(11520/√2) k³ (m+1)(a/m)^{1/4}`

`≥11520√2 a^{1/4}=5760√2·5^{1/4}>12000`.

Here `(m+1)⁴≥16m²≥16m`. The final strict comparison is exact: the fourth power of its ratio to 12000 is `414720/390625>1`. Both arguments hold for all header thresholds, repetitions, ε,Q and any full-vector input extractor; adding nonnegative 2μ cannot repair either inequality.

The same shared-query-readout limitation inherits these sharper bounds. Under only L(R)∉P/poly, the pointwise argument from the actual-distance lemma gives infinitely many violating balanced lengths, so the constant-round test still cannot hold eventually.

## 5. The exact information bound is asymptotically sharp

There is also a tightness check for every fixed compression rate, by the standard random-covering argument. For any fixed ρ∈(0,1) and ζ>0, for every sufficiently large t there is a deterministic mapping to at most floor(ρt) bits for which

`(1/t)sum_j δ_j>g^{−1}(ρ)−ζ`.

This is an information-theoretic statement about arbitrary encodings; it does not assert efficient encodability or the existence of a BARG.

To prove it, choose D∈(0,1/2) slightly above `(1−g^{−1}(ρ))/2`, so that `1−H₂(D)<ρ` and `1−2D>g^{−1}(ρ)−ζ/2`. Put k=floor(Dt), p=k/t and M=2^{floor(ρt)}. A radius-k Hamming ball has volume

`V=sum_{i=0}^k binom(t,i)≥binom(t,k)≥2^{t H₂(p)}/(t+1)`.

For the final inequality, in the binomial distribution with success probability p=k/t, the k-th term is a mode. Its probability is at least1/(t+1), since there are t+1 possible values. Rearranging that probability gives exactly the displayed type-class bound. This also proves the bound at p=0,1 by continuity or directly.

Choose M centers independently and uniformly in {0,1}^t. For every fixed input B, the probability no center lies in its radius-k ball is

`(1−V/2^t)^M≤exp(−MV/2^t)`.

The expected uncovered fraction over the codebook is the same expression. Some deterministic codebook therefore has uncovered fraction at most e_t=exp(−MV/2^t). By continuity of H₂ and p→D, there is a fixed σ>0 such that, eventually,

`MV/2^t≥2^{σt−1}/(t+1)`.

In particular e_t→0. Encode B by the index of its nearest center, breaking ties by the first index. Decode to that center. Covered inputs have relative Hamming error at most D, so the average per-bit decoding error on uniform B is at most D+e_t. For each unbiased input bit the optimal guessing success from the encoding is (1+δ_j)/2. It is at least the success of this decoder. Thus

`(1/t)sum_j δ_j≥1−2D−2e_t>g^{−1}(ρ)−ζ`

for all sufficiently large t. This proves the tightness statement. Together with Section1's upper bound, it identifies the optimal universal length-only curve asymptotically. Any improvement for actual BARG/extractor samplers would have to exploit an additional property of those samplers, rather than only their output length. The codebook construction here can have exponential size and the proof makes no uniform efficiency claim.

## Scope and verification

At L=t, the identity mapping f(B)=B has δ_j=1 for every coordinate. Thus once the virtual reply budget reaches t, its length alone cannot universally force extractor-output overlap. Rate1 is the sharp boundary for this universal compression step; this does not assert optimality of every query bound or construct a BARG at that boundary.

The [program](../artifacts/check.py), [input](../artifacts/constants.json) and [stdout](../artifacts/check-output.txt) verify the rational margin β=1/16384, `2μ_H+Δ_E≤65531/65536<65532/65536`, the query-count inequalities and both final obstruction constants. The universal entropy/Jensen proof, logarithm bounds and algebra above are independent analytic checks. No numerical entropy grid is substituted for those proofs. A further exact check verifies the cleared-denominator type-class inequality on2144 pairs (t,k), and exhausts all256 ordered two-center codebooks in four bits: the average uncovered fraction at radius1 is exactly121/256. The mode and covering arguments above prove the general statements; these finite counts are independent checks of the identities, not their justification.

This remains a scoped U2 result. An index-dependent coordinate extractor need not have a reply mapping independent of the planted index, so (E) cannot simply be applied to it. Such a coordinate strategy remains the unclosed escape route in S1/S1a.
