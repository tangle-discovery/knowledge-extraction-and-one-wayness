---
kind: process
---

# Partial composition and the unresolved general implication

S1 and unrestricted S1a remain UNKNOWN. The general results below preserve knowledge through the BKPRV24 header and prove an inherent obstruction to inheriting a full-vector extractor. Positive restricted compositions use cheaper requested-coordinate extraction or computationally unambiguous SNARGs with fixed CRS queries. The full refutation gate would have to exclude every suitable derived extractor; that is not proved.

## Source control and parameter map

The [source table](parameters.md) gives the exact hypotheses, versions, PDF hashes, equations and notation. Instantiate the batch relation with `S=R∨R`. A primitive for NP must supply this relation through a witness-preserving NP encoding; all bounds are evaluated on that encoding. An arbitrary language reduction is not assumed to preserve query exponents.

| Quantity | Input batch protocol | Header protocol and AMPS parameter |
|---|---|---|
| Relation | `S^{∧t}` | `S=R∨R` |
| Prover communication | `C_B=ρt`; total prover bits | Privacy certificate uses `ρ=C_B/t`, not `C_B/(tm)` |
| Completeness error | `α_B` (BKPRV24 calls this δ) | `α=α_B` |
| Knowledge threshold | `η_B` | `η=η_B+θ(1−η_B)` |
| Extraction failure | `μ_B` | `μ≤[1−θ(1−μ_B)]^s+binom(s,2)2^{−ℓ}` |
| Full-vector oracle queries | `q_B` | `q=s(q_B+1)` |
| Verifier/prover pairs | `d_B` | `k=d_B+1` |
| Honest privacy | No input privacy required | `δ>√(2ln(2)C_B/t)+τ` |
| Honest prover | Polynomial size | Non-uniform sparse-minimax advice retained |
| Extractor shape | Arbitrary strict-time black-box | General knowledge preserved; WNA needs the stated schedule restriction |

AMPS 7.1 requires constant k, full CWI, `α+η<1−ε` and `2μ+2kq^{k+1}δ<1−ε`, under `L(R)∉P/poly`. It gives ioAI-OWFs. AMPS 7.2 requires honest CWI, a weakly non-adaptive extractor, `α+η+12k/Q<1−ε` and `2μ+80qkQ²√δ<1−ε`, under `L(R)∉ioP/poly`. It gives AI-OWFs. Ordinary soundness alone supplies none of the knowledge parameters.

## Instrumented interactive header

The [header lemma](lemmas/header-extraction.md) gives the full state argument. The honest prover samples a valid auxiliary vector and witnesses from D, samples j, and sends the auxiliary statements and j before the batch interaction. The verifier replaces position j by its actual target x. The auxiliary witnesses remain private.

The extractor samples an ignored nonce and receives a header. Averaging acceptance over the resulting fixed private residual states shows that outer acceptance above `η_B+θ(1−η_B)` gives more than θ mass of states whose base acceptance exceeds η_B. Each such state is a polynomial-size non-uniform batch prover, even when its conditioning event is rare; no efficient conditional sampler is assumed.

Run E_B on the fixed resulting batch Y. Translate every base transcript prefix to its outer prefix with that nonce and header, preserving the associated private prover state and the source oracle's lookup rule. Validate the extracted vector and project position j. Repeat exactly s times. A nonce collision has probability at most `binom(s,2)2^{−ℓ}`. This proves every parameter in the table, including strict time and the extra root query per attempt.

For `η_B≤1/2`, one convenient declared tuple uses

`η=3/4`, `s=8`, `ℓ=n+12`,

`μ=[(1+μ_B)/2]^8+28·2^{−(n+12)}<1/32`

once `μ_B≤1/4`. Negligible derived μ is unnecessary for the numerical theorems; increasing s would achieve it at its stated query cost.

Branch-local weak non-adaptivity is inherited when the base rewind indices depend only on lengths, t and pre-sampled coins. The fixed response circuits may recover Y from their selected header prefix. Public coins or one-round syntax alone do not establish that condition. An arbitrary root-query message that reads earlier replies on other root branches is excluded by the selected-prefix use in AMPS Lemma 4.5.

