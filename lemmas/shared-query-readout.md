---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":20,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2023/754.pdf","page":22,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":18,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# A shared oracle view gives no coordinate-query saving

This is a structural limitation on the positive coordinate class, not a refutation of S1. An extractor whose only dependence on the requested index is its final readout cannot evade the full-vector reply-budget barrier. Query **messages** may have to depend on the index even when the rewind-index schedule is fixed independently of it.

## Exact hypothesis

Let a batch protocol for S^{∧t} have the same input assumptions as the [reply-budget lemma](reply-budget-barrier.md): strict polynomial-time black-box extraction, negligible completeness/extraction errors and a noticeable completeness/knowledge gap. Suppose its requested-coordinate extractor has this common-view normal form:

1. On fixed input Y, sample a uniform polynomial-length random string r independent of j.
2. Run one strict-time oracle strategy G^{P*}(Y;r), with at most q_C queries. G does not receive j. It can adapt to its oracle replies, and its recorded view includes r and those replies.
3. Output H(Y,j,r,view), where H is a uniform polynomial-time readout and makes no further oracle queries.

For every fixed j∈[t], if P*'s ordinary batch acceptance probability is greater than η_C, the readout is a valid Y_j-witness with probability at least 1−μ_C. Here μ_C is negligible, 1−α_B−η_C is noticeable, and t is a fixed polynomial. All bounds are uniform over j and all batch provers in the specified sense.

This is an algorithmic common-view assumption. Equality of the marginal distributions of CRS queries for different j does not suffice: the efficient ability to compute all readouts from the same sampled coins and oracle view is required. Index-specific trapdoors cannot be inserted merely by appealing to a distributional coupling.

## Full-vector extractor with the same queries

Run G once and evaluate H for every j, using the same r and view. Check each returned coordinate and output the vector if all are valid. Membership is polynomial-time decidable and t is polynomial. Every marginal failure probability is at most μ_C under the premise p>η_C, so the union bound gives

`Pr[any invalid coordinate]≤t μ_C`.

No independence between readouts is needed. Consequently this is a strict-time black-box full-vector extractor with

`η_B=η_C`, `μ_B≤min(1,t μ_C)`, `q_B=q_C`.

The full-vector failure remains negligible. The readout computations add only polynomial local time. If G is weakly non-adaptive, so is this full-vector extractor, since there are no new oracle queries; weak non-adaptivity is not needed for the lower bound.

By [the exact reply-alphabet result, §7](reply-budget-barrier.md), under L(R)∉ioP/poly and S=R∨R, for every fixed inverse-polynomial r₀∈(0,1), eventually at balanced lengths,

`q_C(C_B+1)/t>1−r₀` by the entropy-rate refinement.

If q_C+1≤B n^a t^b and C_B≤A n^c t^{1−γ} hold uniformly for polynomial batch sizes, with γ>b, choose a fixed T≥(a+c+1)/(γ−b) and t≥n^T. For C_B≥1, the product is at most 2AB n^{a+c}t^{b−γ}≤2AB/n; zero-communication lengths have their separate trivial circuit decider. Hence L(R)∈P/poly. Thus the positive range γ>4b+12e cannot contain such a common-view extractor under the hard-language premise.

For the masked-majority augmented input, every common-view coordinate extractor meeting this negligible-error hypothesis also inherits the same actual numerical obstruction when used in the header: the 7.1 WI term exceeds √5>2 and the 7.2 term exceeds 12000 if its first inequality holds. Apply the full-vector construction above, with the identical q_C, before the [entropy-rate obstruction arithmetic](entropy-reply-budget.md). This covers more than literal full-vector-output algorithms, but still does not exclude index-dependent query strategies.

## Why this does not invalidate the positive example

The coordinate theorem assumes rewind indices independent of j, while allowing the **content** of query messages to depend on j. DMP's n requested-coordinate queries generate keys using Gen(1^n,j); the corresponding trapdoors and key distribution are index-specific. The normal form above would require one efficiently sampled common view supporting all t readouts, which that construction does not supply. Computational index hiding is not an efficient simultaneous trapdoor generator.

The shared-view budget uses [BKPRV24’s compression/minimax proof, PDF p.20](https://opencryptology.org/2023/754.pdf#page=20), as established in the linked reply-budget lemma. The reduction above uses [AMPS's strict black-box oracle conventions, PDF p.15](https://opencryptology.org/2026/682.pdf#page=15). Its union bound is an analytic proof for all t: if any coordinate fails, the sum of failure indicators is at least 1. The [program](../artifacts/check.py), [input](../artifacts/constants.json) and [archived stdout](../artifacts/check-output.txt) independently check the inherited reply-budget and entropy-rate obstruction arithmetic. They do not mechanically certify the algorithmic normal-form assumption or replace the union-bound proof.
