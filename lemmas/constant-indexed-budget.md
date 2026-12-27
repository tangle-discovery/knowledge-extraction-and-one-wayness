---
kind: claim
evidence_artifacts: [artifacts/check.py, artifacts/constants.json, artifacts/check-output.txt]
review_pdf_sources: [{"url":"https://opencryptology.org/2023/754.pdf","page":25,"sha256":"bb9aa0ad177632d48d00636e80794c4c237a550bba85a5d79fa4d4cc36cd5ce5"},{"url":"https://opencryptology.org/2026/682.pdf","page":35,"sha256":"5790f1ed734eccf2ca8d8160c3aed6ed9b1d1798e503040a744be8baf136086b"}]
---

# One-query composition in the adaptive indexed class

This refines the [restricted direct non-interactive composition](ni-coordinate-composition.md). A single indexed extraction query suffices when the output threshold is3/4 and the failure bound is allowed to be a small constant. It proves S1a for the same additional adaptive indexed-trapdoor class under an explicit fixed compression threshold. It does not derive that interface from a general black-box E_B and does not settle unrestricted S1.

## Exact extra interface and compression

Let S=R∨R. Use the same extra interface as in the linked theorem:

- Uniform ordinary setup G and indexed setup XGen_j, independent of batch values Y, for j∈[t]. Indexed setup also returns a private trapdoor.
- Each indexed public key is computationally indistinguishable from G, with event-advantage boundν(n,t), even when j is known.
- A uniform single-proof routine Ext(td,j,crs,Y,π) has joint accepted-but-invalid-coordinate error at mostκ(n,t), for non-uniform PPT provers choosing Y **after** seeing the indexed CRS.
- Ordinary completeness errorα_B and indexed transfer errorν_C are negligible. Assumeκ,ν,ν_C remain negligible for the selected polynomial t(n).
- The honest proof sampler is capped to C_B on all keys, as in the linked construction; ordinary-key completeness is unchanged and indexed transfer is included inν_C. Some polynomial power-of-two batch size t(n) satisfies

`ρ(n)=C_B(n,t(n))/t(n)≤2^{−90}`

eventually.

For the usual uniform bound C_B≤A n^c t^{1−γ}, A≥1,c≥0,γ>0, set

`T=max(1,ceil(c/γ))`, `K=ceil((2^{90}A)^{1/γ})`,

and choose the smallest power-of-two t≥K n^T. Then

`ρ≤A K^{−γ}n^{c−γT}≤2^{−90}`.

K,T are fixed constants, so time and advice remain polynomial. Rounding t up only improves this inequality.

## Actual protocol and honest privacy

Use BKPRV24 Figure3.2 in its AS mode. The verifier samples uniform j, obtains (crs_B,td) from XGen_j, and sends the outer CRS (j,crs_B). The prover uses the fixed sparse-minimax distribution D to form Y,W with the target and its witness at position j, and calls the source prover as π=P_B(crs_B,Y,W). Thus the source compression sampler is given its original batch/key arguments; the outer planting index j is not an extra argument to that call. The prover sends the auxiliary header and π; the verifier reconstructs Y with Y_j equal to its actual target and checks the batch proof. The SH comparison mode uses an independent programmed index j′ in crs_B while retaining the displayed planting index j. D depends on the input length and source sampler, rather than the later target or witness.

Take sparse slackτ=2^{−44}; its support can be a power of two, so honest sampling has bounded coins. The honest prover is non-uniform of polynomial size; V and E remain uniform, and E receives no D advice.

For each efficient distinguisher, the source-mode hybrids give

`Adv_AS≤sqrt(2 ln(2)ρ)+τ+4ν`.                  (H)

This includes two mode hybrids on each witness side. A source bit-guessing bias must first be multiplied by two to obtain the event-advantage conventionν. Statistical hiding and soundness are not silently assigned to the same source mode.

Eventuallyν≤2^{−46}. Using ln(2)<1 andρ≤2^{−90}, the square-root term is<2^{−44}; hence(H) is<3·2^{−44}<2^{−42}. Declare

`δ=2^{−42}`.

This is a fixed δ-honest-CWI guarantee, not negligible WI.

## One strict black-box query

The extractor pre-samples one actual AS key with j and trapdoor. It makes one root query, checks the returned header/proof, applies Ext, validates the requested-coordinate witness and returns it if valid. Its exact declared parameters are

`k=1`, `q=1`, `η=3/4`,

`α≤min(1,α_B+ν_C)`, `μ≤min(1,1/4+κ)`.      (P)

If actual AS acceptance is p>3/4, the joint extraction guarantee makes valid extraction probability at least p−κ>3/4−κ. Its failure is therefore<1/4+κ. This is a single strict polynomial-time oracle call, without conditioning, retries, private-state access or expected running time. The query is fixed from input and coins, hence fully non-adaptive and WNA.

On a false target, accepted proof and valid target extraction are incompatible, so ordinary argument soundness is≤κ. Completeness is the indexed transfer bound in(P).

The extra interface can still supply the original negligible full-vector knowledge error: on a fixed batch, n indexed trials per position give q_B=nt,η_B=1/2 and

`μ_B≤min(1,t(1/2+ν+κ)^n)`,

negligible for polynomial t. That is the earlier stronger-model construction, not an inference of indexed extraction from E_B.

## Exact substitution in Theorem7.2

Set

`ε=1/32`, `Q=96`.

Eventuallyα_B+ν_C≤1/16 andκ≤1/32, giving

`α+η+12k/Q≤1/16+3/4+1/8=15/16<31/32=1−ε`.

Alsoμ≤1/4+1/32=9/32, while

`80qkQ²sqrt(δ)=80·96²·2^{−21}=45/128`.

Thus, with the unfavourable equality allowed in the upper bound,

`2μ+80qkQ²sqrt(δ)≤9/16+45/128=117/128<124/128=1−ε`.

Both inequalities hold eventually, with explicit margins1/32 and7/128. [AMPS Theorem7.2, PDFp35](https://opencryptology.org/2026/682.pdf#page=35), together with the proved [non-uniform-prover extension](nonuniform-prover.md), therefore gives AI-OWFs under L(R)∉ioP/poly. The source protocol and mode distinction are [BKPRV24 Figure3.2/Theorem3.12, PDFpp24–26](https://opencryptology.org/2023/754.pdf#page=25).

Theorem7.1 is not invoked: honest CWI and WNA suffice through7.2. The output errors here are intentional constants; the input's full-vector error may still be negligible. The n-query variant remains available when negligible output failure is wanted.

## Verification and limits

The [program](../artifacts/check.py), [input](../artifacts/constants.json), and [exact stdout](../artifacts/check-output.txt) check9/32,45/128,15/16<31/32,117/128<124/128, and2·2^{−90}<(2^{−44})². Independently80·96²=45·2^{14}, giving45/128 after multiplication by2^{−21}; the two sums are direct common-denominator calculations. The compression bound uses ceil monotonicity for everyγ>0, not a finite grid.

This strengthens only the restricted parameter match. The additional adaptive indexed interface, uniform setup, mode indistinguishability and non-uniform honest-prover handling all remain explicit. Existing source constructions under LWE already assume cryptographic hardness; their use here remains an interface/parameter check. No general BARG/SNARG necessity or all-extractor obstruction is claimed.
