---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":20,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2023/754.pdf","page":22,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":18,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# A reply-budget barrier for full-vector black-box extraction

The same compression/minimax argument can be applied to an extractor's entire oracle-reply string. It then gives an unconditional limitation on small-query batch extractors, rather than an OWF implication. This does not refute S1: polynomially many queries can exceed this bound.

Let `S=R∨R`. Consider a batch argument for `S^{∧t}`, with polynomial `t=t(n)`, a uniform verifier, a polynomial-size honest prover, maximum total honest-prover communication `C_B(n,t)` bits, negligible completeness and knowledge-extraction failure `α_B,μ_B`, and a strict polynomial-time black-box full-vector extractor with threshold `η_B`, a noticeable completeness/knowledge gap, and at most `q_B(n,t)` queries. Neither constant rounds nor weak non-adaptivity is assumed. The extractor is the one in AMPS Definition 2.8 and must work for every non-uniform PPT batch prover.

For `C=C_B≥1` and `q=q_B`, define the integer reply budget

`L(n,t)=q [C+⌈log₂(C+1)⌉+1] ≤ 3qC`.          (B)

If, at every sufficiently large admissible input length,

`L(n,t)/t ≤ 1/(8 ln(2))`,                (R)

then `L(R)∈P/poly`. If (R) holds at infinitely many admissible lengths, the same proof gives `L(R)∈ioP/poly`. In the latter statement, lengths must be those of balanced OR encodings of pairs of original R-inputs of a common length. Thus, if original inputs have length `N` and their balanced encoding has length `n=h(N)=O(N)`, the infinitely-many condition is on infinitely many `N`, evaluated at `h(N)`. Empty or malformed encoding lengths alone give no circuit consequence.

Consequently, under `L(R)∉ioP/poly`, every such extractor satisfies, at all sufficiently large balanced OR lengths,

`q_B(n,t) C_B(n,t) / t > 1/(24 ln(2))`.   (LB)

The constant is deliberately conservative. The assertion is about black-box oracle-query complexity for extracting the entire witness vector. It is not a lower bound for every extractor of a single embedded coordinate.

## 1. Normalize the prover on off-protocol queries

The original honest prover may have a small communication bound only against its honest verifier. Replace it, for purposes of this proof, by a PPT prover `P_cap` that maintains the original prover state and a count of sent bits. It behaves as the original prover until a next message would make the cumulative count exceed `C`; it then returns a fixed failure symbol and stays in an abort state. On accepted honest executions the cap does not activate, so honest acceptance remains at least `1−α_B` for every valid vector. The given extractor still applies, because knowledge soundness quantifies over all PPT provers. No extractor implementation is changed.

Each oracle reply can be encoded by a flag distinguishing the failure symbol from a bitstring, its bitstring length in `⌈log₂(C+1)⌉` bits, and a `C`-bit padded payload. The total encoded length is `C+⌈log₂(C+1)⌉+1`. Invalid-prefix oracle replies use the same failure encoding. Pad after early extractor termination to exactly `q` blocks. This encoding is injective on replies, so replay of a fixed extractor coin string and the block list determines its queries and its final output. For integer `C≥1`, `⌈log₂(C+1)⌉≤C`, giving (B). All computations and the oracle-state list simulation are strict polynomial time.

If `C=0`, use the prover that always sends empty messages. Every accepted original honest transcript has only those messages, so this prover has acceptance at least `1−α_B` on every valid vector. The extractor can then be simulated without witnesses. Applying it to a batch of copies of `x∨x` gives a witness-search algorithm for R at that length. The same circuit consequence follows. Thus zero-communication lengths are a separate trivial case, not an exception to the obstruction.

## 2. A virtual compressed batch protocol for the extractor's replies

Define a virtual two-message batch protocol. Its verifier sends a uniform coin string `r` for `E_B`. Its honest prover, given `(Y,W)∈S^{∧t}`, simulates `E_B(Y;r)` with the exact AMPS black-box oracle for `P_cap(Y,W)`, including fresh coins and stored states. It sends the encoded reply vector of length `L`. Its verifier may accept unconditionally. This virtual object is used only as a sampler; its ordinary soundness is not asserted or needed.

