---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":19,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2023/754.pdf","page":68,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":35,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# Restricted composition with efficient extraction of one coordinate

This proves S1a for an additional extractor restriction. This range is not excluded by the reply-budget barrier that rules out the earlier full-vector low-query condition: the small query bound here is for extracting a requested coordinate, not the whole vector. It is not obtained from an arbitrary full-vector black-box extractor.

Let `S=R∨R`. The input BARG for `S^{∧t}` has the specified full-vector black-box strict-time knowledge extractor, a uniform verifier, a polynomial-size honest prover, negligible completeness error `α_B`, threshold `η_B≤1/2`, and negligible extraction failure `μ_B`. In addition, assume a uniform strict-time black-box oracle machine `E_C(Y,j)` with the following property for every vector `Y`, index `j∈[t]`, and non-uniform PPT prover `P*`:

`Pr[Out(P*,V_B(Y))=1]>η_B`

`⇒ Pr[(Y_j,E_C^{P*}(Y,j))∈S]≥1−μ_B`.

Thus this extra routine has the same threshold and at most the declared failure of the input full-vector extractor, but need return only one coordinate witness. Denote its query bound by `q_C(n,t)`. Require its branch-local weakly non-adaptive rewind indices to depend only on `(n,t)` and pre-sampled coins, not on the values of `Y` or the requested index `j`. Its fixed response circuits may depend on `Y,j`; their actual replies use only their selected branch prefixes. Query bounds and padding are uniform over all `Y,j` of the given lengths.

Suppose, for positive constants and fixed nonnegative rational exponents,

`C_B≤A n^c t^{1−γ}`, `q_C+1≤B n^a t^b`, `d_B+1≤D n^d t^e`,

`γ>4b+12e`.

The input full-vector query bound `q_B` is unrestricted polynomial and is not substituted for `q_C`. These hypotheses state an extra extraction capability, not an OWF assumption.

## Knowledge-preserving header construction