The [advice extension](lemmas/nonuniform-prover.md) carries the honest-prover circuit description as an auxiliary-input sampler index through the proof of AMPS 7.2. The verifier and extractor remain uniform and the extractor receives no honest-prover advice. This is explicitly a source-proof extension, not a quotation of the formal theorem.

## Privacy tuning and a genuine full-vector query barrier

BKPRV24's certificate is `√(2ln(2)C_B/t)+τ`, for arbitrary inverse-polynomial sparse slack τ. With `C_B≤A n^c t^{1−γ}`, increasing a fixed polynomial t can reduce it to any prescribed inverse polynomial. The advice size and sampling cost remain polynomial in n,t,m,1/τ; the sparse support can be a power of two, giving bounded-coin sampling. This does not make δ independent of q_B's growth in t.

The [reply-budget lemma](lemmas/reply-budget-barrier.md) applies compression/minimax to the full extractor's reply string, with the honest prover capped even on off-protocol messages. Sentinel encoding gives exactly

`L*=q_B(C_B+1)`.

A virtual sampler fixes extractor coins and emits these replies. Its minimax advice fools the one-attempt header extractor, so the pointwise AMPS Lemma 3.1 proof gives a circuit decider. This works for adaptive extractors and polynomial rounds; zero communication is treated separately.

The [entropy-rate refinement](lemmas/entropy-reply-budget.md) replaces Pinsker by `g(d)=1−H₂((1−d)/2)`. Mutual information and Jensen give `g(average coordinate SD)≤L*/t`. If L*/t≤1−r for inverse-polynomial r, put β=r²/64, sparse slack β/4 and θ=1−β/8. Eventually μ_H≤β/4, Δ_E≤1−7β/4 and

`2μ_H+Δ_E≤1−5β/4<1−β`.

The base gap keeps honest acceptance above the raised threshold. Thus hard L(R) forces `q_B(C_B+1)/t>1−r` eventually, for every such r. Balanced original lengths are tracked explicitly. At virtual length L*=t the identity encoding reveals every branch bit, so rate 1 is the boundary of the universal length-only argument. This is not a coordinate-query lower bound.

With the weaker valid constant `1/(24ln(2))`, the [published-certificate gap](lemmas/inherited-parameter-gap.md) already proves that every inherited `q=s(q_B+1)` fails both tests: the 7.1 WI term exceeds 16/9; if 7.2's first inequality held, its WI term would exceed 480. Those comparisons concern a sufficient upper certificate, not actual privacy.

## An actual-distance obstruction to the inherited strategy

The [masked-majority augmentation](lemmas/masked-majority-obstruction.md) makes the latter limitation inherent for an explicit augmented input. Use an input-binding version of R and an integer base communication bound C₀. Add C₀ majority bits on balanced coordinate blocks under a fresh uniform verifier mask, ignored by verification. Communication at most doubles. Internalizing the extra prefix on the unchanged batch input preserves η and strict black-box knowledge with at most 2q₀ queries and negligible nonce loss. The CRS/proof variant stays non-interactive, uses at most q₀ queries and has no knowledge loss.

For **every** header distribution, the efficient test `z_block xor r_j` has target-witness distinguishing advantage

`p_h=binom(h−1,floor(h/2))/2^{h−1}≥1/√(2h)`.

Uniform masks make the signed difference the same for every conditioned auxiliary witness vector, so advice correlations cannot cancel it. Hence actual `δ≥(1/2)√(C₀/t)`. The central-binomial bound is proved by induction, not only finite testing.

Use r=1/16 in the entropy-rate bound. With ρ=C₀/t, it gives `q_B(C₊+1)/t>15/16`, hence `q_Bρ>5/16`. Write m=q_B≥1 and q≥m+1. The actual floor then gives

`2kq^{k+1}δ>√5>2`.

If 7.2's first inequality holds, Q>12k and its WI term exceeds 12000. The key inequalities are `(m+1)²≥4m` and `(m+1)⁴≥16m²≥16m`; the final fourth-power ratio is exactly 414720/390625>1. These cover every inherited full-vector input extractor and all header thresholds, repetition settings, ε,Q. Under L(R)∉P/poly alone they force infinitely many violations of the constant-round test.

This is **not** a no-extractor theorem. In the non-interactive class, a supplied cheap coordinate extractor survives the augmentation and can satisfy the positive theorem below. Thus even this actual-distance result does not refute S1a.

## Positive composition from efficient requested-coordinate extraction

