---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":25,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/003.pdf","page":12,"sha256":"8e20a8aed341ef3f77f3e2af4ef54f41127cecc8f3684a5fa8657636b7da704a"},{"url":"https://opencryptology.org/2026/682.pdf","page":35,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# Direct non-interactive composition with adaptive indexed extraction

This proves S1a for the stronger indexed-trapdoor model with **adaptive** extraction of a requested coordinate. It improves the k=2 header composition to k=1 in this class. It does not derive this structure from arbitrary fixed-input black-box knowledge soundness, and does not settle unrestricted S1.

## Exact extra hypotheses

Let `S=R∨R`. The input is a non-interactive batch argument `(G,P_B,V_B)` for `S^{∧t}` with a uniform verifier, polynomial-size honest prover, negligible honest completeness error `α_B`, and a public proof-length bound

`C_B(n,t)≤A n^c t^{1−γ}`, `γ>0`.

Assume indexed key generation `XGen(n,t,j)→(crs,td)` and a strict polynomial-time routine `Ext(td,j,crs,Y,π)` such that:

1. For efficient non-uniform tests, replacing `crs←G(n,t)` by the key component of `XGen(n,t,j)` changes an event probability by at most `ν(n,t)`.
2. For every non-uniform PPT adversary given that indexed key and j, which may choose the entire batch vector Y and π **after seeing the key**, the joint probability that `V_B(crs,Y,π)=1` and `Ext` fails to output a valid witness for `Y_j` is at most `κ(n,t)`.

Both errors are negligible for every fixed polynomial batch size, with the usual per-adversary eventual security convention. Quantitative envelopes retain their actual errors; they are not set to zero. Use fixed-length batch syntax and reject oversized proofs, so the extractor needs read only the declared proof/header bound plus one symbol before treating a reply as invalid.

These are single-proof, adaptive, indexed-trapdoor guarantees. The specified fixed-input oracle extractor is an additional input requirement of S1 but does not imply them. Conversely these guarantees supply that input oracle-knowledge property by the q_B=nt construction already proved in the coordinate page.

## Protocol and the BKPRV24 mode check

Use `TGen_BK=XGen` in the [Figure 3.2 protocol, PDF p. 25](https://opencryptology.org/2023/754.pdf#page=25). Its two setup modes are exactly

`SHGen: j,j′←[t] independently; (crs,td)←XGen(n,t,j′); output (j,crs)`,

`ASGen: j←[t]; (crs,td)←XGen(n,t,j); output (j,crs)`.

The constructed argument uses **ASGen** as its honest verifier, discarding td. On target x and witness w, the honest prover samples `(X,W)` from the sparse-minimax distribution D_n, replaces the j-th component by `(x,w)`, and sends `(X,π)` where π is the input batch proof. The verifier replaces X_j by x and applies V_B.

The adaptive indexed failure guarantee implies BKPRV24's somewhere computational soundness: if the chosen Y_j is false, any purported extracted witness is invalid. CRS indistinguishability is exactly the extra setup hypothesis. Thus the source theorem's hypotheses match without assuming ordinary adaptive soundness under G. In particular, one must **not** infer ordinary adaptive input soundness under G by testing whether a chosen batch is false; that predicate need not be efficient. The adaptively-sound mode instead uses the indexed key at the forced target coordinate, as the source specifies.

Derived AS-mode ordinary soundness is at most κ, since for a false target any accepted proof gives the indexed accepted-but-invalid event. This argument also covers a target chosen after the CRS, using the adaptive indexed security hypothesis. Completeness is bounded by `α≤α_B+ν_C`, where ν_C is the G-to-indexed difference for the efficient honest-prover/verification test. The honest auxiliary vector is sampled independently of the key, conditional on j. For the DMP source's perfect completeness at every indexed key distribution, α=0 exactly.

In SH mode j is independent of the key. [BKPRV24 Lemma 3.15, PDF p. 26](https://opencryptology.org/2023/754.pdf#page=26) gives the statistical privacy certificate

`Δ_SH≤√(2ln(2) C_B/t)+τ`.

For a fixed efficient transcript distinguisher, AS-versus-SH key replacement changes either witness experiment by at most 2ν, through the common G distribution. Hence the AS-mode honest-CWI advantage is bounded by

`√(2ln(2) C_B/t)+τ+4ν`.

Here ν denotes the relevant fixed test's negligible setup error; it may depend on that test as in the source. The final inverse-polynomial δ below absorbs this negligible term separately for every efficient test, rather than asserting an unjustified universal finite-length negligible envelope. No computational-to-statistical or OWF-based upgrade is used.

Sparse advice remains non-uniform and polynomial in n. Its support is chosen a power of two as in the earlier bounded-coin minimax argument. The advice-carrying extension of AMPS Theorem 7.2 is needed and already proved separately.

## A strict, fully non-adaptive knowledge extractor

On the fixed target x, pre-sample n triples

`j_r←[t]`, `(crs_r,td_r)←XGen(n,t,j_r)`.

Every oracle query is an empty-prefix query with verifier message `(j_r,crs_r)`. On a well-formed reply `(X_r,π_r)`, set `Y_r=X_r|_{j_r←x}`, run Ext on that vector/proof, and validate its answer for x. The extractor returns a valid answer if any trial produces one, and otherwise fails. It runs all n trials before choosing an output; no query depends on another answer.

These query keys have exactly the honest AS-mode distribution. If the adversary’s honest acceptance exceeds 1/2, the adaptive joint failure bound loses at most κ even though X_r was chosen after the key. Thus each independent trial succeeds with probability greater than

`1/2−κ`.

Let `h=1/2+κ`. Then

`η=1/2`, `μ≤min(1,h^n)`, `q=n`, `k=1`.

Equivalently, eventually `κ≤1/8`, so the declared failure bound can be `μ=(5/8)^n` independently of the individual negligible error envelopes. All oracle calls use AMPS's fresh-root-coin semantics, and the query list is fixed before seeing replies. The extractor is strict polynomial time, black-box, and fully non-adaptive, hence weakly non-adaptive. This uses the adaptive indexed guarantee exactly where the general fixed-input header analysis failed.

## Both numerical inequalities

Set

`T=max(1,ceil((c+8)/γ))`, `U=A n^c t^{−γ}`, `τ=√U`,

`δ=4√U`, `ε=1/8`, `Q=48`.

The derived parameters are explicitly

`(α,η,μ,q,k,δ)=(α_B+ν_C,1/2,(5/8)^n,n,1,4√U)`

eventually, or use the preceding retained-error bound `min(1,h^n)` before the eventual simplification. Since `√(2ln(2))+1<3`, each fixed efficient privacy test has advantage strictly below `3√U+4ν`. The setup error is negligible and √U is inverse polynomial, so eventually `4ν≤√U`, giving the declared δ=4√U. This is a conservative, not favorable, rounding of the retained-error bound.

Eventually `α_B+ν_C≤1/16`, giving

`α+η+12k/Q≤1/16+1/2+1/4=13/16<7/8=1−ε`.

Eventually `μ≤1/32`. The second term is

`80qkQ²√δ≤368640 A^{1/4} n^{1+c/4}t^{−γ/4}`

`≤M_NI/n`, `M_NI=368640 A^{1/4}`.

The final exponent follows from `T≥(c+8)/γ`. Hence eventually, including `n>2M_NI`,

`2μ+80qkQ²√δ<1/16+1/2=9/16<7/8=1−ε`.

These are exactly [AMPS Theorem 7.2's inequalities, PDF p. 35](https://opencryptology.org/2026/682.pdf#page=35). Under `L(R)∉ioP/poly`, its conclusion is AI-OWFs, for this restricted class. Theorem 7.1's full-CWI premise is neither needed nor asserted. The output proof includes the whole auxiliary header, so the derived protocol is non-interactive in the CRS model but need not itself remain succinct.

## Published source construction

[Döttling–Malavolta–Paneth 2026/003 Definition 6, PDF pp. 11-12](https://opencryptology.org/2026/003.pdf#page=12) fits the hypotheses with `G=Gen(1^n,1)`, `XGen_j=Gen(1^n,j)`, and its Extract routine. The somewhere-extraction adversary explicitly chooses `(M,1^{T_M},t,π)` after receiving the indexed key. Its bit-guessing index advantage ν_idx gives the G-comparison bound `ν=2ν_idx`; its somewhere-extraction error is κ. Thus the extraction bound is `h=1/2+κ`, eventually at most 5/8. A direct AS-to-SH pair comparison improves the retained privacy error to `3√U+4ν_idx`; the declared δ=4√U still follows eventually. Rate-one proof length gives `γ=1`, `α=0`, and `T=max(1,ceil(c+8))`; the first inequality's actual left side is 3/4 rather than the generic bound 13/16.

The source construction assumes LWE, so this is again a composition check under an existing cryptographic hypothesis, not a new OWF necessity theorem. It improves the round count of the earlier construction check without weakening any source guarantee. BKPRV24 Appendix B also states hardness consequences for a stronger extraction model, but its displayed sketch invokes an OWF rather than proving the OWF-necessity step. This composition does not rely on that assertion; see the [source-necessity audit](../review/necessity-audit.md).

The masked-majority augmentation preserves this non-interactive indexed structure: Ext ignores the appended leak and the extra public mask, while the security tests include that mask. Therefore an actual privacy floor is compatible with this positive one-pair composition. The earlier obstruction only ruled out inherited full-vector extraction, not this local extractor.

## Verification

The [program](../artifacts/check.py), [input](../artifacts/constants.json), and [exact stdout](../artifacts/check-output.txt) verify the rational first-inequality constants and the integer factor `2·80·48²=368640`. Independently, `12/48=1/4`, and the exponent is `1+c/4−(c+8)/4=−1`. The security reduction and oracle semantics are established in the proof above, not claimed mechanically verified by arithmetic tests.


## One-query refinement when constant output failure suffices

The [one-query refinement](constant-indexed-budget.md) uses the same adaptive indexed interface and actual AS-mode protocol, but sets η=3/4 and retains constant μ≤1/4+κ. It has k=1,q=1,δ=2^-42 whenever C_B/t≤2^-90 eventually. WithQ=96,ε=1/32 the exact left sides are≤15/16 and≤117/128, against31/32. The n-query version above remains the negligible-output-failure variant. Neither interface follows from a generic full-vector E_B.