Use the original [BKPRV24 Figure 3.1, PDF p. 19](https://opencryptology.org/2023/754.pdf#page=19), with the ignored verifier nonce from [the header lemma](header-extraction.md). The malicious prover supplies `H=(x₁,…,x_t,j)`; the actual batch input `Y` replaces coordinate `j` by the target statement `x`. The extractor samples a header, runs `E_C(Y,j)` on the residual prover, validates the returned witness for `x`, and repeats for a fixed number of attempts.

The proof is the same acceptance averaging and fixed-residual-state oracle translation as in the header lemma. For each good residual state, `j` is a fixed index and the extra coordinate guarantee applies. The extractor does not need the other witnesses, the honest-prover advice, or the prover's state. This gives exactly

`η=η_B+θ(1−η_B)`,

`μ≤[1−θ(1−μ_B)]^s+binom(s,2)2^{−ℓ}`,

`q=s(q_C+1)`, `k=d_B+1`, `α=α_B`.

Weak non-adaptivity follows because the indices are fixed before the header arrives. At a mapped base query, its selected outer prefix contains both `Y` and `j`; the response circuit recovers them and computes the prescribed coordinate-extractor circuit. It consults no other branch's replies. The nonce-collision coupling and strict-time proof are unchanged. This explicitly states the only change from full-vector extraction: validation of one witness replaces validation and projection of a full vector.

## Parameters and both Theorem 7.2 inequalities

Set

`β=γ/4−b−3e>0`,

`T=max(1,ceil((a+3d+c/4+1)/β))`,

`t=2^{ceil(log₂(n^T))}`, `U=A n^c t^{−γ}`, `τ=√U`.

Use the sparse-minimax advice with this accuracy. Its support can be chosen a power of two and sampled with bounded coins, as proved in the formal low-query page. It has polynomial size. The honest prover is non-uniform; the [advice extension of AMPS Theorem 7.2](nonuniform-prover.md) applies.

Choose `s=8`, `ℓ=n+12`, and the fixed threshold `η=3/4`. The exact output parameters are

`(α,η,μ,q,k,δ)`

`=(α_B,3/4,[(1+μ_B)/2]^8+28·2^{−(n+12)},8(q_C+1),d_B+1,3√U)`.

All base parameters are evaluated at `(n,t(n))`. Ordinary soundness and completeness are preserved by the header construction. Honest statistical transcript distance is at most

`√(2ln(2) C_B/t)+τ ≤(√(2ln(2))+1)√U<δ`.

The privacy bound is honest-verifier CWI; full CWI is not asserted. Take `ε=1/8` and `Q=384k`. Eventually `α_B≤1/16`, `μ_B≤1/4`, and `μ<1/32`, so

`α+η+12k/Q ≤1/16+3/4+1/32=27/32<7/8=1−ε`.

The second WI term satisfies

`80qkQ²√δ`

`≤640·384²√3·B D³ A^{1/4} n^{a+3d+c/4}t^{b+3e−γ/4}`

`≤M/n`, `M=640·384²√3·B D³ A^{1/4}`.

The last step uses `t≥n^T` only after its exponent is negative. Therefore, eventually

`2μ+80qkQ²√δ<1/16+1/2=9/16<7/8=1−ε`.

These are exactly [AMPS Theorem 7.2's inequalities, PDF p. 35](https://opencryptology.org/2026/682.pdf#page=35). This proves the restricted S1a statement and gives AI-OWFs under `L(R)∉ioP/poly`. Theorem 7.1 is not needed and its full-CWI premise is not supplied.

## Non-interactive specialization

For a CRS/proof input, `d_B=1` and the derived protocol has `k=2`. Suppose `E_C` has a fully non-adaptive CRS-query sequence for each `(Y,j)`. All its base rewind indices are 0, so the required index restriction holds even though the CRS messages depend on `Y,j`. Then one may use `D=2,d=e=0`, and the condition becomes `γ>4b`.

In particular, if `q_C≤n` uniformly in polynomial batch size, take `B=2,a=1,b=0`. Every power-saving compression `γ>0` then qualifies, with

`T=max(1,ceil((c+8)/γ))`, `Q=768`,

`q=8(q_C+1)≤8(n+1)`, `k=2`,

`M=1509949440√3 A^{1/4}`.

The same `27/32` and `1/16+M/n` bounds verify the two inequalities. This is the interactive header construction, not the after-CRS Figure 3.2 dual-mode protocol.

## A model-level subclass: trapdoor extraction of a specified coordinate

Here is a sufficient input structure for the non-interactive specialization, with its security quantities retained explicitly. It is stronger than arbitrary full-vector oracle extraction.

Use the syntax of [BKPRV24 Definitions 2.23-2.25 and B.3](https://opencryptology.org/2023/754.pdf#page=68): an honest `Gen`, an indexed `TGen(n,t,j)` producing `(crs,td)`, and a PPT trapdoor routine `Ext(td,j,crs,Y,π)` for the witness at position `j`. Let `ν_B(n,t)` bound the acceptance-probability difference between honest and indexed CRS generation for the relevant non-uniform efficient prover/verification test, uniformly over fixed `Y,j`. Let `κ_B(n,t)` bound the probability that an indexed-CRS proof accepts but the trapdoor routine fails to return a valid witness at `j`. Assume these are negligible for every fixed polynomial batch size, with the same asymptotic non-uniform security convention as the source. These are explicit quantitative envelopes for the two source guarantees; the proof does not replace them by zero.

Use a fixed proof syntax with a public maximum proof length. The verifier rejects oversized or malformed proofs, and the extractor reads at most that bound plus one symbol before rejecting an oversized reply. Run `Ext` with its fixed polynomial budget on the bounded input. These conventions preserve honest completeness and make the constructed oracle extractor strict polynomial time even against provers sending long replies. The acceptance-test bound `ν_B` refers to this capped verifier.

Write `h_B=1/2+ν_B+κ_B`. On fixed `Y,j`, pre-sample `n` independent indexed CRS/trapdoor pairs and query the prover once at each CRS. Run `Ext` and validate its output. The entire query list is fixed from `Y,j` and the extractor's coins. If the prover's honest-CRS acceptance probability exceeds `1/2`, each trial returns a valid coordinate witness with probability greater than

`1/2−ν_B−κ_B=1−h_B`.

The AMPS oracle uses fresh coins at every empty-prefix query, so trials are independent. Consequently

`q_C=n`, `μ_C≤min(1,h_B^n)`.

A full-vector extractor runs these blocks for every coordinate, all as empty-prefix queries. It has

`η_B=1/2`, `q_B=nt`, `μ_B≤min(1,t h_B^n)`.

For fixed polynomial `t`, `ν_B+κ_B` is negligible, so this `μ_B` is negligible; `μ_C≤t h_B^n`. All algorithms are strict polynomial time and black-box in the prover. For a fixed false batch, choose any false coordinate; the same two guarantees give ordinary soundness at most `ν_B+κ_B`. Honest completeness is the input's honest-CRS completeness. Thus this structure supplies the full-vector input knowledge property and the extra coordinate routine in the interactive CRS-sending model used here.

With the power-saving compression bound and negligible honest completeness error, the preceding `q_C=n` substitution proves S1a for this subclass. This is a verification of an abstract source-defined model, not a claimed verification of every concrete seBARG implementation. In particular, a scheme must supply the stated quantitative envelopes and strict-time routines before this corollary is applied.

BKPRV24 Appendix B states an OWF consequence for its somewhere-extraction notion, while its displayed PIR sketch invokes an OWF and does not prove that necessity step. We neither rely on this source assertion nor identify its model with generic oracle extraction. The claim here is the explicit header/WI-of-knowledge composition and parameter check; see the [source-necessity audit](../review/necessity-audit.md).

## Why this evades the reply-budget obstruction, and what remains assumed

The [reply-budget lower bound](reply-budget-barrier.md) concerns full-vector extraction `q_B C_B`. It does not bound `q_C C_B`: the coordinate extractor receives the requested position `j`, which is correlated with the embedded target position. Its virtual reply mapping therefore depends on the position being averaged in the compression lemma. Treating that position-dependent mapping as independent of the sampled position would be invalid.

For example, an input extractor may consist of separate extraction blocks for the coordinates. Its full count can grow as `t q_C` while the derived extractor runs only the requested block. This is a structural restriction on the input extractor, not a decomposition theorem for all full extractors.

There is no generic query-count amortization from full output to one coordinate. An elementary oracle example shows why: let a degree-`<t` polynomial over a field with at least `t` nonzero elements be hidden, and allow evaluation only at nonzero field points. After fewer than `t` adaptive evaluations at distinct points `a_i`, adding any multiple of `∏(z−a_i)` preserves all replies but changes the constant coefficient, since `∏a_i≠0`. Thus one coordinate can need as many queries as recovering the whole coefficient vector. This is an abstract oracle example, not a BARG impossibility or a refutation of S1.

[BKPRV24 Appendix B, PDF pp. 67-68](https://opencryptology.org/2023/754.pdf#page=68) studies a different, trapdoor, single-proof somewhere-extraction notion and states an OWF consequence for it. The displayed sketch’s OWF-necessity step is not established there, and this theorem does not rely on it or identify that notion with the specified oracle extractor. The source-defined construction in Döttling–Malavolta–Paneth 2026/003 is matched against these hypotheses in [the separate construction check](dmp-instantiation.md), under its existing LWE assumption; no implementation is audited. The unrestricted S1 premise does not supply these routines or their query bound.

The [shared checker](../artifacts/check.py), [input](../artifacts/constants.json), and [exact stdout](../artifacts/check-output.txt) verify the numerical and exponent arithmetic. The independent calculation is the displayed `q_C k³(C_B/t)^{1/4}` exponent, `b+3e−γ/4`; replacing `q_C` by the full `q_B` would return to the excluded earlier range.

## Stronger adaptive indexed specialization

If the indexed accepted-proof guarantee also holds when the batch vector is chosen after the CRS, the [direct non-interactive theorem](ni-coordinate-composition.md) applies Figure 3.2 in AS mode and achieves k=1,q=n, rather than the k=2 header construction here. This is a separate stronger hypothesis, verified for DMP 2026/003 at the source-module level. The general fixed-input oracle premise is still insufficient for that step.