A [shared-query readout lemma](lemmas/shared-query-readout.md) narrows the escape route: if the whole oracle query strategy is independent of j and only the final readout uses j, one run supplies all t readouts with failure≤tμ_C and the same q_C. The full-vector barrier then applies. The positive class must use index-dependent query content or another strategy outside this normal form; fixed rewind indices are compatible with that dependence.

The [coordinate theorem](lemmas/coordinate-composition.md) assumes an extra uniform strict-time black-box routine E_C(Y,j) with the same threshold/failure for one requested coordinate. Its branch-local rewind indices are independent of Y,j; its response circuits may use them. Suppose

`C_B≤A n^c t^{1−γ}`, `q_C+1≤B n^a t^b`, `d_B+1≤D n^d t^e`,

`η_B≤1/2`, negligible α_B,μ_B, and `γ>4b+12e`.

Set

`β=γ/4−b−3e`, `T=max(1,ceil((a+3d+c/4+1)/β))`,

`t=2^{ceil(log₂(n^T))}`, `U=A n^c t^{−γ}`.

The full tuple is

`(α,η,μ,q,k,δ)=(α_B,3/4,[(1+μ_B)/2]^8+28·2^{−(n+12)},8(q_C+1),d_B+1,3√U)`.

With ε=1/8 and Q=384k, the first 7.2 left side is ≤27/32<7/8. The second is <1/16+M/n<7/8 eventually, where

`M=640·384²√3 B D³ A^{1/4}`.

The exponent is `b+3e−γ/4=−β`. For a CRS/proof input with fully non-adaptive coordinate queries q_C≤n, k=2 and every γ>0 works with T=max(1,ceil((c+8)/γ)), Q=768 and M=1509949440√3 A^{1/4}.

Replacing q_C by the full q_B gives an empty hard-language range: γ>4b+12e implies γ>b, and increasing polynomial t makes q_B C_B=o(t), contradicting the reply-budget theorem. The [formal calculation](lemmas/low-query-composition.md) is retained with this limitation. It is not a positive instantiation under the hardness premise.

## Direct non-interactive composition with adaptive indexed extraction

The stronger [adaptive-indexed theorem](lemmas/ni-coordinate-composition.md) handles a batch chosen after the CRS. It assumes XGen_j with negligible G-to-indexed setup difference ν and a single-proof trapdoor routine with negligible joint accepted-but-invalid failure κ, even for an adaptively chosen batch vector. These guarantees are not supplied by the general fixed-input oracle extractor.

Use Figure 3.2 exactly: AS mode correlates j with XGen_j; SH mode uses independent j,j′ and XGen_j′. The actual argument uses AS mode. Its extractor pre-samples n AS keys and trapdoors and makes n fixed root queries. Each trial succeeds with probability >1/2−κ. Statistical hiding in SH mode plus two explicit computational mode hybrids bounds AS honest-CWI advantage by `√(2ln(2)C_B/t)+τ+4ν`.

For `T=max(1,ceil((c+8)/γ))`, t the smallest power of two ≥n^T, U=A n^c t^{−γ}, and τ=√U, the declared eventual tuple is

`(α,η,μ,q,k,δ)=(α_B+ν_C,1/2,(5/8)^n,n,1,4√U)`.

Negligible setup errors are displayed before being absorbed into the inverse-polynomial δ. With Q=48 and ε=1/8 the two 7.2 left sides are ≤13/16 and <1/16+368640 A^{1/4}/n, respectively, against 7/8.

[Döttling–Malavolta–Paneth 2026/003](lemmas/dmp-instantiation.md) supplies this stronger interface under its existing LWE assumption, with α=0, γ=1 and first left side 3/4. The source bit-guessing index advantage incurs the explicit factor two. This is a construction-level composition check under the source’s existing LWE hypothesis. BKPRV24 Appendix B also states stronger-model hardness consequences; its displayed sketch invokes an OWF and does not prove that necessity step. We do not rely on that assertion; see the [source-necessity audit](review/necessity-audit.md).

