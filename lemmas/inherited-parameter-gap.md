---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":23,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":35,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# The inherited full-vector extractor and the published WI certificate cannot meet either numerical test

This is an obstruction to certifying the straightforward parameter composition, not a refutation of S1 or S1a. It combines a genuine lower bound on base extraction queries with the published **upper-bound certificate** for WI. The certificate need not equal actual WI. A different coordinate extractor or a stronger privacy analysis is outside this statement. Clipping a certificate above 1 to the trivial distance bound 1 does not repair either test: the WI terms then already exceed 1 for `q≥1,k≥1` (and the second test also has `Q>12k`).

Assume `L(R)∉ioP/poly` and the default base conditions of the [reply-budget barrier](reply-budget-barrier.md): a batch argument for `(R∨R)^{∧t}`, a noticeable completeness/knowledge gap, negligible `α_B,μ_B`, and a black-box strict-time full-vector extractor. Put

`ρ=C_B/t∈(0,1)`, `c*=1/(24 ln(2))`.

At all sufficiently large balanced OR lengths, that barrier gives

`q_B > c*/ρ`.

Use a header extractor that invokes the full base extractor in each of `s≥1` outer attempts, as in [the knowledge-preservation lemma](header-extraction.md), with its stated padded count

`q=s(q_B+1)≥q_B+1`, `k=d_B+1≥1`.

The outer threshold parameter `θ`, number of attempts `s` and nonnegative errors may otherwise be chosen freely. The following failure holds for every such choice of the inherited query count.

The [BKPRV24 certificate, PDF p. 23](https://opencryptology.org/2023/754.pdf#page=23), with any sparse-minimax slack `τ≥0`, is

`δ_cert = √(2 ln(2) ρ)+τ`.

Taking a strictly larger distinguishing bound only worsens the following comparisons. Even setting `α=μ=0` when favorable cannot repair them.

## Theorem 7.1: its WI term alone exceeds 16/9

Any application of Theorem 7.1 would first need full CWI and constant `k`; this page does not supply those structural hypotheses. Even if they were supplied with this same certificate, its numerical condition fails.

Since `k≥1` and `q≥1`,

`2k q^{k+1} δ_cert ≥ 2 q² δ_cert`

`>2 (1+c*/ρ)² √(2 ln(2)ρ)`.

Set `x=ρ/c*>0`. The last expression equals

`(x+1)² / (√3 x^{3/2})`.

For every positive `x`,

`27(x+1)^4−256x³=(x−3)²(27x²+14x+3)≥0`.

Taking positive square roots proves

`(x+1)²/(√3 x^{3/2}) ≥ 16/9`.

Thus the WI term alone is strictly larger than `16/9>1`, while the required right side `1−ε` is below 1 for every `ε>0`. Nonnegative `μ` cannot help. The factor `16/9` is an all-positive-ρ comparison, not a finite search or a claim about a minimum over a few batch sizes.

## Theorem 7.2: the first inequality forces a larger gap

If its first inequality held, nonnegative `α,η` would force

`Q>12k/(1−ε−α−η)>12k`.

Using that lower bound, `s≥1`, and the reply-budget bound gives

`80qkQ²√δ_cert`

`>80·(c*/ρ)·k·(12k)²·(2 ln(2)ρ)^{1/4}`

`=[480(2 ln(2))^{1/4}/ln(2)] k³ ρ^{−3/4}`

`>480>1`.

Here `0<ρ<1`, `k≥1`, and `1/2<ln(2)<1`. Therefore its second inequality fails for every positive `ε` and every admissible `Q`, regardless of the header threshold and number of repetitions. No integrality assumption on `Q` was used.

For a SNARG viewed through the interactive header construction, `d_B=1` and `k=2`; both comparisons remain valid, and the second lower bound is stronger by the displayed `k³=8` factor. The round count differs from the direct unique-SNARG `k=1` consequence, which does not use this batching certificate.

## What has and has not been established

The base-query lower bound is a property of every full-vector black-box strict-time extractor under the stated circuit hardness. It cannot be removed by selecting a better polynomial upper estimate for that base extractor. This identifies an inherent limitation on the **inherited** query count.

The square-root term in `δ_cert` is still an upper-bound certificate. We have not proved that actual WI has this size for every input protocol or every choice of minimax advice. Consequently these inequalities do not show that all BKPRV24-shaped transformations fail. They show that the inherited full-vector extractor and the published privacy certificate cannot be plugged into AMPS Theorem 7.1 or 7.2, regardless of sparse-minimax accuracy or compression choice. An improvement has to change the privacy estimate, the derived extractor, or the construction.

This supersedes the weaker illustrative gap example in [parameter-feedback.md](parameter-feedback.md). That example remains a correct formal arithmetic illustration; this page adds an actual necessary query bound for the hard-language setting.

The [arithmetic checker](../artifacts/check.py), with [its exact input](../artifacts/constants.json), verifies the polynomial factorization and rational constant cancellations. The independent check for the first comparison is differentiation: `(x+1)²/x^{3/2}` has its unique minimum at `x=3`, where the displayed expression is `16/9`. The second comparison uses the exact identity `80·12²/24=480`. The cryptographic and circuit reductions are the mathematical proofs on the linked pages.

The exact shared-checker stdout is archived in [check-output.txt](../artifacts/check-output.txt).

The two numerical tests are [AMPS Theorems 7.1 and 7.2, PDF p. 35](https://opencryptology.org/2026/682.pdf#page=35).
