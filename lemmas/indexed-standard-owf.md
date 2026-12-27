---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2010.05586","page":16,"sha256":"e979dfb40eb18a78f9b44ac7478631cea1ee18aac979c682cad041950f5abbf7"},{"url":"https://opencryptology.org/2023/754.pdf","page":24,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":18,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# Ordinary OWF necessity in the uniform adaptive indexed model

This is a restricted result, **not S1 for arbitrary black-box oracle extraction**. The input supplies a uniform setup generator and a trapdoor algorithm that extracts a valid requested coordinate from one adaptively chosen accepted proof. Under L(R)∉ioP/poly, the setup algorithms alone define a distributionally one-way function, and hence ordinary OWFs exist. No actual-honest-witness recovery is required. The related necessity assertion is already made in BKPRV24 Appendix B; this page supplies a conditional derivation with its hard-language and stronger-extraction hypotheses explicit, without claiming that assertion as new or unconditional.

## Input and source scope

Let S=R∨R. Use the uniform adaptive indexed-trapdoor model in [the direct NI composition](ni-coordinate-composition.md):

- XGen(1^n,1^t,j;r) outputs (K,td), independently of the batch vector Y. The coins have a fixed known polynomial bound, padded if necessary.
- An accepted proof under the index-j setup, even for Y chosen after K and public j, yields a valid witness for Y_j under Ext(td,j,K,Y,π), except with negligible joint accepted-but-invalid probability κ. The interface exposes no prover code and uses one proof.
- The key distributions for different indices are computationally indistinguishable against non-uniform PPT tests. Equivalently for this proof, the two mode distributions A and H defined below are computationally indistinguishable with negligible advantage ν_M. The earlier pairwise setup guarantee implies this with its retained hybrid factors.
- Honest indexed completeness error is negligible, denoted α_H when averaged in H mode. It follows from ordinary honest completeness and the setup indistinguishability in the earlier model. Retain α_H explicitly; it is zero for DMP.
- Total prover communication C_B(n,t)≤A₀ n^c t^{1−γ}, where γ>0 and A₀,c are fixed. The honest batch prover is uniform or has fixed polynomial advice as already allowed; the setup samplers themselves must be uniform.