A separate [uniform-setup necessity argument](lemmas/indexed-standard-owf.md) strengthens the consequence for this extra model to ordinary OWFs. It constructs one tagged setup function F so a hypothetical distributional inverter yields both a posterior mode test and public conditional trapdoor re-sampling on the same good lengths. The exact bounds are σ≤1/512, μ_pub≤8193/1048576 and 2μ_pub+Δ_H≤16385/524288<1/8. Public post-processing preserves SH statistical privacy, so the pointwise circuit proof gives ioP/poly on any infinite inversion set. Hence F is distributionally one-way and the standard equivalence gives an ordinary OWF. This conditional source-sketch completion is restricted to uniform single-proof indexed extraction; it is not a general black-box extractor conversion.

## Separate unique and computationally unambiguous SNARGs

For a generic CRS SNARG, the interactive header has k=2; no unrestricted parameter match is proved. The preceding indexed one-pair result requires its additional adaptive structure.

A different direct route needs no batching. The [unique-proof lemma](lemmas/unique-snarg.md) and its [computational-unambiguity extension](lemmas/unambiguous-snarg.md) assume fully non-adaptive strict-time black-box CRS queries. Running the honest prover on both witnesses gives an efficient unambiguity adversary, so its accepted-proof disagreement bound χ is negligible. Coupling on the same CRS gives honest transcript distance ≤2α_B+χ. Thus

`(k,α,η,μ,q,δ)=(1,α_B,η_B,μ_B,max(1,q_B),2α_B+χ+2^{−n})`.

Statistical perfect uniqueness has χ=0. Choose `g≤min(1/4,1−α_B−η_B)`, ε=g/4 and Q=ceil(48/g). The first left side is ≤1−3g/4<1−ε; eventually the second is ≤9/16<15/16≤1−ε. This proves restricted S1a, with the known uniqueness observation credited. It does not claim the efficient-enumeration simulator of statistical uniqueness under computational unambiguity.

No all-NP SNARG is verified against both unambiguity and the additional extractor condition. Pointwise polynomial domination of fixed extraction-CRS marginals by the honest measure would already force L(R)∈P/poly, so honest-key extraction is not a verified instantiation.

## What remains and how the calculations were checked

No general small coordinate extractor, knowledge-preserving full-CWI upgrade, or after-CRS adaptive extraction has been derived from S1's stated input. The [upgrade audit](review/upgrade-audit.md) identifies the precise missing conditional-response sampler in the public-coin proof upgrade; its published soundness analysis constructs an unbounded base prover, not the required PPT oracle prover. No all-extractor actual-distance lower bound or oracle with the required no-AI property refutes S1. The [Q diagnostic](lemmas/parameter-feedback.md) gives the necessary condition `δ<[(1−2μ)(1−α−η)²/(11520qk³)]²`, and a sufficient condition at the same scale up to an explicit constant; it closes no missing protocol hypothesis.

The [program](artifacts/check.py), [input](artifacts/constants.json) and [exact stdout](artifacts/check-output.txt) check rational margins, symbolic exponents, nonce bounds, binomial event counts, and polynomial/rational gap certificates. Each lemma gives a second analytical check. Finite event enumeration is distinguished from the universal induction and all-parameter factorization; no experiment is claimed to verify the cryptographic reductions. The archived output covers finite checks only.



## Coordinate composition beyond a constant knowledge gap

The restricted theorem in [gap-sensitive-coordinate.md](lemmas/gap-sensitive-coordinate.md) removes η_B≤1/2 as a constant-gap simplification. Let g=A_g n^{−h}t^{−u}≤1−η_B, with α_B negligible. Keep the same eight-attempt extractor: α=α_B, η=(1+η_B)/2, μ≤((1+μ_B)/2)^8+28·2^{−(n+12)}, q=8(q_C+1), k=d_B+1,δ=3√(A n^c t^{−γ}). Its schedule restriction and non-uniform prover handling are unchanged.

Set β=γ/4−b−3e−2u>0, T=max(1,ceil((a+3d+2h+c/4+1)/β)), and the smallest power-of-two t≥n^T. With ε=g/16,Q=ceil(96k/g), the first left side is≤1−g/4<1−ε, and the second is<1/16+M/n<9/16<15/16≤1−ε eventually, where M=6021760√3 B D³ A^{1/4} A_g^{−2}. The factor g^{−2} in Q² adds 8u to the sufficient compression-exponent threshold. A CRS/proof input still has k=2; its condition becomes γ>4b+8u. This remains U3 with an extra cheap coordinate extractor, and does not infer that extractor from E_B.


