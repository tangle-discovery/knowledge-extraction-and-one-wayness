---
kind: evidence
---

# Exact stopping point in public-coin and round-reduction upgrades

This is a source audit and a record of an unresolved reduction. It is not an inherent no-extractor theorem and does not refute S1.

## Public-coin honest-verifier to general-verifier upgrade

BKPRV24 Corollary 3.18 cites Vadhan's 1999 thesis Theorem 6.3.5. The thesis PDF is available at [the author's site](https://people.seas.harvard.edu/~salil/research/phdthesis.pdf#page=138), 192 pages, SHA-256 `1ac6989148e1ea08e1e48b61fca81bffa6c8e0398a7781a6b135ea42a941711b`. Its text layer has a broken font encoding, so PDF pp. 136-138 were rendered and read visually.

The theorem is for public-coin honest-verifier ZK **proofs** and preserves prover efficiency by oracle access. Protocol 6.3.6, PDF p. 137, replaces each original Arthur challenge with a random-selection subprotocol, then invokes the original prover on the selected challenge. Completeness and privacy follow the source analysis. Before the random-selection construction, PDF p. 137 first uses polynomial parallel repetition to obtain exponentially small **statistical** soundness error. That rate is not supplied for an arbitrary computationally sound argument, and no knowledge threshold/failure/query analysis is given for this step. Even granting a suitable initial amplification, the soundness proof then has the additional conditional-kernel issue on PDF p. 138.

Given a compiled cheating Merlin `M~*`, that construction defines a base Merlin M* by the conditional response kernel

`Pr[M* responds β_i on γ]`

`=Pr[(M~*,A~)_{2i}=(γ,β_i) | (M~*,A~)_{2i−1}=γ]`.

No polynomial-time, strict-time, or black-box sampling bound for this kernel is provided. Its existence is sufficient when the base proof is sound against an unbounded Merlin. It is insufficient for invoking an extractor guaranteed only for PPT base provers. The conditioning event can be rare, so unconditional rejection sampling has no supplied polynomial bound. This is a second precise missing reduction, after the unsupplied argument/knowledge amplification guarantee. Either issue prevents reading the proof as a specified extractor construction.

This does **not** establish that an efficient implementation or a different knowledge extractor is impossible. It says that the published proof does not provide one. No `(η,μ,q)` tuple for the upgraded argument is asserted. Under a no-AI assumption, a conditional sampler for a known prover circuit still would not by itself give a uniform black-box implementation when that prover circuit is unavailable to the extractor.

## Generic round collapse is also unavailable without a new proof

[Wee, *On Round-Efficient Argument Systems*, ICALP 2005](https://www.cs.columbia.edu/~hoeteck/pubs/rr-args-icalp05.pdf), 12 pages, SHA-256 `d806af2ccd67d73732c22eddfc7147c863b9f9393a1b5ea0efb830a103d0109d`, explicitly separates ordinary proof transformations from computationally sound argument transformations. Its introduction and Sections 6-7 report conditional counterexamples to preserving computational soundness or the weak proof-of-knowledge property under common round-reduction methods. Those are existence statements for particular transformations, not a refutation of S1 or a black-box oracle counterexample satisfying the original question’s conditions. No attack construction is reproduced here.

Wee's Section 4 only obtains infinitely-often auxiliary-input hard-on-average NP search problems from sufficiently short two-message arguments under the stated complexity alternative. The source explicitly distinguishes that conclusion from auxiliary-input OWFs. It does not settle S1. Its Section 5 adds cryptographic assumptions to obtain WI/ZK consequences, so it cannot be imported as an assumption-free solution of the general question.

## Consequences for this run

The generic header knowledge lemma stops before this conditional-kernel upgrade and is unaffected. The direct adaptive-indexed NI result also avoids it, using honest CWI in the actual AS mode. For an unrestricted BARG, none of public coins, constant rounds or an ordinary soundness theorem supplies the missing strict black-box knowledge reduction. A proof of one would still have to solve the query/privacy compatibility issue already exhibited by the actual masked-majority obstruction.


## Batching a non-adaptive extractor's replies is not yet knowledge preservation

Another candidate compiler would sample a non-adaptive input extractor's whole query list, ask for a BARG certifying an accepting reply at every listed query, extract that reply vector once, and then run the input extractor's final computation offline. This would seem to replace a product of extraction costs by one batch call. It has not been justified under the specified knowledge definition.

The input guarantee quantifies over a single PPT prover independent of the extractor's random tape, whose acceptance probability under the honest verifier exceeds η_B. A vector selected after seeing the entire query list need not be the response vector of such a prover. It also need not imply a high honest acceptance probability. An NP check that every supplied transcript accepts establishes neither missing condition. For an adaptive input extractor the query list itself cannot even be fixed before the replies.

The quantifier distinction is real in general: for N=2^n alternatives, each fixed i satisfies Pr_{r←[N]}[r=i]=2^{−n}, while choosing i=r after seeing r makes that event certain. A guarantee uniform over every fixed i does not cover a choice correlated with the random tape. This is a logical counterexample to the proposed quantifier interchange, not a BARG counterexample or a refutation of S1.

Special soundness for every accepted response tree, or a single-proof trapdoor extractor applying to arbitrary accepted proofs, could supply a different premise. The direct indexed result deliberately uses that stronger adaptive single-proof property. Ordinary fixed-input oracle knowledge does not state it. No claim that every batching compiler must fail is made.
