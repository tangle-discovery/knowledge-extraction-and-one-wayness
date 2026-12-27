---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":23,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":35,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# An actual privacy obstruction for inherited full-vector header extraction

This is a scoped transformation obstruction, not a refutation of S1 or unrestricted S1a. Unlike the earlier certificate gap, it uses an actual polynomial-time distinguishing event. It rules out the BKPRV24 header template **when knowledge extraction runs an input full-vector extractor and then projects its answer**. A different small coordinate extractor remains an escape, including the positive restricted class already proved.

## Claim and input scope

Use an input-binding NP relation `R′(x,(x,w))=R(x,w)`, so witnesses for two distinct inputs are disjoint. Its language is exactly L(R). Let `S=R′∨R′`, and let an input batch protocol for `S^{∧t}` have negligible completeness/extraction failure, a noticeable completeness/knowledge gap, and a strict-time black-box full-vector extractor. Let `C₀(n,t)≥1` be a public integer communication bound. Its power-saving compression is

`C₀≤A n^c t^{1−γ}`, `γ>0`.

We construct an augmented protocol with total prover communication `C₊≤2C₀`, the same knowledge threshold and negligible failure, and the same ordinary soundness. An interactive input needs one additional verifier/prover pair. A CRS/proof input remains one verifier/prover pair and non-interactive in the CRS model. Therefore the input hypothesis is preserved, with the compression coefficient at most doubled.

