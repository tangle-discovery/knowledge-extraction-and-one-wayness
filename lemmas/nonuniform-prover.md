---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2026/682.pdf","page":37,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"},{"url":"https://opencryptology.org/2026/682.pdf","page":26,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# Carrying non-uniform honest-prover advice through Theorem 7.2

Theorem 7.2 of AMPS extends to a fixed polynomial-size circuit family for the honest prover, with its other hypotheses unchanged. This is an extension by inspection of its proof, not a quotation of its formal statement. The extractor and honest verifier remain uniform. No honest-prover advice is given to the extractor.

Write the honest prover as a uniform circuit evaluator `U(z_n,x,w,…)`, where `z_n` describes its polynomial-size round circuits. This description includes any fixed prover advice. The description length is bounded by a fixed polynomial in `n`. Pad auxiliary-input fields to those polynomial bounds.

Follow the [proof of Theorem 7.2, PDF pp. 36-37](https://opencryptology.org/2026/682.pdf#page=36). Every use of honest-prover efficiency is a use of a polynomial-time distribution sampler or next-message evaluator. Replace that routine by the uniform evaluator and include `z` as an additional auxiliary-input field of its function family. The resulting function families are still uniformly polynomial-time computable. They are defined for every bounded description `z`, even though completeness and WI are used only for the fixed sequence of good descriptions `z_n`.

The individual steps are as follows.

1. Lemma 2.15 uses the sampler for a transcript on `(x,w)`. Supply `(z,x,w)` instead. Its conversion from CWI to SWI applies to the two ensembles using the same good `z_n`; its security hypothesis and numerical error bound are unchanged.
2. In Theorem 5.1 and Corollary 5.2, the prover's initial private input becomes `(z,x,w)`. The [state sampler on PDF p. 26](https://opencryptology.org/2026/682.pdf#page=26) is therefore indexed additionally by `z`. All hybrids and their `ε/k` bounds hold pointwise in that field. The resulting stateless prover retains the fixed advice `z_n`.
3. Lemma 4.5 builds its malicious verifier from the uniform extractor and its fixed branch schedule, without simulating the prover. It requires no new access to `z_n`. Its conclusion is quantified over each stateless prover, so it also applies to the prover evaluated with fixed polynomial advice.
4. Lemma 6.1 uses transcript samplers and predictors for the stateless prover and prescribed verifier. Add `z` to their auxiliary indices as in Steps 1-2. Its pointwise error bounds, verifier, and query counts do not change. The resulting prover with fixed `z_n` is a non-uniform PPT prover, precisely the class over which Definition 2.8 quantifies. Thus the original knowledge extractor still applies to it.
5. Lemma 3.1 constructs polynomial-size deciding circuits using efficient evaluations of the final prover on known witnesses. Hardcode `z_n` in those circuits. This is allowed in `P/poly` and in `ioP/poly`.

Finally use [Remark 7.5, PDF p. 37](https://opencryptology.org/2026/682.pdf#page=37). Combine the finitely many function families exactly as there, retaining `z` in their auxiliary fields. On any length where inversion succeeds on every auxiliary input, it succeeds in particular on every field containing the good advice `z_n`. The same deciding circuit is obtained on that length, with only polynomial extra advice. Failure of the combined family to be an AI-OWF would therefore still imply `L(R)∈ioP/poly`.

This proves the extension without treating `z` as part of the common statement, without requiring good advice for all `z`, and without changing `α,η,μ,q,k,δ`. The quantification over all auxiliary inputs is what permits an arbitrary fixed good advice sequence. The advice is used to evaluate the honest prover and later deciding circuit; it is never read from the malicious prover's state by the extractor.

This page has no computer-assisted mathematical step. The linked [arithmetic artifact](../artifacts/check.py) and [input constants](../artifacts/constants.json) are the shared parameter certificate for the downstream restricted applications; this proof is the explicit source-level argument above.

The exact shared-checker stdout is archived in [check-output.txt](../artifacts/check-output.txt).
