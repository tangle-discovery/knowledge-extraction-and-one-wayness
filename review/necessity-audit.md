---
kind: evidence
---

# Two necessity shortcuts that have not been established

## Appendix B’s asserted consequence and a checked conditional form

[BKPRV24 Definition B.3 and Theorem B.5, PDF p. 68](https://opencryptology.org/2023/754.pdf#page=68), December 4, 2023 version, state a PIR consequence for somewhere-extractable NIBARGs. The intervening sentence says that the construction relies on “somewhere-extractable NIBARG implies one-way functions”. The displayed sketch then chooses an OWF f, makes two-image instances for f, and invokes one-wayness to ensure extraction recovers the witness selected by the database bit.

The statement is source-controlled. Its OWF-necessity step is not proved in this displayed sketch, and a search of the paper's other OWF occurrences did not locate that proof. Thus this run must not present the sketch as an independently verified proof of unconditional OWF necessity for the abstract valid-witness extraction model. Nor does ordinary fixed-input oracle extraction supply Definition B.3's trapdoor single-proof extractor. Neither assertion is used in our positive composition.

A useful logical check is the conditional P=NP case. A polynomial-time search algorithm could output some valid witness from the statement alone. An empty-proof batch protocol with a polynomial-time language decider and that search algorithm would meet valid-witness extraction with identical empty CRS modes, without giving recovery of the actual witness supplied to the honest prover. This check identifies why some-witness extraction and actual-witness recovery cannot be conflated; it is not an oracle counterexample to S1, whose hard-NP premise excludes P=NP.

[Definition B.6, PDF p. 70](https://opencryptology.org/2023/754.pdf#page=70) separately requires actual honest-witness recovery and gives a correspondingly stronger correctness consequence. DMP's honest recovery property and existing LWE hypothesis are explicitly stronger than the generic specified premise. The DMP module check remains conditional on that existing cryptographic assumption, irrespective of the scope of B.5.

A later [conditional derivation](../lemmas/indexed-standard-owf.md) now proves ordinary OWF necessity under **L(R)∉ioP/poly** for the uniform adaptive indexed, single-proof valid-witness interface. Its tagged setup function is distributionally one-way; no actual-witness recovery is used. This supplies a checked conditional form of the related source assertion. It does not establish an unconditional consequence or derive that stronger interface from the specified oracle extractor. The earlier warning therefore remains about scope and reliance on the displayed sketch, rather than a claim that the conditional necessity is unavailable.

## Witness canonicalization does not automatically close the other case

[AMPS 2026/2957 Definition 2.13, PDF p. 17](https://opencryptology.org/2026/2957.pdf#page=17), November 19, 2026 version, gives map(r,x,w) and a new polynomial-time verifier V(r,x,π). It requires completeness, computational soundness on false x and approximate agreement with a canonical π indexed by x,r. It does not require π to be an original R-witness or supply an efficient map from π back to w.

Consequently the following proposed dichotomy is incomplete: use the paper's non-canonicalization premise when it holds, and otherwise send the canonical representation as a WI argument of knowledge. The latter protocol is an argument whose new proof can be read from its transcript; it is not shown to extract a witness in the original R. Moreover, computational soundness over random r does not imply that the NP relation consisting of arbitrary accepted (r,π) pairs has exactly language L(R): exceptional r may admit false-input representations. No use of Theorem 7.2 follows merely by renaming that relation.

This is an audit of missing implications, not a proof that no other use of canonicalization can solve S1. The unresolved tasks remain general coordinate extraction, privacy amplification preserving strict black-box knowledge, or a full transformation-level obstruction.


## A stronger seBARG definition already implies CRH

The term somewhere-extractable has a materially stronger syntax in [Nassar2026/1785 Definition3.5, PDF pp.17–18](https://opencryptology.org/2026/1785.pdf#page=17). Its extractor is `Extract(td,π)`, without the batch vector Y. Its perfect extraction game even gives td to an unbounded adversary. The introduction records the known seBARG⇒CRH implication. BKPRV DefinitionB.3 instead passes `(td,j,crs,Y,π)` to its valid-witness extractor. The empty-proof P=NP check above concerns this latter interface; it cannot meet the former interface for every relation.

For intuition about the known implication, use the identity relation R_id(x,w) iff x=w. Fix honest prover coins, and hash a whole vector Y to its short proof under the hash-key CRS. Perfect completeness makes this a deterministic compressed hash on ordinary keys. A collision between distinct vectors has a differing coordinate. Under an index-hidden trapdoor key at a random coordinate, the same proof cannot extract both different required identity witnesses without seeing Y. Index hiding transfers a hypothetical efficient collision finder to this inconsistent extraction event, with only the polynomial loss for guessing a differing coordinate. Verification of the two colliding proofs is an efficient test, so key replacement also handles completeness when needed. This is an explanation of the source's known observation, not a new CRH construction claimed by this run.

If Extract is allowed to see Y, it simply reads Y_j for the identity relation, and this reasoning disappears. A general black-box extractor E_B(Y), which can inspect Y and ask more prover queries, is farther still from the strong syntax. Thus the stronger known necessity theorem does not close either missing implication. The restricted conditional ordinary-OWF proof remains useful for the broader single-proof interface that does receive Y; it must not be presented as superseding the known strong-syntax observation.


## The older SNARK-to-extractable-hashing converse

[Bitansky–Canetti–Chiesa–Tromer, November30,2011](https://cs-people.bu.edu/tromer/papers/snark-20111130.pdf#page=31), Proposition7.1, assumes both SNARKs and standard collision-resistant hashes. Corollary7.2 retains both assumptions; the introductory Theorem3 alternatively adds subexponentially hard OWFs. The proof on PDFp32 starts with a compressing CRH and appends a succinct proof of preimage knowledge. It therefore does not obtain initial collision resistance, or OWFs, from bare knowledge-sound succinct arguments. Its headline converse is not an overlooked prior settlement of S1. This source was added in the restored-session audit because the abstract alone could be read too strongly. PDFSHA256`2b4c3ca5c68f710502360a726ccc8c457964140810bb8a6cb1d092da1d1cbcb0`.


## Why known UP batch proofs do not supply the counterexample

BKPRV24's statistically sound batch proofs for UP concern the specified unambiguous witness relation. Even a hypothetical oracle equality NP=UP would be a statement about languages, not a conversion of arbitrary SAT assignments or OR-branch witnesses into the unique certificate and back. The specified S1a uses the original NP relation and needs a witness-preserving instantiation for R∨R. A language-only Karp reduction or an NP=UP assertion does not supply that recovery map. No simultaneous oracle with the required all-NP knowledge property is established by this route. This is a scope check, not an impossibility theorem about every UP-based approach.