For every fixed polynomial t with `C₊<t`, every distribution of auxiliary headers in the unmodified [BKPRV24 Figure 3.1 template, PDF p. 19](https://opencryptology.org/2023/754.pdf#page=19), and every inherited full-vector header extractor with padded count `q=s(q_B+1)`, `s≥1`, both AMPS numerical tests fail eventually under `L(R)∉ioP/poly`. Here q_B is any full-vector extractor query bound for the augmented input. For 7.1 this is conditional on supplying its full-CWI premise; the honest distinguishing event is already a lower bound for that premise's δ.

## 1. The masked-majority augmentation

Define `l=min(C₀,t)` and partition the t coordinates into l nonempty blocks whose lengths differ by at most one. This makes the augmented family well-defined also outside the compression regime. In the regime `C₊<t` used by the obstruction, `l=C₀<t`, since the leak alone has l bits. The augmented verifier samples a uniform mask `r∈{0,1}^t`. The honest prover takes its actual batch witness vector W, computes a deterministic branch predicate `b_i=b(Y_i,W_i)`, and sends one strict-majority bit for each block:

`z_B=1[sum_{i∈B}(b_i xor r_i)>|B|/2]`.

The predicate is 1 precisely when W_i is valid for the second branch of the OR statement and not the first. For a target `x₀∨x₁` with distinct valid x₀,x₁, input binding makes its two witnesses have predicate values 0 and 1. The verifier ignores all l leak bits when deciding acceptance.

For interactive inputs, prepend the mask and an ignored nonce as a verifier message, receive z as the new prover message, and then execute the original batch protocol on the unchanged vector Y. This increases prover communication by exactly l. For CRS/proof inputs, append the mask/nonce to the CRS and append z to the proof. The verifier parses fixed lengths and then applies the original verification rule. The honest leak is sent even if that original rule rejects, so completeness error does not subtract from the privacy event below.

Ordinary soundness and completeness are unchanged: a cheating base prover can internally sample the mask/nonce, execute the augmented prover's extra prefix, and relay the original interaction. The input vector Y is fixed throughout this internal simulation.

## 2. Strict black-box knowledge is preserved without raising η

The unchanged input Y is important. Define a base prover P⁰ that, on its own fresh root coins, samples the mask/nonce, runs the augmented prover through the extra prefix, and then answers the original verifier. The extra leak has a fixed-length syntax and the augmented verifier rejects malformed replies. On such replies P⁰ switches to a bounded abort behavior; its base acceptance may be higher, but is at least that of the augmented prover. On well-formed prefixes the simulations agree. The original extractor E₀ therefore applies at the **same** threshold η₀. The wrapper reads at most l+1 symbols of the new leak reply; malformed or oversized replies are handled locally by that abort behavior. It never needs an oversized transcript prefix. Other messages use the original extractor’s strict-length handling.

An oracle implementation of E₀^{P⁰} uses at most two augmented-prover queries per base query: an empty-prefix base query first creates the private mask/leak prefix and then submits the base verifier message; a nonempty-prefix query continues the recorded corresponding branch. Maintain a table from each recorded base transcript/state-list entry to its augmented prefix, using the same deterministic duplicate-prefix lookup convention as the base oracle. Thus rewinds preserve exactly the intended prover state. No prover code or private state is read.

Choose nonce length `ℓ=n+2ceil(log₂(q₀+1))+12`. Couple fresh prefix nonces with the desired base-prover root samples. The probability of any nonce collision is at most `binom(q₀,2)2^{−ℓ}`, and conditional on no collision the oracle simulation is exact. Consequently

`η₊=η₀`, `μ₊≤μ₀+binom(q₀,2)2^{−ℓ}`, `q₊≤2q₀`.

All time and query bounds are strict polynomial. This applies to every augmented malicious PPT prover, since P⁰ is a PPT prover to which input knowledge soundness applies. It differs from the original BK header, whose base statement is chosen by the header and therefore cannot be internalized on a fixed base input this way.

For a CRS/proof input, the simulation is simpler: on every root CRS query sample an independent mask/nonce, ask the augmented prover once, and discard its leak bits. There is no nonterminal post-prover state to rewind in a one-pair protocol. Hence one may take `q₊≤q₀`, `μ₊=μ₀`, and `η₊=η₀`. This is a proof in AMPS's fresh-coin root-query oracle model. It is not single-proof trapdoor extraction.

Fully non-adaptive CRS queries remain fully non-adaptive in the non-interactive variant, because there are no nonterminal prover prefixes. No generic preservation of branch-local weak non-adaptivity is asserted for the interactive prefix-mixture simulation: choosing the base oracle’s canonical duplicate-prefix state may require a response-dependent lookup. Input knowledge preservation itself allows that lookup and is proved for arbitrary adaptive extractors.

## 3. An actual distinguishing event for every header distribution

Fix any auxiliary-header distribution D, with any correlations among its auxiliary witnesses, independent of the new verifier mask. Fix a target OR statement whose two witnesses have branch predicates 0 and 1. The header exposes its sampled target position j. Let B be j's block and h its length. The efficient transcript distinguisher outputs

`D*(transcript)=z_B xor r_j`.

Condition on the entire header and all the auxiliary witness values. The other h−1 masked bits are independent unbiased bits, because their verifier-mask bits are independent uniform bits. Changing the target witness changes this test's acceptance probability by exactly

`p_h=binom(h−1,floor(h/2))/2^{h−1}`.

This difference has the same sign for every conditioned auxiliary witness vector. Thus averaging any correlations or advice rows cannot cancel it. The same is true after averaging the sampled target position. No knowledge of the auxiliary witnesses, the advice distribution, or the target witnesses is required by the distinguisher.

For every h≥1,

`p_h≥1/√(2h)`.

For h=1 this is immediate. For h=2s and h=2s+1 it follows from `binom(2s,s)/4^s≥1/(2√s)`. The latter has base case s=1 and induction ratio `(2s+1)/(2s+2)≥√(s/(s+1))`, whose squared numerator difference is exactly 1. This proves the bound for all h, not only the finite cases in the checker.

Since `h≤ceil(t/l)≤2t/l`, every honest-CWI or full-CWI parameter must satisfy

`δ≥(1/2)√(C₀/t)`.                          (F)

AMPS uses a strict distinguishing bound, so δ is actually larger than the achieved event difference. The displayed weak inequality suffices. This floor is a property of the augmented protocol and the header template for **every** D, not a limitation of the published compression analysis.

## 4. Combining actual privacy with the full-vector reply budget

Let `ρ=C₀/t∈(0,1)`. The [strengthened reply-budget bound](reply-budget-barrier.md), proved using the same virtual sampler and circuit reduction, gives

`q_B C₊/t>c₁`, `c₁=961/(6144 ln(2))`.

Since `C₊≤2C₀`,

`q_B>c₁/(2ρ)`.

This applies to **any** full-vector input extractor, not only the one built above. The inherited header count satisfies `q≥q_B+1`. Together with (F), for every k≥1 its 7.1 WI term obeys

`2kq^{k+1}δ > (1+c₁/(2ρ))²√ρ`

`≥31/(36√ln(2))>1`.

For completeness, put `a=c₁/2`, `x=ρ/a`. The all-positive-x minimum is certified by

`27(x+1)^4−256x³=(x−3)²(27x²+14x+3)≥0`.

It gives `(1+a/ρ)²√ρ≥(16/9)√(3a)=31/(36√ln(2))`. Its square exceeds 1 since `961>1296ln(2)`. A purely rational bound suffices: `ln(2)<7/10`, witnessed by the first five terms of `exp(7/10)` already exceeding 2, and `961>1296·7/10`.

For 7.2, its first inequality forces `Q>12k` for every admissible ε>0. Therefore

`80qkQ²√δ > [5760c₁/√2] k³ρ^{−3/4}`

`>14415/(16√2 ln(2))>850>1`.

The last bound uses `ρ<1`, `k≥1`, `√2<3/2` and `ln(2)<7/10`. Adding the nonnegative 2μ cannot repair either failure. Thresholds, repetition counts, ε and Q are unrestricted except for their required domains. Replacing the full-vector input extractor by a different full-vector extractor cannot repair it either, because the reply-budget lower bound applies to that extractor as well.

The hard-language premise also guarantees distinct yes-inputs at all sufficiently large admissible original lengths: infinitely many lengths with at most one yes-input would themselves give ioP/poly by hardcoding that input. Balanced OR lengths are treated exactly as in the reply-budget lemma.

## Scope and checks

This is an **actual-distance obstruction to the inherited full-vector extraction strategy**, for an augmentation preserving the specified input class (including non-interactive CRS inputs). It does not rule out a header extractor that recovers only its requested coordinate at smaller query cost. In fact, if a CRS/proof input has a fully non-adaptive efficient requested-coordinate extractor, the non-interactive augmentation preserves it with the same number of root queries. Such augmented inputs can still satisfy the positive coordinate-composition theorem by increasing t. Thus this result must not be read as an impossibility for the header protocol with every possible extractor. It does not satisfy the original question’s full refutation gate and the verdict remains UNKNOWN.

The [program](../artifacts/check.py), [input](../artifacts/constants.json), and [exact stdout](../artifacts/check-output.txt) check the improved constants, majority event by explicit finite enumeration, central-binomial identities, and the rational lower bounds. The universal majority proof and the all-parameter minimization are the independent analytic checks above. The arithmetic computation does not claim to verify every oracle-simulation detail mechanically.


## 5. Stronger margins from the exact reply alphabet

The [optimal single-reply encoding](reply-budget-barrier.md), §7, strengthens the same obstruction. Fix `r=1/256` and `λ*=(1−r)^2/(2ln(2))`. It gives `q_B(C₊+1)/t>λ*`. Since `C₊≤2C₀` and C₀≥1,

`C₊+1≤3C₀`, hence `q_B>λ*/(3ρ)`.

Put `a=λ*/3=(1−r)^2/(6ln(2))`. The same majority event and all-positive-ρ minimization give

`2kq^{k+1}δ>(1+a/ρ)^2√ρ≥16√a/(3√3)`

`=16(1−r)/(3√(18ln(2)))=85/(16√(18ln(2)))>3/2`.

For 7.2 its first inequality still forces Q>12k. Thus

`80qkQ²√δ>11520a/√2 · k³ρ^{−3/4}`

`>1920(1−r)^2/(√2 ln(2))=975375/(512√2 ln(2))>1900`.

These bounds are stronger than §4's constants and have exactly the same scope. An independent rational verification uses

`ln(2)=2sum_{j≥0}(1/3)^{2j+1}/(2j+1)<2/3+2/81+1/540=1123/1620<25/36`,

where the tail is bounded geometrically after the first two terms. Together with `√2<17/12`, these rational bounds prove both strict comparisons. The [exact checker](../artifacts/check.py) independently performs those fraction comparisons and records OPTIMAL_REPLY_ENCODING_CHECK. This refinement still excludes only inherited full-vector extraction; it supplies no missing lower bound for a cheaper coordinate extractor.


## 6. The constant-round test is also blocked under L(R)∉P/poly

The stronger not-in-ioP/poly premise above makes the reply lower bound hold at every sufficiently large balanced length. For Theorem 7.1, the weaker L(R)∉P/poly premise already gives an obstruction to satisfying its inequalities eventually.

Assume the fixed batch family is eventually in the compression regime of the claim. Fix r=1/256 and λ* as in §5. Suppose that only finitely many original input lengths N had both at least two yes-inputs and `q_B(C₊+1)/t>λ*` at their balanced OR length. At every remaining sufficiently large N, either there is at most one yes-input, decidable by a hardcoded membership circuit, or the small reply-budget condition holds, and the pointwise AMPS Lemma 3.1 proof gives a polynomial-size circuit. The size exponent is fixed uniformly because r is constant, t is a fixed polynomial and the extractor is strict polynomial time. Combining these circuits would put L(R) in P/poly, a contradiction.

Thus infinitely many balanced lengths have both the required distinct yes-inputs and the large product. At each, §5's actual event and query lower bound force the 7.1 WI term above 3/2, for every header distribution and every inherited full-vector extractor. Consequently a constant-round instance of this unmodified template cannot satisfy Theorem 7.1's inequalities for all sufficiently large lengths, even assuming only L(R)∉P/poly. No conclusion about all other extractors or S1 follows from this scoped extension.


## 7. Entropy-rate refinement

The [entropy-rate reply-budget lemma](entropy-reply-budget.md) gives q_B(C₊+1)/t>15/16 eventually under the same hard-language premise. With ρ=C₀/t and C₊+1≤3C₀ this gives q_Bρ>5/16. Using q_B≥1 and q≥q_B+1 sharpens the actual 7.1 WI term to >√5>2; the 7.2 WI term is >12000 whenever its first inequality holds. These are proved with exact arithmetic in that linked lemma. The older constants above are conservative valid bounds. The same scoped limitations and weaker-hardness infinitely-often extension remain.

## 7. The same gap holds for an unpadded inherited implementation

The preceding inequalities need not rely on the advertised padded count s(q_B+1). Let q_H(n) be any valid uniform upper bound on the actual worst-case number of oracle queries of the literal header extractor that runs a supplied full-vector E_B to completion in its first attempt. Later attempts may halt early, and unnecessary dummy queries may be removed. The bound here is over all common inputs, malicious prover circuits and extractor random tapes, as in the query parameter of the target theorems.

For any valid batch Y and any position j, fix the outer common input to Y_j. There is a non-uniform outer prover that always supplies the header (Y,j) and then implements any prescribed base prover on Y. Its code and stored state have polynomial size because t is a fixed polynomial. On this outer prover the first attempt makes one header query and then reproduces that base E_B execution, including its oracle states and coins. Consequently E_B uses at most q_H−1 queries on every valid batch input and every base prover.

Truncate E_B after m=q_H−1 queries on all inputs. On valid batch inputs its behavior is unchanged. On an input with no witness, the original knowledge guarantee with μ_B<1 already implies that no PPT prover has acceptance>η_B, so there is no extraction obligation to violate by truncation. Thus this is again a strict-time black-box full-vector extractor with the same knowledge parameters, now with uniform query bound m. This argument is asymptotic; finite exceptional lengths can retain their original bounds.

Apply the entropy-rate reply bound to this truncated full-vector extractor on the augmented input. Under L(R)∉ioP/poly it gives eventually

`m(C_++1)/t>15/16`, hence `mρ>5/16`,

where ρ=C₀/t and C_++1≤3C₀. In particular m≥1, while q_H=m+1. Therefore the exact same inequalities give

`2k q_H^{k+1}δ>√5>2`,

and, whenever the first7.2 inequality holds,

`80q_H kQ²√δ>12000`.

So removing padding or short-circuiting later trials does not repair this scoped obstruction. The proof uses an actual strict query bound and the correctness of its truncated base extractor; it does not substitute a loose upper bound as a lower bound. The earlier infinitely-many-length version under L(R)∉P/poly follows in the same way.

The scope remains essential: an algorithm that extracts only the requested coordinate, without completing the full-vector routine in its first attempt, need not admit this reduction. This section does not turn the inherited-strategy theorem into an all-extractor refutation. Its arithmetic is exactly the already checked entropy-rate comparison, with m=q_H−1 rather than a padded base bound.


## 8. The quantitative gap as a privacy-error overrun

Here is the same scoped result as an explicit δ-budget table. Use the actual inherited query bound q=q_H from §7 and put

`d₀=(1/2)√ρ`, `v=1−ε−2μ`.

If v≤0, the second inequality of either target theorem is already impossible. Otherwise 0<v<1. The actual honest distinguishing advantage is at least d₀ for every header advice distribution.

| Target test | Necessary strict ceiling for δ at fixed parameters | Lower bound on d₀ divided by that ceiling |
|---|---|---|
| Theorem7.1 | D₁=v/(2kq^{k+1}) | d₀/D₁>√5/v>√5 |
| Theorem7.2, assuming its first inequality | D₂=[v/(80qkQ²)]² | d₀/D₂>(12000/v)²>144000000 |

The first row follows by dividing the already proved `2kq^{k+1}d₀>√5` by v. For the second, the proved `80qkQ²√d₀>12000` implies `d₀/D₂>(12000/v)²` by squaring positive quantities. The number144000000 is exactly `(12·1000)²=144·1000000`. Thus δ itself exceeds the necessary privacy ceiling by these named factors, rather than merely being in the wrong asymptotic class.

These comparisons include μ and ε in the unfavourable direction. The first7.2 test was used only through Q>12k, so no admissible Q, completeness threshold or extraction-failure tuning repairs this inherited strategy. All formulas refer to the augmented literal header and its full-vector first attempt; they do not bound δ or q for a different compiled protocol or a coordinate-only extractor.
