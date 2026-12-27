VERDICT: UNKNOWN

Highest rung reached: **U3**, for explicitly restricted extraction classes and unique/unambiguous SNARGs. S1 and unrestricted S1a remain unproved and unrefuted.

The general result is **U2**. The [BKPRV24 header embedding preserves strict-time black-box knowledge extraction](lemmas/header-extraction.md), with

`η=η_B+θ(1−η_B)`, `μ≤[1−θ(1−μ_B)]^s+binom(s,2)2^{−ℓ}`,

`q=s(q_B+1)`, `k=d_B+1`, `α=α_B`.

Under `L(R)∉ioP/poly`, the [entropy-rate reply bound](lemmas/entropy-reply-budget.md) proves

`q_B(C_B+1)/t>1−r`

eventually at balanced lengths, for every fixed inverse-polynomial r∈(0,1). It applies to arbitrary adaptive full-vector extractors. Consequently the inherited full-vector extractor cannot meet either AMPS test using the published compression/WI certificate. A [masked-majority augmentation](lemmas/masked-majority-obstruction.md) strengthens this to an actual distinguishing floor, independent of the header advice: every inherited full-vector strategy has its 7.1 WI term above **√5>2**, and its 7.2 term above **12000** whenever the first inequality holds. This excludes that strategy; a different coordinate extractor can evade it. It is not a refutation of unrestricted S1a.

The positive restricted results are:

- An additional cheap requested-coordinate extractor, with the stated branch-local fixed-schedule property, yields S1a through Theorem7.2. With `C_B≤A n^c t^{1−γ}`, `q_C+1≤B n^a t^b`, `k≤D n^d t^e`, and gap `1−η_B≥g=A_g n^{−h}t^{−u}`, the sufficient condition is **γ>4b+12e+8u**. The [gap-sensitive theorem](lemmas/gap-sensitive-coordinate.md) gives all parameters and verifies both inequalities with `ε=g/16`, `Q=ceil(96k/g)`. For CRS/proof inputs its header has **k=2**.
- Adaptive indexed-trapdoor single-proof extraction gives a [one-query AS-mode composition](lemmas/constant-indexed-budget.md) with **k=1,q=1** under **C_B/t≤2^-90**. It uses η=3/4,δ=2^-42 and constant μ≤1/4+κ. The7.2 left sides are≤15/16 and≤117/128, against31/32. The n-query variant retains negligible output failure. Döttling–Malavolta–Paneth2026/003 supplies the stronger interface **under its existing LWE assumption**; this remains a construction-definition check.
- [Unique](lemmas/unique-snarg.md) or [computationally unambiguous](lemmas/unambiguous-snarg.md) SNARGs meet Theorem7.2 directly with **k=1** if their strict-time black-box CRS-query extractor is fully non-adaptive. No all-NP instantiation satisfying all these extra conditions was verified.

A separate [conditional necessity proof](lemmas/indexed-standard-owf.md) gives ordinary OWFs in the **uniform adaptive indexed single-proof model** under `L(R)∉ioP/poly`. This verifies a conditional form of the related BK AppendixB assertion, with no first-priority claim. It does not turn a generic rewinding extractor into that stronger interface.

For the unique/unambiguous class, an [adaptive query audit](lemmas/adaptive-crs-query.md) also rules out extraction whose query CRS marginals all remain computationally indistinguishable from honest setup. It does not rule out other query distributions.

The unresolved step is general cheap coordinate extraction, a privacy amplification that preserves the required knowledge parameters, or an obstruction covering every possible derived extractor. The [proof](proof.md), [source/parameter table](parameters.md) and [claim scopes](claims.md) record the details. No verified prior settlement was found within the disclosed, incomplete search coverage.

The problem and proposed implication are those of Arnon, Mazor, Pass and Silbak, Section1.3 of ePrint2026/682. Only the scoped partial arguments above are claimed here.

ANSWER: UNKNOWN