These assumptions are stronger than fixed-input rewinding knowledge extraction. They match the adaptive indexed case already used for S1a. They do not follow from arbitrary E_B. The proof uses [BKPRV24's NI hiding mode, PDF pp.24–26](https://opencryptology.org/2023/754.pdf#page=24), with a valid auxiliary header sampled after the public key.

Keep length bookkeeping explicit. Original R-inputs have length N; balanced OR encodings have length n=h(N)=O(N), where h is fixed and injective. Every function below is indexed by **N** and uses setup security parameter n=h(N). This prevents an infinite good-length set from falling entirely into unused OR-encoding lengths.

Set T=max(1,ceil((c+2)/γ)) and let t be the smallest power of two≥n^T. Define public mode distributions

`A_N=(J,K_J)`, where J is uniform in [t] and (K_J,td_J)←XGen(n,t,J),

`H_N=(J,K_{J′})`, where J,J′ are independent uniform indices and the key uses XGen(n,t,J′).

Only the public pair (J,K) is included. Trapdoors and setup coins are not in either distribution. The setups do not depend on the hard input x.

## One tagged function synchronizes two inversion tasks

Define a uniform efficiently computable function F_N. Its input contains a fair outer tag d, a fair bit b, independent uniform indices J,J′ and setup coins. Choose a fixed integer D large enough that ℓ(N)=N^D exceeds all coin/output requirements eventually; pad unused input coins and pad outputs with zeros to exactly ℓ(N) bits. Finite smaller lengths can be defined separately. Thus F_N is length-preserving on its N^D-bit domain.

- If d=0, output `(0,J,K_J)`.
- If d=1, output `(1,J,K_I)`, where I=J for b=0 and I=J′ for b=1.

The output in the second case omits b and J′. The full inverse input still contains them. Extra coins ignored by a branch remain uniform in an ideal distributional inverse.

Suppose an efficient inverter Inv has joint distributional error at most e₀=2^{−21} for infinitely many N:

`SD((Z,F_N(Z)),(Inv(F_N(Z)),F_N(Z)))≤e₀`.

Since the output tag has probability 1/2, conditioning on either tag gives error at most e=2e₀=2^{−20}. This single assumption supplies both tasks at the **same** infinitely many lengths. Taking two independent infinite inversion sets and assuming they intersect would be invalid.

For tag0, the inverter yields an efficient public procedure Rec(J,K) for re-sampling XGen_J's coins and computing their trapdoor. Re-evaluate F_N and reject an invalid inverse. Data processing shows that under A_N,

`SD((J,K,Rec(J,K)),(J,K,td_J))≤e`.

This is conditional trapdoor re-sampling, not inversion of a concrete cryptographic assumption.

For tag1, run the inverter and output its recovered bit b (using an arbitrary fixed bit on an invalid output). It approximates the correct posterior bit in the A/H mixture to joint error≤e.

Write p(y)=Pr[A_N=y], q(y)=Pr[H_N=y], σ=SD(A_N,H_N). A distinguisher that samples the **ideal** posterior and outputs1 for b=0 has signed advantage

`sum_y (p(y)−q(y)) p(y)/(p(y)+q(y))`

`=(1/2)sum_y (p(y)−q(y))²/(p(y)+q(y))≥σ²`.

Terms with zero denominator are omitted. The equality uses sum_y(p−q)=0. The inequality is Cauchy–Schwarz with sum_y(p+q)=2. The actual posterior procedure loses at most 2e: its two expectation errors sum to at most twice its mixture-average error. Computational mode indistinguishability therefore gives, on every good inversion length,

`σ²≤ν_M+2e`.

Eventually ν_M≤2^{−19}; since 2e=2^{−19},

`σ≤2^{−9}=1/512`.

The distinguisher may contain Inv's fixed polynomial advice; mode security allows non-uniform tests. No target witness or BK advice is supplied to this posterior distinguisher.

## A public honest-transcript recovery procedure at good lengths

Apply BK sparse minimax to the H-mode proof sampler, with τ=1/128. Because t≥n^T,

`C_B/t≤A₀/n²`.

For n≥128√(2ln(2)A₀), the statistical hiding bound is

`Δ_H≤sqrt(2ln(2)C_B/t)+1/128≤1/64`.

The advice remains polynomial. It does not depend on Inv. Let P_H(x,w) be the resulting honest Figure 3.2 prover, sending its header and proof in one message after (J,K) in H mode.

Define WRec on the **public transcript**: run Rec(J,K), apply Ext to the returned header's batch Y and proof, and validate its target-coordinate witness. The readout uses only the public transcript and fresh Inv coins. In particular, it deliberately ignores J′, the original setup coins and any original trapdoor.

In A mode the accepted-but-invalid extraction probability of this public readout is at most κ+e, by the conditional-trapdoor joint-distance bound. Changing the public setup from A to H changes any resulting probability by at most σ, because the prover, public re-sampler and readout are the same conditional algorithms given (J,K). This transfer is statistical and applies to every fixed target input and witness, including the non-uniform honest prover. Hence, on an honest H transcript,

`Pr[WRec fails]≤α_H+κ+e+σ`.

Source security is uniform over the relevant targets by the usual non-uniform maximizing-input argument: if a non-negligible maximum over x,w existed, a polynomial-size adversary could hardcode its maximizing pair at each length. Eventually α_H≤1/256 and κ≤1/512, so

`μ_pub≤1/256+1/512+2^{−20}+1/512=8193/1048576`.

Since the readout is a public post-processing of the H transcript, its output distributions for any two witnesses have statistical distance at most Δ_H≤1/64. Thus

`2μ_pub+Δ_H≤16385/524288<1/8`.

This is an inverter-dependent **honest-transcript recovery** statement on the good lengths. It is not asserted to be an unconditional q=1 argument-of-knowledge extractor, or a replacement for the previously constructed S1a extractor.

## Pointwise circuit consequence and distributional one-wayness

The proof of [AMPS Lemma 3.1, PDF p.18](https://opencryptology.org/2026/682.pdf#page=18) needs extraction only on the honest prover. For completeness, its pointwise circuit consequence can be derived directly, allowing the public recovery circuit to contain Inv's advice.

Fix one valid witness w_x for each yes-input x of length N in the analysis. For every pair x,y of yes-inputs, use a fixed canonical ordering of their OR encoding. The validity and output-distance bounds imply that the average probability of recovering the *other* input's witness from the prover using the supplied input's witness is at least `(1−2μ_pub−Δ_H)/2>7/16`. This follows by separating the two events “valid for the supplied side” and “valid for the other side”, exactly as in Claim 3.2 of the source. Thus for each pair at least one direction has cross-recovery probability>1/4.

Make a directed graph on the yes-inputs, with an edge u→v whenever the procedure supplied w_u recovers a valid v-witness with probability≥1/4. Every pair has an edge in at least one direction. Repeatedly choosing a vertex with at least half the remaining vertices in its outgoing neighborhood gives a dominating list of at most N+1 yes-inputs. Hardcode this list and their witnesses.

To decide a target v, accept immediately if it is an anchor; otherwise run the procedure with every anchor witness, validating output membership in R(v,·). A false input is never accepted. For a true input, some anchor gives success≥1/4. Repeat 4(N+2) times per anchor. Failure is at most `(3/4)^{4(N+2)}<2^{−(N+2)}`. A union bound over all 2^N targets shows that fixed random seeds can be hardcoded to decide every target correctly. The circuit size is polynomial in N: t is a fixed polynomial, the advice is polynomial, and Inv, the prover and the readout have strict polynomial bounds.

Consequently each sufficiently large good inversion length has an R-membership circuit of one fixed polynomial size. Infinitely many such N imply L(R)∈ioP/poly, contradicting the hypothesis. Therefore **every** efficient Inv eventually has distributional error>2^{−21} on F_N. This proves constant-error distributional hardness of the uniform family F_N against non-uniform polynomial-size inverse circuits.

For an ordinary function on every input length L, put N=floor(L^{1/D}), split z=u||v with |u|=N^D, and define `F*(z)=F_N(u)||v`. This is uniform, polynomial-time and length-preserving. If an efficient inverse circuit family had joint distributional error≤e₀ on infinitely many L, choose for each corresponding N one good L_N∈[N^D,(N+1)^D). A non-uniform inverse for F_N can hardcode L_N, sample a uniform suffix v, apply that inverse to F_N(u)||v, and keep its first N^D output bits. Data processing bounds its error by e₀. The length advice is O(logN) and the running time is polynomial in N, contradicting the family hardness just proved. Therefore F* is distributionally one-way in the ordinary all-input-length sense.

[Impagliazzo–Luby's distributional-OWF equivalence, stated as Definitions 2.16–2.17 and Lemma 2.18 in Haitner–Reingold–Vadhan–Wee, PDF p.16](https://arxiv.org/pdf/2010.05586#page=16), then gives an ordinary OWF from F*. The read version is arXiv 2010.05586v2, August 24, 2021. The standard conversion preserves the chosen uniform/non-uniform adversary model and polynomial security-parameter length conventions. No auxiliary target x is part of F’s input index or of F*.

## Checks, attribution, and remaining gap

The [program](../artifacts/check.py), [input](../artifacts/constants.json), and [stdout](../artifacts/check-output.txt) verify the exact constants, conditional error factor two, posterior identity on 2314 rational distribution pairs, and the dominating-set repetition estimate. Cauchy–Schwarz proves the posterior bound for all finite distributions; the graph argument proves the circuit claim for all lengths. Finite enumeration is an independent check, not the universal proof.

The related BK Appendix B assertion and its some-witness/actual-witness distinction remain credited in [the necessity audit](../review/necessity-audit.md). This page adds a checked **conditional** proof under L(R)∉ioP/poly and the stronger uniform adaptive indexed interface. It does not establish the assertion without hardness assumptions, and does not claim first priority for the necessity observation.

The generic S1 premise gives no setup trapdoor that is decoded solely from one public proof. A rewinding extractor also needs other prover responses; post-sampling its coins does not supply them. Therefore this result cannot be substituted for the missing generic extraction-preserving composition, and S1 remains UNKNOWN.
