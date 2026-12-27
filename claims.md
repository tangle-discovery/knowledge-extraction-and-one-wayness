---
kind: process
---

S1 and unrestricted S1a remain UNKNOWN; no refutation or prior-work settlement has been established; proof.md.

Known source result: BKPRV24 Theorem 3.1 gives honest-verifier statistical WI from an interactive compressing batch protocol, with non-uniform honest prover and ordinary soundness preservation; parameters.md, source pp. 18-23.

Known source result: AMPS Theorems 7.1 and 7.2 require the exact inequalities and privacy/extractor hypotheses in parameters.md; source PDF p. 35.

Source qualification: AMPS ePrint 2026/2957's BARG consequence uses non-uniform computational witness non-canonicalization and does not invariably require derandomization; parameters.md, source PDF p. 5.

Component lemma: For an arbitrary interactive knowledge-sound batch protocol for S^{∧t}, a nonce-normalized Figure 3.1 embedding preserves black-box strict-time knowledge extraction with the exact raised threshold, failure bound and query count displayed; no public-coin or weak non-adaptivity assumption is needed for this assertion; lemmas/header-extraction.md.

Component lemma: Weakly non-adaptive, branch-local extraction survives that embedding if its rewind-index schedule depends only on lengths, batch size and pre-sampled coins; no assertion for value-dependent or response-dependent index schedules; lemmas/header-extraction.md.

Component lemma by source-proof inspection: AMPS Theorem 7.2 allows a fixed polynomial-size non-uniform honest prover after adjoining its circuit description to auxiliary-input sampler indices, with a uniform verifier and extractor and unchanged numerical parameters; lemmas/nonuniform-prover.md.

Formal parameter composition, with an empty hard-language range by the reply-budget barrier: S1a and hence the conditional S1 implication hold for BARGs for R∨R with the stated fixed-schedule extractor, C_B≤A n^c t^{1−γ}, q_B+1≤B n^a t^b, d_B+1≤D n^d t^e, η_B≤1/2, negligible α_B,μ_B and γ>4b+12e; honest-verifier WI, non-uniform prover, polynomial k=d_B+1; lemmas/low-query-composition.md.

Restricted SNARG specialization: The preceding composition has k=2 for CRS/proof inputs with fully non-adaptive CRS-query extraction and γ>4b; it is interactive and does not identify the dual modes of BKPRV24 Theorem 3.12; lemmas/low-query-composition.md.

Restricted unique-SNARG consequence: A uniform-prover unique CRS SNARG for R∨R with negligible completeness and extraction failure, noticeable completeness/knowledge gap, and fully non-adaptive strict-time black-box CRS-query extraction meets Theorem 7.2 directly with k=1 and δ=2α_B+2^{−n}; lemmas/unique-snarg.md.

Known observation used in the preceding consequence: Uniqueness yields witness-independent inefficient transcript simulation; AMPS ePrint 2026/2956 Lemma A.3, cited in lemmas/unique-snarg.md; not claimed as new.

Limit of the evidence: A nonnegative exponent b+3e−γ/4 prevents this sufficient estimate from vanishing with t; it is not an inherent lower bound on any construction's actual WI or on optimal extraction; lemmas/low-query-composition.md and proof.md.

Model caution: An arbitrary one-round extractor is not automatically weakly non-adaptive when later root messages depend on replies from other root queries; these pages use the branch-local circuit input in the proof of AMPS Lemma 4.5; parameters.md and lemmas/unique-snarg.md.

Parameter diagnostic: If both Theorem 7.2 inequalities hold, then δ<[(1−2μ)(1−α−η)²/(11520qk³)]²; this is necessary only. For the explicitly formal regime C_B=n, q_B+1=t, d_B=1, the declared BK/header certificates fail both numerical tests for all ε,Q; there is no protocol-existence or inherent lower-bound claim; lemmas/parameter-feedback.md.

Source qualification: An adaptively ordinarily sound input admits TGen=Gen and a dummy trapdoor in BKPRV24 Definition 2.25; this removes a two-mode mismatch but does not supply adaptive black-box knowledge extraction for a batch chosen after the CRS; parameters.md.

Instantiation limitation for the unique-SNARG partial: If its fixed CRS-query marginals are pointwise dominated by M times the honest CRS distribution, output distance is at most 2q_B M α_B, so polynomial M and negligible errors imply L(R)∈P/poly by AMPS Lemma 3.1. With perfect completeness and full-support CRS, the same conclusion holds for arbitrary adaptive extraction after rejecting malformed lengths; lemmas/unique-snarg.md.