## Adaptive query restriction in the unambiguous-proof partial

The [adaptive setup-query audit](lemmas/adaptive-crs-query.md) gives an additional instantiation limitation. For arbitrary adaptive root CRS queries, let Q_i be the i-th query marginal in the all-P(x,w₀) run. The efficient test T(c) independently runs both honest provers and checks whether their proofs differ. Its honest probability is≤r=2α_B+χ. If ν_i is its positive probability gap between Q_i and honest setup, then

`SD(E^{P(x,w₀)}(x),E^{P(x,w₁)}(x))≤q r+sum_i ν_i`.

Both a first-disagreement coupling and a separate hybrid proof establish the bound for all polynomial q. If every query marginal is computationally indistinguishable from honest setup, the bound is negligible; AMPS Lemma3.1 then gives L(R)∈P/poly. Under L(R)∉ioP/poly, some pair and query index have ν_i>1/(4q) eventually at balanced lengths. Thus even adaptive extraction in this unambiguous-proof class needs an appropriate non-honest query distribution. General BARG proofs need not be unambiguous, so this does not close S1a. The exact finite648-case audit supplements the analytic proofs.


## Why one-round syntax does not supply the missing extractor shape

The [root-query separation](lemmas/root-query-separation.md) gives an elementary oracle-model check. A private O(n)-size interface returns a hidden key k on START and a hidden string w on READ(k). Two adaptive root queries always recover w. Any fixed list of q root queries, even with arbitrary final readout, succeeds on independent uniform k,w with probability at most min(1,(q+1)/2^n). This is an exponential query separation, with no computational assumption. The interface is not an NP argument of knowledge, so this is not a BARG lower bound. It only excludes a universal syntax-based normalization that preserves every adaptive algorithm's behavior. Additional NP protocol structure could still permit a different extractor.


The actual inherited-strategy gap also survives removal of padding. If q_H bounds the literal header extractor's true worst-case queries and its first attempt completes E_B's full-vector call, then E_B can be truncated after m=q_H−1 queries without changing it on any valid batch. Every such batch/prover execution is reachable through a fixed header and target coordinate. False batch inputs have no above-threshold prover when μ_B<1, so truncation preserves the full knowledge definition. The entropy-rate bound now applies directly to m, yielding the same >√5 and >12000 terms with q_H=m+1. This closes an actual-query-count issue within the inherited strategy; see [masked-majority-obstruction.md §7](lemmas/masked-majority-obstruction.md). It does not cover coordinate-only extraction.


Equivalently, let v=1−ε−2μ>0 and d₀=(1/2)√ρ be the actual header privacy floor. The required δ ceilings are D₁=v/(2kq^{k+1}) and D₂=[v/(80qkQ²)]². The proved lower bounds give d₀/D₁>√5/v>√5 and d₀/D₂>(12000/v)²>144000000, respectively. If v≤0 neither second inequality is possible. This is the explicit U2 privacy-error overrun factor for the inherited strategy, not a lower bound on the parameters of every possible coordinate extractor.


## One-query budget in the stronger indexed class

The [one-query refinement](lemmas/constant-indexed-budget.md) raises η to3/4 and retains constant output μ≤1/4+κ, which is enough for the quantitative theorem. It uses the same extra adaptive indexed setup/single-proof interface and actual AS-mode protocol. For power-of-two polynomial t with C_B/t≤2^-90, sparse slack2^-44 and eventualν≤2^-46 give privacy bound sqrt(2ln(2)ρ)+τ+4ν<3·2^-44<δ=2^-42, retaining all mode losses.

The tuple is k=1,q=1,α≤min(1,α_B+ν_C),η=3/4,μ≤min(1,1/4+κ),δ=2^-42. WithQ=96,ε=1/32, eventualα≤1/16 andκ≤1/32 give first lhs≤15/16<31/32, and second lhs≤9/16+45/128=117/128<124/128. The single root query is fully non-adaptive. For C_B≤A n^c t^{1−γ}, T=max(1,ceil(c/γ)),K=ceil((2^90 A)^{1/γ}), and the smallest power-of-two t≥K n^T giveρ≤2^-90 exactly. The extra interface also supports the original negligible full-vector error via nt queries. This improves only the restricted match; no generic E_B-to-indexed conversion is proved.
