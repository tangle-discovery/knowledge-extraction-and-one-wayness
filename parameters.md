---
kind: sources
---

# Source control and parameter dictionary

This is a mathematical restatement of the source hypotheses, with exact equations and short quotations. Longer prose is paraphrased. No unknown extractor bound is filled in by ordinary soundness.

## Verified versions

| Source | Version read | PDF SHA-256 | Relevant PDF pages |
|---|---|---|---|
| Arnon, Mazor, Pass, Silbak (AMPS), ePrint 2026/682 | April 7, 2026; 43 pages | `5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b` | 14: IA definition; 15: black-box model and knowledge; 16: WI; 35: Theorems 7.1 and 7.2 |
| Bitansky, Kamath, Paneth, Rothblum, Vasudevan (BKPRV24), ePrint 2023/754 | December 4, 2023; 70 pages | `bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5` | 4: tunability; 14: compression; 18: Theorem 3.1; 19: Figure 3.1; 20-23: WI proof; 24-26: non-interactive transformation; 28-29: upgrades |
| AMPS, ePrint 2026/2957 | November 19, 2026; 50 pages | `1591ba9532ebac9789066da93815b52b12fc44ccb1c91fe027e61f3d840b5839` | 5: Theorem 1.3 and footnote 4 |

The bytes were retrieved through Open Cryptology's copies at `https://opencryptology.org/<year>/<number>.pdf`; the direct ePrint PDF endpoints returned 403. The source is the authors' PDF, not the mirror's machine-transcribed HTML. The main theorem pages were rendered locally and inspected.

## The two lists to be composed