Parameter sufficiency diagnostic: For h=1−α−η and m=1−2μ both noticeable, q,k≥1 polynomial, √δ≤m h²/(100000qk³) suffices for Theorem 7.2 using ε≤min(h,m)/4 and Q=ceil(24k/h). An optional exact integer-Q criterion is proved for each fixed epsilon; lemmas/parameter-feedback.md.

Sampling qualification: The sparse-minimax advice can be chosen with an explicit power-of-two support size h, so row and coordinate sampling use bounded coins; this preserves non-uniformity and does not make advice uniform; lemmas/low-query-composition.md.

Reply-budget barrier: For strict-time black-box full-vector extraction for (R∨R)^{∧t}, negligible base completeness/extraction failures and noticeable gap, a capped prover's reply encoding has L≤3q_B C_B bits. L/t≤1/(8ln(2)) eventually implies L(R)∈P/poly; infinitely many balanced OR lengths imply ioP/poly. Hence L(R)∉ioP/poly forces q_B C_B/t>1/(24ln(2)) eventually. No round or adaptivity restriction; lemmas/reply-budget-barrier.md.

Inherited-certificate obstruction: Under that hardness premise, every padded inherited header count q=s(q_B+1), s≥1, together with the published δ_cert=√(2ln(2)C_B/t)+τ, fails both numerical tests: the 7.1 WI term exceeds 16/9 and the 7.2 WI term exceeds 480 whenever its first inequality holds. This is for all header thresholds, repetitions, epsilon and Q, but is not a lower bound on actual WI or on every coordinate extractor; lemmas/inherited-parameter-gap.md.

Correction to the earlier quantitative positive range: γ>4b+12e implies γ>b, so increasing the polynomial batch size makes q_B C_B=o(t); the reply-budget barrier rules out that range for hard R. The formal construction's inequalities remain correct and provide no hard-language instantiation; lemmas/low-query-composition.md and lemmas/reply-budget-barrier.md.

Restricted positive composition: In addition to full-vector input knowledge, assume a strict-time black-box extractor E_C(Y,j) with the same threshold/failure for one requested coordinate, fixed branch-local rewind indices independent of Y,j, and q_C+1≤B n^a t^b. Under C_B≤A n^c t^{1−γ}, d_B+1≤D n^d t^e, η_B≤1/2, negligible α_B,μ_B, and γ>4b+12e, the header protocol meets both Theorem 7.2 inequalities with q=8(q_C+1). This is S1a for that extra extraction structure, not a conversion from arbitrary full-vector extraction; lemmas/coordinate-composition.md.

Restricted non-interactive specialization: Fully non-adaptive coordinate CRS queries with q_C≤n give k=2, T=max(1,ceil((c+8)/γ)), q=8(q_C+1), Q=768 and M=1509949440√3 A^{1/4}; every power-saving γ>0 then suffices; lemmas/coordinate-composition.md.

Abstract indexed-trapdoor model check: With negligible quantitative CRS test difference ν_B and accepted-proof extraction failure κ_B, n fixed queries per requested index give μ_C≤min(1,(1/2+ν_B+κ_B)^n); all t blocks give full-vector η_B=1/2, q_B=nt, μ_B≤min(1,t(1/2+ν_B+κ_B)^n), and ordinary soundness≤ν_B+κ_B. This verifies the extraction-model subclass and composition, not a concrete implementation or a new necessity result for seBARGs; lemmas/coordinate-composition.md, BKPRV24 Definitions 2.24/B.3.

Locality caution: Full-vector extraction does not generically imply a t-fold reduction in queries for one coordinate. The nonzero-point polynomial-evaluation example proves this for abstract oracles only, with no BARG or S1 impossibility claim; lemmas/coordinate-composition.md.

Published module-level example, conditional on the source construction’s LWE hypothesis: Döttling–Malavolta–Paneth 2026/003 Definition 6 supplies q_C=n fixed indexed-CRS queries and q_B=nt full-vector queries, with error ≤t(5/8)^n eventually, perfect completeness and γ=1 compression. The coordinate header composition has k=2, q=8(n+1), first left side 25/32 and second <1/16+M/n. This is a construction-definition match, not a software audit or a new hardness-necessity theorem; lemmas/dmp-instantiation.md.

