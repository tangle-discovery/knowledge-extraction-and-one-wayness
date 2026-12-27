---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2026/682.pdf","page":15,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"},{"url":"https://opencryptology.org/2026/682.pdf","page":23,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# A basic barrier to generic root-query normalization

This is an elementary oracle-query separation. It shows why one-round syntax alone cannot turn an arbitrary adaptive black-box extraction algorithm into the branch-local weakly non-adaptive form used in AMPS. It supplies no NP argument of knowledge, no query lower bound for a supplied BARG, and no S1 refutation.

For n≥1 and k,w∈{0,1}^n, define a one-round prover interface with deterministic root replies:

- Query START returns k.
- Query READ(u) returns w if u=k, and the fixed failure symbol otherwise.
- Every other query returns the fixed failure symbol. Nonempty terminal-prefix queries are invalid.

Each interface is computed by a circuit of size O(n), with k,w as private advice. The oracle caller is not given that circuit or its advice. The adaptive two-query algorithm A asks START and then READ(k), and always returns w.

Let B be any algorithm whose q root queries are fixed before it receives any reply, but whose final computation may use every reply. For independent uniform k,w, its probability of returning w is at most

`min(1,(q+1)/2^n)`.                              (1)

Condition on B's random tape. Let S be its set of distinct READ keys; |S|≤q, and S is independent of k,w. If k∈S, grant success probability1. This event has probability |S|/2^n. Otherwise every READ reply is failure, and any START replies reveal only k, which is independent of w. All remaining information is independent of w, so the best possible success on that event is2^{−n}. Therefore the sharper bound is

`|S|/2^n+(1−|S|/2^n)2^{−n}≤(q+1)/2^n`.

Average over B's random tape to prove (1). In particular success≥2/3 uniformly over every interface requires q≥(2/3)2^n−1. There is no polynomial-query black-box replacement that reproduces this adaptive two-query output guarantee on all these interfaces.

For a one-round protocol every live prover query is a root query. Under the selected-prefix response-circuit interpretation used in [AMPS Definition2.11 and Lemma4.5, PDFpp15,23](https://opencryptology.org/2026/682.pdf#page=23), that circuit sees the empty selected prefix, so its query content is fixed by the common input and pre-sampled coins. Thus it is fully non-adaptive, and (1) applies. Giving a root-query circuit the answers from earlier, separate root branches would change this interpretation.

The interface's intended output w is a hidden oracle parameter. No efficiently checkable NP relation on the public input alone is asserted to have w as its witness, and no verifier or knowledge-soundness claim is supplied. In particular this does not rule out a normalization theorem that uses additional NP protocol structure or a different extractor with a different output. It only rules out the proposed unconditional oracle-model inference that any one-round adaptive query algorithm can be normalized while preserving its behavior with polynomial overhead.

## Checks

The [program](../artifacts/check.py), [input](../artifacts/constants.json), and [stdout](../artifacts/check-output.txt) enumerate every READ-key subset at n=1,2,3 (276 subsets), and every k,w in each case, with the optimal fixed miss-guess0. The resulting success probability is exactly |S|/2^n+(1−|S|/2^n)2^{−n}; all upper bounds in (1) pass. This finite experiment checks the displayed counting formula only. Independence of the missing w gives the analytical optimality argument for every randomized B, every n and every q; taking mixtures of fixed tapes is a separate check that adaptivity of final readout cannot help. The adaptive algorithm succeeds identically, without an asymptotic or probabilistic qualification.