| Requirement | [AMPS, Section 7, printed p. 33, PDF p. 35](https://eprint.iacr.org/2026/682.pdf#page=35) | [BKPRV24, Theorem 3.1, p. 18](https://eprint.iacr.org/2023/754.pdf#page=18) |
|---|---|---|
| Relation | A relation `R` with the stated language hardness; protocol for `R ∨ R` | Any NP relation, here instantiate `S = R ∨ R`; batch relation `S^{∧t}` |
| Complexity assumption | 7.1: `L(R) ∉ P/poly`; 7.2: `L(R) ∉ ioP/poly` | None |
| Privacy | 7.1: full `δ-CWI`; 7.2: `δ-honest-CWI` | Honest-verifier statistical WI with error `O(√ρ)` |
| Soundness | Black-box strict-time `(η, μ)` knowledge soundness | Statistical or computational ordinary soundness is preserved; knowledge soundness is not stated |
| Extractor | `q` queries; in 7.2 weakly non-adaptive | No extractor in the theorem statement |
| Rounds | 7.1: constant `k`; 7.2: polynomial `k` | Original interaction plus one initial prover message |
| Honest prover | Definition 2.6 says a pair of PPT machines; non-uniform honest-prover extension must be justified separately | Polynomial-size circuits, generally non-uniform even from a uniform original prover |
| First inequality | 7.1: `α + η < 1 − ε`; 7.2: `α + η + 12k/Q < 1 − ε` | `α = α_B(λ,t)` |
| Second inequality | 7.1: `2μ + 2k q^{k+1} δ < 1 − ε`; 7.2: `2μ + 80qkQ²√δ < 1 − ε` | Certified WI bound can be taken as `√(2 ln(2) C_B(λ,t)/t) + τ`, with inverse-polynomial sparse-minimax slack `τ > 0` |
| Conclusion | 7.1: ioAI-OWFs; 7.2: AI-OWFs | A weak WI protocol, without either cryptographic conclusion |

AMPS's exact parameter phrases include “with a q-query extractor” and “the knowledge extractor is weakly non-adaptive”. BKPRV24 states “ΠWI is HVSWI with error O(√ρ).” These are different hypotheses.

## Compression, sparse advice, and tunability

BKPRV24 Definition 2.8, p. 14, sets

`C_B(λ,t) = ρ(λ,t) t`,

where `C_B` is the maximum **total prover communication**, in bits, on `t` instances of length `λ`. The denominator is `t`, not `t` times witness length. The formal Theorem 3.1 requires polynomial `t=t(λ)` and `ρ(λ,t)<1`.

The parameterized family used in Section 1.1, p. 4, has

`C_B(λ,t) ≤ t^{1−γ} p(m(λ))`

for a constant `γ>0` and a fixed polynomial `p` independent of `t`. For a prescribed inverse-polynomial WI target, this allows increasing polynomial `t` until `C_B/t` is sufficiently small. It does not give a bound on the extractor's growth in `t`.

Proposition 3.9 and the proof of Lemma 3.3, pp. 22-23, give the more useful certified bound

`Δ_BK(λ,t,τ) = √(2 ln(2) C_B(λ,t)/t) + τ`.

The sparse multiset has `Θ((λ+m)/τ²)` rows. Each row contains `t` instances and two witnesses per instance. The advice length is therefore `O(t(λ+2m)(λ+m)/τ²)`, with an unspecified absolute constant inherited from the sparse minimax theorem. Increasing accuracy costs advice and batch size, without increasing rounds. This is a tunable upper bound. Remark 3.11 gives a worst-case tightness example for its compression argument; it does not give a lower bound for every particular transformed protocol.

The Figure 3.1 header consists of `tλ + ⌈log₂t⌉` bits under fixed-length encoding. It is sent before the original batch interaction. This order permits ordinary non-adaptive soundness to suffice, and matters for knowledge extraction.

## Symbol dictionary

| These pages | BKPRV24 | AMPS |
|---|---|---|
| `S=R∨R` | Relation called `R` | Protocol relation `R∨R` |
| `λ` | Instance length `λ` | `n=|x|` for an instance of `S` |
| `m(λ)` | Witness length `m` | Polynomial witness bound |
| `t(λ)` | Number of batch coordinates `t` | Internal parameter of the constructed protocol |
| `C_B` | Maximum prover communication `ρt` | Not an extractor query count |
| `α_B` | Completeness error called `δ(λ,t)` | Constructed completeness error `α`; avoid confusing this `δ` with WI advantage |
| `β_B` | Ordinary soundness error called `ε(λ,t)` | Not `η` or `μ` |
| `(η_B,μ_B),q_B` | Additional specified knowledge assumption, absent from Theorem 3.1 | Input knowledge threshold, failure, and query bound |
| `Δ_BK + ξ` | Statistical WI upper bound plus positive margin `ξ` | A strictly larger distinguishing bound `δ`, as Definition 2.13 uses `< δ` |
| `d_B` | Batch interaction normalized to verifier/prover message pairs | `k=d_B+1` after the header, using an initial ignored verifier message if needed |

The header lemma now establishes `η=η_B+θ(1−η_B)`, `μ≤[1−θ(1−μ_B)]^s+binom(s,2)2^{−ℓ}`, and `q≤s(q_B+1)` for the nonce-normalized interactive template. Weak non-adaptivity is proved only with the statement-oblivious schedule restriction on the base extractor. No substitution of ordinary soundness for knowledge soundness is licensed by the sources.

## Non-interactive and upgrade qualifications

A CRS-based SNARG, viewed as an interactive protocol where the verifier samples and sends the CRS and the prover sends the proof, has `d_B=1`. Applying the interactive Figure 3.1 template gives two verifier/prover pairs: an ignored verifier message and the header, then the CRS and proof. Thus its normalized `k` is 2. This is distinct from BKPRV24's genuinely non-interactive Figure 3.2 transformation.

Theorem 3.12, pp. 24-26, uses `Gen,TGen`, CRS indistinguishability and somewhere soundness. Its statistical WI is in hiding mode; adaptive soundness is established in the other mode. For a general dual-mode input these modes cannot silently be identified. If the original input already has ordinary adaptive soundness, one may set `TGen=Gen` with a dummy trapdoor: CRS indistinguishability is then trivial and ordinary adaptive soundness implies somewhere soundness. The two modes coincide in that special case. This observation does not turn fixed-input black-box extraction into extraction for the after-CRS chosen batch vector; that knowledge issue remains separate.

Corollary 3.18, p. 28, is stated for public-coin **proofs**. It yields `2d` rounds and WI error `poly(λ)·ε + 2^{−Θ(λ)}`. It does not assert preservation of knowledge soundness. Corollary 3.19's computationally sound upgrade assumes OWFs. Using that assumption here would assume the desired hardness conclusion.

## A source correction to the original question’s incumbent summary

Theorem 1.3 of [AMPS, ePrint 2026/2957, PDF p. 5](https://eprint.iacr.org/2026/2957.pdf#page=5) specifically assumes no **non-uniform** `ε`-witness canonicalization with **computational** soundness for SAT. The preceding explanation says that this argument-soundness version does not need the derandomization assumption. Footnote 4 bounds prover communication by `(tε/k)^{1/(ck)}` for a universal `c>1` and constant `k`. Thus the incumbent's BARG consequence should not be described as invariably needing derandomization. Its additional non-canonicalization premise remains, and it does not settle S1.

## Restricted unique-SNARG substitution

The direct unique-proof route with a fully non-adaptive CRS-query extractor, proved in `lemmas/unique-snarg.md`, avoids the batching transformation. Its parameters are

`k=1, α=α_B, η=η_B, μ=μ_B, q=q_B, δ=2α_B+2^{−n}`.

Let `g(n)=1/p(n)≤min(1/4,1−α_B−η_B)`, `ε=g/4`, and `Q=⌈48/g⌉`. Then

`α+η+12/Q ≤ 1−g+g/4 = 1−3g/4 < 1−g/4`.

For all sufficiently large `n`, negligible `μ_B,δ` imply `μ_B≤1/32` and `δ≤(160q_BQ²)^{−2}`. Consequently

`2μ+80qQ²√δ ≤ 1/16+1/2 = 9/16 < 15/16 ≤ 1−ε`.

These are Theorem 7.2's two inequalities. Theorem 7.1's full-CWI hypothesis is not asserted for this CRS protocol; its use is unnecessary for this restricted result.

## Extractor-definition check

Definition 2.11 writes `V^(j)(tr)` without naming a global history argument. Its use in Lemma 4.5, PDF p. 23, Step 4, is explicitly `V^(j_i)(tr_<i)` along the selected branch. These pages therefore use selected-prefix response circuits. Fixing rewind indices alone does not make an arbitrary extractor weakly non-adaptive if its message contents inspect replies on other branches. The general-CRS extractor of a one-round SNARG need not qualify. The restricted result assumes its CRS-query sequence is fully non-adaptive.

## Earlier formal calculation: empty under the hard-language premise

This paragraph concerns the old full-vector q_B calculation, not the current positive q_C theorem. The reply-budget bound below rules out its hard-language range.

For the bounds `C_B≤A n^c t^{1−γ}`, `q_B+1≤B n^a t^b`, and `d_B+1≤D n^d t^e`, the verified restricted theorem requires `γ>4b+12e` in addition to the extractor-shape assumption. It sets `β=γ/4−b−3e`, `T=max(1,⌈(a+3d+c/4+1)/β⌉)`, the smallest power-of-two `t≥n^T`, and `δ=3√(A n^c t^{−γ})`. The resulting left sides of Theorem 7.2 are bounded by `27/32` and `1/16+M/n`, respectively, against right side `7/8`, with `M=640·384²√3 B D³ A^{1/4}`. See the complete proof in `lemmas/low-query-composition.md`.

The restriction is stronger than BKPRV24's power-saving compression alone. It is not part of the input assumption of unrestricted S1. The published compression/WI upper bound gives no universal lower bound excluding other parameter settings.

## Compatibility after eliminating Q

Writing `h=1−α−η`, Theorem 7.2 necessarily requires

`δ < [(1−2μ)h²/(11520 q k³)]²`.

The [parameter-feedback lemma](lemmas/parameter-feedback.md) derives this strict necessary condition, including the preceding epsilon-dependent condition, and gives exact all-Q failure comparisons for a formal parameter regime. These comparisons concern declared upper-bound certificates, not an actual lower bound on WI or optimal extraction.

The compatibility diagnostic also proves an explicit sufficient condition: with `h=1−α−η`, `m=1−2μ` both noticeable, `√δ≤m h²/(100000qk³)` suffices. Thus the necessary and sufficient scales differ only by an explicit absolute constant, subject to inverse-polynomial margins. An optional integer-Q convention is analyzed exactly. The sparse-minimax support can be taken to a power of two, with explicit bounded-coin sampling as proved in the restricted-composition page.

## Reply-budget lower bound and the all-parameter inherited gap

The new analysis of the extractor-reply mapping uses `L=q_B[C_B+ceil(log₂(C_B+1))+1]≤3q_B C_B`, with a capped honest prover. BKPRV24 minimax applied to this efficient virtual sampler, followed by AMPS Lemma 3.1, proves that `L(R)∉ioP/poly` requires `q_B C_B/t>1/(24ln(2))` eventually at balanced OR lengths. This is proved in `lemmas/reply-budget-barrier.md`; no OWF premise is used.

For `ρ=C_B/t<1`, the inherited `q=s(q_B+1)`, `s≥1`, and the published `δ_cert=√(2ln(2)ρ)+τ` then have Theorem 7.1's WI term strictly above `16/9`. Theorem 7.2's first inequality forces `Q>12k`, after which its WI term exceeds `480`. These comparisons hold for all outer thresholds, repetition counts, epsilon and Q, and are proved in `lemmas/inherited-parameter-gap.md`. They concern the certificate and inherited extractor, not an actual WI lower bound or every derived extractor.

In particular, the displayed formal range `γ>4b+12e` implies `γ>b` and falls inside the reply-budget obstruction. Its positive arithmetic must be read together with this fact: under the hard-language premise that range is empty. The direct unique-SNARG consequence has no such query/compression hypothesis and remains separately scoped.

## Additional coordinate-extraction dictionary and positive restricted match

`E_C(Y,j)` is an **additional** oracle extractor returning a witness for `Y_j` with the base threshold/failure guarantee. Its query bound `q_C` is not the full-vector bound `q_B`. Replacing only the header extractor's full-vector call by this routine gives `q=s(q_C+1)`; the other exact header parameters remain unchanged. The response circuits recover Y and j from the selected header prefix, while rewind indices must be independent of Y and j.

For `q_C+1≤B n^a t^b`, `C_B≤A n^c t^{1−γ}`, `d_B+1≤D n^d t^e`, and `γ>4b+12e`, the positive parameter calculation applies to this coordinate count and meets Theorem 7.2. This range is not ruled out by the full-vector reply-budget barrier, because the coordinate routine depends on the selected position. The full-vector extractor can still have q_B as large as t q_C.

For the abstract indexed-trapdoor non-interactive subclass: ν_B bounds the acceptance-test difference between Gen and TGen_j; κ_B bounds accepted-proof extraction failure under TGen_j. With h_B=1/2+ν_B+κ_B, n independent indexed CRS queries give q_C=n and failure min(1,h_B^n). Running all t blocks gives η_B=1/2, q_B=nt and μ_B=min(1,t h_B^n), with ordinary soundness at most ν_B+κ_B. These quantities are retained explicitly; no mode is assumed statistically identical. The interactive header construction then has k=2, q=8(n+1), Q=768, T=ceil((c+8)/γ) (at least 1), and the same verified 27/32 and 1/16+M/n margins. See `lemmas/coordinate-composition.md` for scope, proof and prior-work attribution.

## Published module-level match

[Döttling–Malavolta–Paneth 2026/003, Definition 6](https://opencryptology.org/2026/003.pdf#page=11), SHA-256 `8e20a8aed341ef3f77f3e2af4ef54f41127cecc8f3684a5fa8657636b7da704a`, provides the indexed-trapdoor interface under its LWE hypothesis. Its security λ is our n; its witness length n is our m(n); its batch count m is our t; its verification time t is our T_M. Index-hiding bit advantage ν_idx yields acceptance difference 2ν_idx. The extracted local failure is (1/2+2ν_idx+κ)^n, bounded eventually by (5/8)^n, and full-vector failure by t times that. Perfect completeness and C_B≤A n^c give γ=1, k=2, q=8(n+1), T=max(1,ceil(c+8)), Q=768, ε=1/8, with left sides 25/32 and <1/16+M/n. See `lemmas/dmp-instantiation.md`.

## Actual-distance match for masked-majority augmentation

The reply-budget argument also gives `q_B C_B/t>c₁=961/(6144ln(2))`: use θ=255/256, τ=1/256, eventual μ_B≤1/4096, and get `2μ_H+Δ_E≤514303/524288<63/64`. See the strengthened section of `lemmas/reply-budget-barrier.md`.

The augmented protocol in `lemmas/masked-majority-obstruction.md` sends C₀ majority bits on balanced blocks under a fresh uniform verifier mask. It has C₊≤2C₀ and actual honest distinguishing floor δ≥(1/2)√(C₀/t) for every Figure 3.1 advice distribution. Its input knowledge parameters stay η₊=η₀, μ₊≤μ₀+binom(q₀,2)2^{−ℓ}, q₊≤2q₀ in the interactive prefix form, with one added pair; a CRS/proof input stays one pair and has η₊=η₀, μ₊=μ₀, q₊≤q₀. Both retain the power-saving coefficient up to a factor two. The resulting header has k=d₀+2 in the interactive prefix form, or k=2 for the CRS/proof form. With inherited full-vector extraction, both numerical tests fail for every ε,Q and every header threshold/repetition setting. This is a scoped inherent obstruction and does not exclude a different coordinate extractor.

## Direct non-interactive adaptive-indexed match

For the additional adaptive single-proof indexed extractor, use Figure 3.2 exactly: SH key has independently sampled j,j′ and XGen_j′; AS key uses XGen_j at its displayed target position. The actual argument uses AS mode. Adaptive indexed extraction error κ gives ordinary AS soundness ≤κ and n fixed root queries give knowledge η=1/2, μ≤(1/2+κ)^n≤(5/8)^n eventually. Completeness is ≤α_B+ν_C, or 0 for DMP’s perfect indexed completeness. The SH statistical bound plus two mode hybrids gives advantage <3√U+4ν, eventually <δ=4√U. With k=1,q=n,Q=48,ε=1/8,T=max(1,ceil((c+8)/γ)), both inequalities are ≤13/16<7/8 and <1/16+368640 A^{1/4}/n<7/8. This uses a stronger adaptive indexed guarantee absent from arbitrary fixed-input oracle extraction; `lemmas/ni-coordinate-composition.md`.

## Computational unambiguity extension

The direct one-pair SNARG result also holds under computational unambiguity. Let χ be the negligible maximum honest accepted-proof disagreement probability, negligible by a non-uniform maximizing adversary running both honest provers. Replace only δ by `2α_B+χ+2^{−n}` and pad q to max(1,q_B). The same g,ε,Q and the same 9/16 versus 15/16 calculation apply. This proves pairwise honest transcript WI, not statistical uniqueness or the efficient-enumeration simulator of AMPS 2026/2956 Lemma A.3. See `lemmas/unambiguous-snarg.md`.


## Exact reply-alphabet refinement

Use L*=q_B(C_B+1), encoding failure as 0 and each message as sentinel 1 followed by its bits, in C_B+1 fixed-width bits. For each inverse-polynomial r∈(0,1), the hard-language premise forces L*/t>(1−r)^2/(2ln(2)) eventually. With r=1/256, C₊+1≤3C₀ in the masked-majority family gives the improved actual gaps >3/2 and >1900, against right sides <1, for the same inherited full-vector strategy. See reply-budget-barrier.md §7 and masked-majority-obstruction.md §5. No all-extractor impossibility is claimed.


## Restricted uniform-setup necessity refinement

For uniform adaptive indexed single-proof extraction, the constructed tagged setup function F has eventual distributional inversion error>e₀=2^{−21} for every efficient inverse under L(R)∉ioP/poly. A counterfactual e₀-inverse has each conditional-tag error≤2e₀=2^{−20}; the posterior test gives mode distance σ≤1/512 eventually on its good lengths. The public honest-transcript recovery failure is≤1/256+1/512+2^{−20}+1/512=8193/1048576, and its output distance is≤1/64. Thus 2μ_pub+Δ_H≤16385/524288<1/8. This gives pointwise deciding circuits on any infinite inversion set, a contradiction. It is an ordinary-OWF necessity argument for the stronger uniform model, not an unconditional new q=1 AoK tuple. See lemmas/indexed-standard-owf.md for the function, length normalization, source attribution and full proof.


## Strongest general rate and inherited gap

The entropy-rate refinement gives `q_B(C_B+1)/t>1−ε` eventually for every inverse-polynomial ε∈(0,1), under L(R)∉ioP/poly. Its exact compression function is g(d)=1−H₂((1−d)/2); with β=ε²/64, the one-attempt header has η_H=1−β(1−η_B)/8, μ_H≤β/4 eventually, q_H=q_B+1,k=d_B+1,α_H=α_B and extractor-output distance≤1−7β/4. Thus2μ_H+Δ_E≤1−5β/4<1−β. This is the circuit-contradiction device used to derive the lower bound, not a positive S1a parameter tuple.

For the masked-majority family choose ε=1/16, so q_Bρ>5/16,ρ=C₀/t. The honest distinguishing floor plus q≥q_B+1 and q_B≥1 gives the 7.1 WI term>√5>2. If7.2's first inequality holds, its WI term>5760√2·5^{1/4}>12000; the fourth-power ratio to12000 is414720/390625>1. These strengthen all earlier conservative constants, with exactly the same inherited-strategy scope. See lemmas/entropy-reply-budget.md.


## Shrinking knowledge-gap refinement

For the extra coordinate interface with gap lower bound g=A_g n^{−h}t^{−u}≤1−η_B, the sufficient exponent condition is γ>4b+12e+8u. Set β=γ/4−b−3e−2u, T=max(1,ceil((a+3d+2h+c/4+1)/β)),t the smallest power-of-two≥n^T. The tuple is α_B,(1+η_B)/2,((1+μ_B)/2)^8+28·2^{−(n+12)},8(q_C+1),d_B+1,3√(A n^c t^{−γ}). With ε=g/16,Q=ceil(96k/g), the exact first bound is1−g/4<1−g/16, and the second is≤2μ+6021760√3 B D³ A^{1/4} A_g^{−2}/n<9/16<15/16≤1−ε eventually. The SNARG/header k remains2 and the exponent condition simplifies to γ>4b+8u. See lemmas/gap-sensitive-coordinate.md; this is a restricted composition, not a full-vector-to-coordinate conversion.


## Adaptive query audit for unambiguous SNARGs

This is a limitation on instantiation, not a positive AMPS7.2 tuple. Put r=2α_B+χ, and let Q_i be the i-th root-key marginal in the P(x,w₀) extraction run. For the efficient disagreement test T(c)=[P(c,x,w₀)≠P(c,x,w₁)] with independent coins, define ν_i=max(0,Pr_{Q_i}[T]−Pr_G[T]). Then the extractor output distance is at most q r+sum_i ν_i, for arbitrary adaptive CRS queries. Hence computationally indistinguishable query marginals also imply P/poly here; pointwise density domination is not needed for that distinct proof. The pointwise circuit test is2μ+q r+qν_max≤1/2. Under not-in-ioP/poly it eventually fails; once2μ,qr≤1/8, some ν_i>1/(4q). Full scope and two analytic checks: [adaptive-crs-query.md](lemmas/adaptive-crs-query.md).


## Oracle-model check on the one-round shape inference

For the abstract START/READ interface in [root-query-separation.md](lemmas/root-query-separation.md), q_adaptive=2 succeeds with probability1. Every branch-local weakly non-adaptive root strategy with q queries has average success≤min(1,(q+1)/2^n). Therefore retaining success≥2/3 on every interface requires q≥(2/3)2^n−1. No NP verifier, witness relation or knowledge-sound BARG is supplied by this example. It rules out only an unconditional black-box behavior-preserving normalization inference.


## Actual queries versus padded inherited counts

For a literal header extractor whose first attempt completes full-vector E_B, an actual query upper bound q_H gives a correct truncated full-vector input extractor with m=q_H−1. Every valid input/state can be installed by a fixed header; no false input has an above-threshold prover once μ_B<1. Applying the entropy-rate theorem to this m gives mρ>5/16 and q_H=m+1, so the inherited actual terms still exceed√5 and12000. Removing dummy calls or halting later trials early cannot improve these bounds. A coordinate-only extractor is outside this reduction. Proof: [masked-majority-obstruction.md §7](lemmas/masked-majority-obstruction.md).

For the direct unique-SNARG formula, take the polynomial query bound q_B≥1 without loss of generality. This makes every displayed reciprocal involving q_B defined; the unambiguity version already writes max(1,q_B). Padding a bound does not add an extraction assumption.


## Equivalent δ-budget gap table

Here is the inherited masked-majority result as an explicit δ-budget table. Use the actual inherited query bound q=q_H from [the unpadded reduction](lemmas/masked-majority-obstruction.md) and put

`d₀=(1/2)√ρ`, `v=1−ε−2μ`.

If v≤0, the second inequality of either target theorem is already impossible. Otherwise 0<v<1. The actual honest distinguishing advantage is at least d₀ for every header advice distribution.

| Target test | Necessary strict ceiling for δ at fixed parameters | Lower bound on d₀ divided by that ceiling |
|---|---|---|
| Theorem7.1 | D₁=v/(2kq^{k+1}) | d₀/D₁>√5/v>√5 |
| Theorem7.2, assuming its first inequality | D₂=[v/(80qkQ²)]² | d₀/D₂>(12000/v)²>144000000 |

The first row follows by dividing the already proved `2kq^{k+1}d₀>√5` by v. For the second, the proved `80qkQ²√d₀>12000` implies `d₀/D₂>(12000/v)²` by squaring positive quantities. The number144000000 is exactly `(12·1000)²=144·1000000`. Thus δ itself exceeds the necessary privacy ceiling by these named factors, rather than merely being in the wrong asymptotic class.

These comparisons include μ and ε in the unfavourable direction. The first7.2 test was used only through Q>12k, so no admissible Q, completeness threshold or extraction-failure tuning repairs this inherited strategy. All formulas refer to the augmented literal header and its full-vector first attempt; they do not bound δ or q for a different compiled protocol or a coordinate-only extractor.


## One-query indexed refinement with a fixed compression ceiling

Extra interface: uniform XGen_j independent of Y, event-mode gapν, and single-proof Ext with joint adaptive accepted-invalid errorκ after Y is chosen from the CRS. Select power-of-two polynomial t withρ=C_B/t≤2^-90. Sparse slackτ=2^-44 and eventualν≤2^-46 give sqrt(2ln(2)ρ)+τ+4ν<3·2^-44<δ=2^-42.

| Quantity | Exact declared value/bound |
|---|---|
| k,q | 1,1 |
| α,η | min(1,α_B+ν_C),3/4 |
| μ | min(1,1/4+κ) |
| δ | 2^-42 |
| ε,Q | 1/32,96 |
| First7.2 left side | ≤15/16<31/32 eventually |
| Second7.2 left side | ≤9/16+45/128=117/128<124/128 eventually |

Here80·96²sqrt(δ)=45/128 exactly, andκ≤1/32 givesμ≤9/32. For power saving, T=max(1,ceil(c/γ)),K=ceil((2^90 A)^{1/γ}), t the smallest power-of-two≥K n^T ensuresρ≤A K^-γ n^{c−γT}≤2^-90. This restricted AS-mode composition uses the non-uniform-prover extension. It supplies honest CWI and WNA, rather than full CWI or a general extractor conversion. See [constant-indexed-budget.md](lemmas/constant-indexed-budget.md).