Stronger reply-budget constant: under the same general full-vector assumptions, L(R)∉ioP/poly forces q_B C_B/t>961/(6144ln(2)) eventually at balanced lengths; lemmas/reply-budget-barrier.md, §6.

Input augmentation: ignored verifier-masked majority leak bits on C₀ balanced blocks preserve completeness, ordinary soundness, strict-time black-box knowledge threshold, negligible extraction failure and power-saving compression up to doubling prover communication. An interactive prefix adds one pair; CRS/proof augmentation remains non-interactive and one pair. Fully non-adaptive CRS extraction is preserved; generic interactive weak non-adaptivity is not asserted; lemmas/masked-majority-obstruction.md, §§1–2.

Actual distinguishing floor: for an input-binding R and two distinct valid OR inputs, every Figure 3.1 header distribution for the augmented input has efficient distinguishing advantage at least (1/2)√(C₀/t), independently of its auxiliary witness correlations; lemmas/masked-majority-obstruction.md, §3.

Scoped inherent obstruction: under L(R)∉ioP/poly, every inherited full-vector header extractor for the augmented input fails both numerical tests, with the 7.1 WI term above 31/(36√ln(2))>1 and the 7.2 term above 850. This uses actual distinguishing distance and any full-vector input extractor, but does not rule out cheaper requested-coordinate extraction; lemmas/masked-majority-obstruction.md, §4.

Restricted direct non-interactive composition: An adaptively indexed single-proof extractable compressing BARG has a Figure 3.2 AS-mode argument for R∨R with k=1, q=n, η=1/2, eventual μ=(5/8)^n, α≤α_B+ν_C and δ=4√(A n^c t^{−γ}). With T=ceil((c+8)/γ), Q=48, ε=1/8, the two left sides are ≤13/16 and <1/16+368640 A^{1/4}/n. Both satisfy 7.2. This is an extra input structure, not a conversion from general fixed-input oracle extraction; lemmas/ni-coordinate-composition.md.

Source-construction match for the preceding claim: DMP 2026/003 provides the adaptive indexed guarantee under its LWE assumption, with perfect indexed completeness, γ=1 and first numerical left side 3/4. This is a composition check, not a new necessity theorem for the already stronger model; lemmas/ni-coordinate-composition.md.

Restricted computationally unambiguous SNARG consequence: computational unambiguity against non-uniform PPT implies negligible maximum honest accepted-proof disagreement χ, hence honest transcript SD≤2α_B+χ. With fully non-adaptive strict-time black-box CRS extraction, the direct k=1 tuple δ=2α_B+χ+2^{−n} meets both 7.2 inequalities. No statistical uniqueness or 2^{proof length} simulator is claimed; lemmas/unambiguous-snarg.md.


Exact reply-alphabet bound: each capped reply, including failure and empty strings, has an optimal C_B+1-bit individual fixed-width encoding. For every inverse-polynomial r∈(0,1), hard L(R) forces q_B(C_B+1)/t>(1−r)^2/(2ln(2)) eventually at balanced lengths. The scoped masked-majority inherited-strategy gaps improve to >3/2 and >1900; lemmas/reply-budget-barrier.md §7 and lemmas/masked-majority-obstruction.md §5. This is not an optimal whole-sequence encoding or a coordinate-query lower bound.


Shared-query readout limitation: if a coordinate extractor's whole oracle strategy is independent of j and every readout is efficiently computable from the same sampled coins/view, all t coordinates can be extracted with the same q_C queries and failure≤tμ_C. With negligible μ_C this inherits the exact full-vector product barrier and the actual inherited-strategy gaps. Equality of query marginals or fixed rewind indices alone does not meet this normal form; lemmas/shared-query-readout.md.


Weaker-hardness extension: under L(R)∉P/poly alone, infinitely many balanced lengths with two distinct yes-inputs violate the inherited masked-majority header strategy's 7.1 inequality by the same >3/2 term. Thus its constant-round test cannot pass eventually. This is still not an all-extractor or all-transformation refutation; lemmas/masked-majority-obstruction.md §6.


Restricted uniform-setup necessity: a uniformly sampled adaptive indexed-trapdoor single-proof compressing BARG for (R∨R) batches, with negligible accepted-but-invalid extraction/completeness and index-hiding errors, implies ordinary OWFs if L(R)∉ioP/poly. The tagged setup function has eventual distributional inversion error>2^{−21}; its proof uses synchronized conditional inversion and public honest-transcript recovery, not generic oracle extraction. This supplies a conditional derivation of a related BK Appendix B assertion without claiming first priority or an unconditional necessity theorem; lemmas/indexed-standard-owf.md.