The [BKPRV24 compression/minimax proof, pp. 20-23](https://opencryptology.org/2023/754.pdf#page=20) applies to this virtual batch protocol. In particular, its sparse game argument does not require soundness. For every `τ>0` with polynomially bounded reciprocal, it supplies a polynomial-size non-uniform header distribution `D` supported on valid auxiliary instance/witness vectors. Inserting any target witness `w₀` or `w₁` into the sampled coordinate gives virtual views at statistical distance at most

`Δ_E = √(2 ln(2) L/t)+τ`.                    (V)

The view includes the header, the sampled coordinate, extractor coins and all reply blocks. The extractor can adapt arbitrarily: fixing its coins makes every later query a deterministic function of its input and preceding replies. These verifier queries add no missing output entropy to the encoded reply string. Thus adaptivity creates no gap in applying the randomized-mapping compression lemma.

This is only a use of the known BKPRV24 compression/minimax mechanism on a different efficient mapping. It is not a claim that the virtual verifier is a sound argument or that its prover is uniform.

## 3. Instantiate the actual header protocol with this D

Now instantiate the actual Figure 3.1 protocol using `P_cap`, the original batch verifier and this `D`. The real verifier never runs the virtual protocol. Use one extraction attempt, `s=1`, and `θ=7/8` in [the header extraction lemma](header-extraction.md). An ignored nonce can be retained, but there is no collision event with one attempt. Its parameters are

`η_H=η_B+(7/8)(1−η_B)=1−(1−η_B)/8`,

`μ_H=1/8+(7/8)μ_B`,

`q_H=q_B+1`.

Outer acceptance above `η_H` gives good residual-state mass at least `7/8`; this is exactly the acceptance-averaging argument from that lemma. These statements require no weak non-adaptivity.

Conditional on the sampled header and nonce, the base residual honest prover is exactly `P_cap(Y,W)` from the virtual experiment. Its encoded replies and extractor coins therefore have the distribution bounded in (V). The base extractor's returned vector, its membership check and projection to the embedded coordinate are deterministic post-processing of that view. Hence

`SD(E_H^{P_D(x,w₀)}(x), E_H^{P_D(x,w₁)}(x)) ≤ Δ_E`.    (E)

Here `P_D` is the actual non-uniform honest header prover. The extractor never receives or reads `D` as advice.

## 4. Constant arithmetic and circuit consequence

Take `τ=1/16`. Under (R),

`√(2 ln(2) L/t) ≤ √(2/8)=1/2`,

so `Δ_E≤9/16`. The base gap is noticeable and `α_B` is negligible, so eventually `α_B<(1−η_B)/8` and honest acceptance exceeds `η_H`. In the default case `η_B≤1/2`, one may use the fixed threshold `η_H=15/16` and `α_B≤1/32`. Also eventually `μ_B≤1/32`, so

`μ_H≤1/8+7/256=39/256`,

`2μ_H+Δ_E ≤ 39/128+72/128=111/128 < 112/128=7/8`.

Apply [AMPS Lemma 3.1, PDF p. 18](https://opencryptology.org/2026/682.pdf#page=18), with constant inverse-polynomial margin `ε=1/8`. Its proof uses only the honest prover's polynomial circuit size; the finite advice `D_n` can be hardcoded into its deciding circuit. It gives `L(R)∈P/poly` if (R) holds at every sufficiently large balanced length. That proof is pointwise in input length, so infinitely many such lengths suffice for `L(R)∈ioP/poly`.

Taking the contrapositive and using `L≤3q_B C_B` proves (LB). Notice the direction: `3q_B C_B/t≤1/(8ln(2))` would imply (R); therefore (R)'s eventual failure implies (LB). A lower bound on this product is not a lower bound on actual WI of the standard transformed protocol.

## 5. Consequence for the earlier low-query class

Suppose `C_B≤A n^c t^{1−γ}` and `q_B+1≤B n^a t^b`, with `γ>b`. Take a fixed polynomial power-of-two batch size at least `n^T` for

`T≥(a+c+1)/(γ−b)`.

Then

`L/t ≤ 3AB n^{a+c}t^{b−γ} ≤ 3AB/n`,

so (R) holds eventually. Such a quantitative class, if available for `S=R∨R`, already puts `L(R)` in `P/poly`. In particular, the earlier sufficient condition `γ>4b+12e` is inside this obstruction. Its formal parameter construction remains correct, but under the original question’s hard-language premise that class is empty. It must not be advertised as a plausible positive instantiation of S1.

The direct unique-SNARG partial does not assume `q_B C_B=o(t)` and is unaffected by this product barrier. It still has its separate query-distribution restrictions.

## Verification and limit

The [exact arithmetic artifact](../artifacts/check.py), with [its constants](../artifacts/constants.json), checks the cancellations `2/8=(1/2)²`, `1/2+1/16=9/16`, `2·(1/8+7/256)+9/16=111/128<7/8`, and the factor `3·8=24`. The independent check is the displayed algebra. The compression, oracle simulation and circuit reduction are mathematical arguments above, not machine-verified claims.

This does not settle S1 or S1a. The unrestricted hypothesis allows `q_B C_B=Ω(t)`. Nor does (LB) prove that all derived coordinate extractors have `q_H=Ω(t/C_B)`, or that actual WI is at least the published square-root upper estimate. Those stronger claims are not made.

The exact shared-checker stdout is archived in [check-output.txt](../artifacts/check-output.txt).

## 6. A stronger constant used by the actual-distance obstruction

The conservative constant in (LB) can be increased without changing the argument. Set

`c₁=961/(6144 ln(2))`.

If `q_B C_B/t≤c₁`, then the same reply encoding has

`L/t≤3c₁=961/(2048 ln(2))`.

Use `θ=255/256`, one header extraction attempt, and sparse slack `τ=1/256`. The virtual extractor-view distance is at most

`Δ_E≤31/32+1/256=249/256`.

Eventually `μ_B≤1/4096`, so

`μ_H≤1/256+(255/256)(1/4096)=4351/1048576`,

`2μ_H+Δ_E≤514303/524288<63/64`.

The honest acceptance clears `η_H=1−(1−η_B)/256`, since the base gap is noticeable and α_B is negligible. Apply the same pointwise circuit reduction with `ε=1/64`. Thus under `L(R)∉ioP/poly`, eventually

`q_B C_B/t>c₁=961/(6144 ln(2))`.                 (LB+)

This strengthens (LB); all earlier uses of its smaller constant remain valid. It does not require a non-adaptive extractor. The [masked-majority obstruction](masked-majority-obstruction.md) combines (LB+) with an actual, rather than certified-upper, privacy lower bound for an explicit protocol augmentation. It still does not rule out a different derived coordinate extractor.


## 7. Optimal fixed-width encoding of individual replies

The length field in (B) is unnecessary. There are exactly `1+sum_{l=0}^C 2^l=2^{C+1}` possible replies, counting the failure symbol. Encode failure by integer 0 and a bitstring m by the integer whose binary spelling is `1||m`, padded on the left to C+1 bits. Empty m maps to 1. The highest set bit recovers |m| and the remaining bits recover m. This is a bijection onto all C+1-bit words, so it is optimal for this single-reply alphabet. It does not claim optimal compression of the whole correlated reply sequence.

The virtual sampler can therefore use the sharper budget

`L*=q_B(C_B+1)`,

without changing its oracle simulation, post-processing or strict running time. Let `r=r(n)∈(0,1)` be a fixed inverse-polynomial function (constants are allowed). If at infinitely many balanced lengths

`L*/t≤(1−r)^2/(2ln(2))`,

choose `θ=1−r/8`, `τ=r/8`. Eventually `μ_B≤r/8`, giving

`μ_H≤r/8+(1−r/8)μ_B≤r/4`,

`Δ_E≤1−r+r/8=1−7r/8`,

`2μ_H+Δ_E≤1−3r/8<1−r/4`.

The honest acceptance clears `η_H=1−r(1−η_B)/8`, since `α_B` is negligible and the original gap is noticeable. Sparse advice and running time remain polynomial because `1/r` is polynomial. The same pointwise AMPS Lemma 3.1 reduction, now with margin `r/4`, gives `L(R)∈ioP/poly`. If the condition holds eventually it gives P/poly. Thus under the hard-language premise, for every such r, eventually

`q_B(C_B+1)/t>(1−r)^2/(2ln(2))`.               (LB*)

For the explicit constant `r=1/256`, write `λ*=(255/256)^2/(2ln(2))`. Since C_B≥1 implies C_B+1≤2C_B, this also gives `q_B C_B/t>(255/256)^2/(4ln(2))`, improving the older conservative constants. The stronger form (LB*) can be used directly when a protocol's total length is known.

The [checker](../artifacts/check.py), [input](../artifacts/constants.json) and [stdout](../artifacts/check-output.txt) include OPTIMAL_REPLY_ENCODING_CHECK. Exhaustive alphabet enumeration for C=0,…,9 checks the implementation formula; the cardinality/bijection proof above covers every C. Exact rational bounds check the displayed margins. No new assumption or improvement to the generic coordinate-extraction problem is claimed.


The later [entropy-rate refinement](entropy-reply-budget.md) strengthens (LB*) to `q_B(C_B+1)/t>1−ε` eventually for every fixed inverse-polynomial ε∈(0,1), under the same hard-language premise. It replaces the Pinsker step by the exact binary-entropy relation; the capped sampler, oracle replay and pointwise circuit argument remain unchanged. All conservative constants on this page remain valid.
