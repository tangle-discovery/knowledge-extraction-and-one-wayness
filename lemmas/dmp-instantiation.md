---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2026/003.pdf","page":4,"sha256":"8e20a8aed341ef3f77f3e2af4ef54f41127cecc8f3684a5fa8657636b7da704a"},{"url":"https://opencryptology.org/2026/003.pdf","page":11,"sha256":"8e20a8aed341ef3f77f3e2af4ef54f41127cecc8f3684a5fa8657636b7da704a"},{"url":"https://opencryptology.org/2026/003.pdf","page":12,"sha256":"8e20a8aed341ef3f77f3e2af4ef54f41127cecc8f3684a5fa8657636b7da704a"}]
---

# A published construction matching the coordinate subclass

This is a conditional construction-level match of the restricted composition, not a proof of unrestricted S1 or a new necessity theorem. Döttling, Malavolta and Paneth, *Batch Arguments with Optimal Communication*, ePrint 2026/003, already assume LWE. Their source-defined module supplies the stronger indexed-trapdoor structure used in [coordinate composition](coordinate-composition.md). The construction's LWE proof is not re-proved here, and no software implementation is audited.

## Source and symbol match

Read [the authors' PDF, Theorem 1 and Definition 6, PDF pp. 4, 11-12](https://opencryptology.org/2026/003.pdf#page=11), SHA-256 `8e20a8aed341ef3f77f3e2af4ef54f41127cecc8f3684a5fa8657636b7da704a`. Theorem 1 gives, under its LWE assumption, proof length `m+poly(λ)` and CRS length `poly(λ)`. Definition 6 formalizes the somewhere-extractable interface, with perfect completeness and extraction of the requested honest witness. The rate-one proof length there uses the witness-length variable `n`. The introduction and definition therefore use different letters for witness length; the following dictionary avoids conflating either with batch count.

| Here | Source Definition 6 |
|---|---|
| component/security length `n` | `λ` |
| component witness bound `m(n)` | `n` |
| batch count `t` | `m` |
| requested coordinate `j` | `i` |
| NP verification running time `T_M(n,t)` | `t` |
| circuit/machine `M_Y(j,w)=S(Y_j,w)`, `S=R∨R` | `M` |

Fix any polynomial batch size and pad witnesses to `m(n)`. The machine `M_Y` hardcodes the batch vector and uses polynomial time; its size and time are polynomial in n for this fixed batch polynomial. Thus eventually `t,T_M≤2^n`, as required by the source's parameter range.

The honest verifier sends `k` from `Gen(1^n,1)` and discards the trapdoor. To extract coordinate j it instead sends k from `Gen(1^n,j)` and retains τ. `Extract(τ,π)` needs neither the whole batch witness nor any prover code. Apply the fixed proof-length cap and bounded parsing convention in the coordinate lemma. This gives a strict polynomial-time oracle extractor even on oversized or malformed replies; the source algorithms themselves are polynomial time.

## Retaining the two source errors

Let `ν_idx` denote the source's bit-guessing advantage for the relevant efficient non-uniform tests and let `κ` denote its accepted-but-invalid somewhere-extraction probability. The source states

`Pr[A(k)=b]≤1/2+ν_idx`.

Consequently the acceptance-probability difference between `Gen(1^n,1)` and `Gen(1^n,j)` is at most **`2ν_idx`**, not `ν_idx`: using an event of difference d as a bit test gives advantage d/2, and its complement handles either sign. Thus the coordinate model's quantities are

`ν_B=2ν_idx`, `κ_B=κ`, `h=1/2+2ν_idx+κ`.

For any fixed prover, batch vector and requested coordinate, if honest-CRS acceptance exceeds 1/2 then a single indexed trial returns a valid witness with probability greater than `1/2−2ν_idx−κ`. The source's non-uniform security permits hardcoding the batch/index in the test; this gives the needed envelope over fixed-length vectors and polynomially many requested indices under the usual eventual-in-security-parameter convention. No claim of a single finite-length security bound against all circuit sizes is made.

Pre-sample n independent indexed keys/trapdoors. Query the prover at each key from the empty transcript, run `Extract`, and validate. All root-query messages are fixed in advance. The probability of no valid answer is at most `min(1,h^n)`. Running all t blocks gives

`η_B=1/2`, `q_C=n`, `q_B=nt`,

`μ_C≤min(1,h^n)`, `μ_B≤min(1,t h^n)`.

For an envelope independent of the particular negligible function, eventually `2ν_idx+κ≤1/8`, so one can instead declare

`μ_C(n)=(5/8)^n`, `μ_B(n,t)=min(1,t(5/8)^n)`.

These guarantees are eventual for each non-uniform PPT prover, as are the source's computational security guarantees. This fixed declared μ_B is negligible at every fixed polynomial t. A false batch has some false coordinate, giving ordinary soundness at most `2ν_idx+κ`. Source completeness is perfect, hence `α_B=0`. Independence of trials is the fresh-coin empty-prefix convention of AMPS's black-box oracle.

## Compression and explicit composition

The source rate-one bound is independent of batch count within its stated range:

`C_B(n,t)≤m(n)+poly(n)≤A n^c`.

This is the coordinate lemma's compression with `γ=1`. Take `B=2,a=1,b=0,D=2,d=e=0`. Set

`T=max(1,ceil(c+8))`, `t=2^{ceil(log₂(n^T))}`, `U=A n^c/t`.

All quantities remain polynomial in n; the source range `t≤2^n` holds eventually. The header protocol has the following explicit parameters:

`k=2`, `α=0`, `η=3/4`,

`μ=[(1+μ_B(n,t))/2]^8+28·2^{−(n+12)}`,

`q=8(n+1)`, `δ=3√U`.

The honest prover uses the sparse-minimax polynomial advice. The coordinate lemma and its advice extension establish the required honest-CWI and branch-local weak non-adaptivity. Use `Q=768` and `ε=1/8`. The first AMPS 7.2 inequality has left side

`0+3/4+24/768=25/32<7/8`.

Eventually `μ<1/32`. For the second inequality, since `t≥n^{c+8}`,

`80qkQ²√δ`

`≤1509949440√3 A^{1/4} n^{1+c/4} t^{−1/4}`

`≤M/n`, `M=1509949440√3 A^{1/4}`.

Thus for all sufficiently large n, including `n>2M`,

`2μ+80qkQ²√δ<1/16+1/2=9/16<7/8`.

This proves the requested composition for this source-defined construction under its existing hypothesis. It supplies a genuine restricted-class example rather than the empty full-vector low-query range. Its full extractor has `q_B=nt`, so the reply-budget lower bound is respected. It does not give a small coordinate routine for an arbitrary specified input.

## Check and independent calculation

The [program](../artifacts/check.py), [input](../artifacts/constants.json) and [exact stdout](../artifacts/check-output.txt) check `25/32`, the bit-test factor two and the inherited integer constant. The independent hand calculation is `24/768=1/32`, and `80·8·2·768²·√3·2=1509949440√3`, where the final factor two is the bound `n+1≤2n`. The n exponent is `1+c/4−(c+8)/4=−1`. The computation checks these universal arithmetic identities; it does not verify the construction's LWE reduction.

## Later improvement of the round count

The [direct Figure 3.2 composition](ni-coordinate-composition.md) uses this source’s adaptive indexed guarantee to reduce the derived round count to k=1 and q=n. It retains the AS/SH mode distinction and computational privacy hybrid explicitly. The earlier k=2 tuple above remains a valid interactive-header construction; it is no longer the best round count for this stronger model.