Entropy-rate reply-budget theorem: under the general full-vector assumptions and L(R)∉ioP/poly, q_B(C_B+1)/t>1−ε eventually at balanced lengths for every fixed inverse-polynomial ε∈(0,1). The exact per-bit entropy bound replaces Pinsker. For the masked-majority family, query counts≥1 strengthen the inherited-strategy gaps to >√5>2 and >12000; the constant-round obstruction also holds infinitely often under L(R)∉P/poly. The identity mapping at L=t shows the universal length-only compression boundary, not optimality of every extractor or a refutation of S1; lemmas/entropy-reply-budget.md.


Restricted gap-sensitive coordinate composition: with the same cheap coordinate interface and schedule restriction, 1−η_B≥g=A_g n^{−h}t^{−u}, negligible α_B,μ_B, and γ>4b+12e+8u suffice for Theorem7.2. The derived tuple is α_B,(1+η_B)/2,((1+μ_B)/2)^8+28·2^{−(n+12)},8(q_C+1),d_B+1,3√U. For ε=g/16,Q=ceil(96k/g), the first bound is1−g/4<1−ε and second<9/16<1−ε eventually. A CRS/proof input has k=2 and sufficient conditionγ>4b+8u. This extends the constant-gap restricted result and remains an additional-structure U3 claim; lemmas/gap-sensitive-coordinate.md.


Information-only tightness check: for every fixed ρ∈(0,1),ζ>0 and all sufficiently large t, there is a deterministic floor(ρt)-bit encoding whose mean one-coordinate statistical distance is greater than g^{−1}(ρ)−ζ. This matches the entropy bound asymptotically by a random-covering argument; the encodings may require exponential-size codebooks and do not assert efficient BARGs, an all-extractor lower bound, or an S1 refutation; lemmas/entropy-reply-budget.md §5.


Adaptive setup-query limitation for the direct unique/computationally unambiguous one-pair SNARG class: arbitrary adaptive root extraction has output distance≤q(2α_B+χ)+sum_iν_i, using the i-th all-P₀-run query marginal and the efficient independent two-proof disagreement test. Computationally indistinguishable query marginals imply L(R)∈P/poly. Under L(R)∉ioP/poly, some test gap exceeds1/(4q) eventually at balanced lengths. No WNA conversion or general BARG impossibility is asserted; lemmas/adaptive-crs-query.md.


Abstract root-query separation, with no NP argument claim: a private O(n)-size START/READ interface allows an adaptive2-query algorithm to recover hidden w always, whereas every fixed q-query list succeeds on uniform hidden k,w with probability≤min(1,(q+1)/2^n). Thus generic behavior-preserving normalization to one-round branch-local WNA needs exponential queries. This does not exclude a protocol-specific alternative extractor or prove a BARG impossibility; lemmas/root-query-separation.md.


Unpadded inherited-query refinement: if the header extractor's first attempt completes a full-vector E_B call and its actual uniform worst-case bound is q_H, then truncating E_B after q_H−1 queries preserves full-vector knowledge soundness. The actual masked-majority gaps>√5 and>12000 therefore apply with q_H, independently of dummy padding or early halting in later attempts. No coordinate-only or all-extractor lower bound is claimed; lemmas/masked-majority-obstruction.md §7.


Equivalent inherited-strategy privacy budgets: for v=1−ε−2μ>0 and d₀=(1/2)√ρ, the actual floor exceeds Theorem7.1's necessary δ ceiling by a factor>√5/v and Theorem7.2's ceiling by a factor>(12000/v)²>144000000 whenever its first test holds. This is a direct rearrangement of the checked actual-gap inequalities, including actual unpadded q; no all-extractor conclusion; lemmas/masked-majority-obstruction.md §8.


Restricted one-query indexed refinement: the additional adaptive indexed-trapdoor single-proof class for R∨R has an AS-mode argument with k=1,q=1,η=3/4,μ≤min(1,1/4+κ),α≤min(1,α_B+ν_C),δ=2^-42 ifρ≤2^-90. The single fixed root query is WNA; withQ96,ε1/32, the7.2 left sides are≤15/16 and≤117/128, against31/32. Output error is constant; negligible input full-vector error is available via nt queries. No generic extraction-interface conversion or unrestricted necessity result; lemmas/constant-indexed-budget.md.
