---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":19,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":15,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# Knowledge extraction after a prover-chosen batch header

Let `S` be an NP relation. A batch protocol on `t=t(n)` statements of length `n` has completeness error `α_B(n,t)` and black-box strict-time `(η_B(n,t),μ_B(n,t))` knowledge soundness for the full vector relation `S^{∧t}`. Write `q_B(n,t)` for a uniform upper bound on its extractor queries and `d_B(n,t)` for its number of verifier/prover message pairs. Parameters here are evaluated on the encoded batch input. Equivalently, `η_B(n,t)` abbreviates the original extractor's threshold at that batch-input length. Fix a canonical encoding whose length is the same for every length-`n` vector of `t` statements.

Apply [BKPRV24 Figure 3.1, p. 19](https://opencryptology.org/2023/754.pdf#page=19). Normalize its initial prover message as follows. The verifier first sends a uniform nonce `u∈{0,1}^ℓ`; the honest prover ignores it and sends the original header `H=(x₁,…,x_t,j)`. The batch input is `Y= (x₁,…,x_{j−1},x,x_{j+1},…,x_t)`. Then the original batch protocol is run with fresh honest-verifier randomness. Invalid headers are rejected. The verifier accepts exactly when the original batch verifier accepts.

For any integer `s≥1` and `0<θ<1`, this protocol has knowledge parameters

`η = η_B + θ(1−η_B)`,

`μ ≤ [1−θ(1−μ_B)]^s + binom(s,2)2^{−ℓ}`,

`q ≤ s(q_B+1)`, `k=d_B+1`, `α=α_B`.

The extractor is black-box and strict polynomial time when `s,t,ℓ` are polynomially bounded. This assertion does not require a non-adaptive base extractor. The nonce is a protocol normalization used to distinguish the states stored after different outer sampling attempts; it leaves honest-verifier privacy and the number of verifier/prover pairs unchanged.

## Construction

The extractor performs `s` attempts. An attempt makes one root query with an independently sampled uniform nonce, obtaining the header and installing the prover state after that header. If two sampled nonces coincide, the extractor may declare failure. For a well-formed header, it runs the base extractor on `Y`. A base query `(tr_B,a)` is relayed as an outer query with prefix `(u,H,tr_B)` and message `a`. The simulation strips `(u,H)` from the replies' transcript bookkeeping. It therefore gives the base extractor exactly black-box access to the residual prover after this sampled header. No private state is read.

If the base extractor outputs a valid full witness vector, return its `j`-th coordinate. Check membership in `S` before returning. Malformed headers and failed extraction attempts yield no output, and the extractor eventually returns `⊥` if all attempts fail. To realize a fixed query count, run all attempts and use the first valid output at the end; dummy calls after a base extractor halts do not affect the retained output.

## Success proof

Fix a common input `x` and any non-uniform PPT outer prover. In a fresh honest execution, let `Z` denote the nonce, header and private prover state after the header. The extractor does not observe the private part of `Z`; it is included only for the analysis. Let `p_z` be the residual acceptance probability of the honest batch verifier. Set it to 0 for malformed headers. Let `p=E_Z[p_Z]` and `G={z:p_z>η_B}`. Since `p_z≤1` on `G` and `p_z≤η_B` outside it,

`p ≤ Pr[G] + (1−Pr[G])η_B`.

Thus `p>η_B+θ(1−η_B)` implies `Pr[G]>θ`.

For each fixed good state `z`, the residual prover is a valid non-uniform polynomial-time batch prover. Its fixed header, original input and private state can be hardcoded as polynomial-size advice. This use of non-uniformity is legitimate even when the conditioning event has tiny probability: no efficient conditional sampler is needed. The base extractor therefore outputs a full valid vector with probability at least `1−μ_B` from that state. Consequently each fresh attempt succeeds with probability at least `θ(1−μ_B)` in the ideal experiment with independently labeled root states.

The `s` attempts in that ideal experiment use independent fresh root randomness and extractor randomness, so their all-failure probability is at most `[1−θ(1−μ_B)]^s`. Couple the implementation to this ideal experiment until a repeated nonce appears. Different nonces yield distinct stored outer prefixes regardless of repeated header contents. The collision probability is at most `binom(s,2)2^{−ℓ}`. Adding this event proves the stated failure bound. Strict running time follows by adding `s` fixed strict-time extractor budgets and the polynomial wrapper cost.

## What happens at each transformation step

| Step | Knowledge bookkeeping |
|---|---|
| Sparse-minimax advice is chosen for the honest prover | Not used by the extractor; affects only honest sampling and WI |
| Header is sampled | One root query installs the actual malicious prover state; the extractor does not resample a conditioned state |
| Header fixes a batch input | Input dependence is retained explicitly; the base extractor is invoked separately for this input and state |
| Base extractor rewinds | Each query is translated to the stored header prefix plus its corresponding base prefix; prover state is preserved by the oracle |
| Full vector is extracted | Efficient relation verification rejects failed output; projecting coordinate `j` gives a witness for the original statement |

There is no loss of knowledge at the basic Figure 3.1 embedding under this quantified base assumption. The threshold rises and query count is multiplied by the number of attempts. The proof does not address BKPRV24's later malicious-verifier compiler or its dual-mode non-interactive transformation.

## Fixed-schedule inheritance

Suppose, additionally, the base extractor is weakly non-adaptive in the branch-local sense used by AMPS Lemma 4.5, and its sequence of rewind indices depends only on `(n,t)` and its pre-sampled randomness, not on the values in `Y`. A fixed polynomial bound and padding convention are assumed. Then the derived extractor is weakly non-adaptive.

Pre-sample the nonces and base-extractor coins for all attempts. Each attempt has a fixed header-query position. Map a base root rewind to that header position, and every other base rewind to its fixed position within the attempt. These indices are determined before any prover response. Each response circuit reads its selected outer prefix, recovers `Y` from the header and the original common input, and evaluates the base circuit on the selected base suffix. It uses no replies on other branches. The final projection and validation do not issue further queries.

If a base index schedule depends on the values in `Y`, the preceding argument does not establish inheritance: those values arrive in a prover response. Public coins by themselves do not remove that dependence. Likewise, an adaptive sequence of root CRS queries is outside the inherited class.

## Useful default constants

For `η_B≤1/2`, take the slightly stronger fixed outer threshold `η=3/4`, `s=8`, and `ℓ=n+12`. The good-state mass is then at least `1/2`. If `μ_B≤1/4`,

`μ ≤ (5/8)^8 + 28·2^{−(n+12)} < 1/32` for every `n≥1`.

The exact bound is retained, not rounded down: the last display only replaces it by the larger convenient bound `1/32`. Here `q=8(q_B+1)`. The [checker](../artifacts/check.py), with [constants](../artifacts/constants.json), verifies that rational comparison. An independent manual check uses `n≥1` to bound the collision term by `28/8192`, giving `447969/16777216 < 524288/16777216 = 1/32`.

For negligible output knowledge failure rather than this constant bound, polynomially increase `s` and the nonce length. The target theorems only require the displayed inequalities, so the constant-failure version can give better query bounds.

The exact shared-checker stdout is archived in [check-output.txt](../artifacts/check-output.txt).

The oracle and strict-time conventions are [AMPS Definitions 2.7-2.11, PDF p. 15](https://opencryptology.org/2026/682.pdf#page=15).
