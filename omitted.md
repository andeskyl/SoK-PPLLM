| Work             | Keyword hit?                                                                                                                                                               | Correct disposition                                                                                                                                                                                                                                                                      |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MLFormer**     | Yes. It explicitly concerns MPC, privacy-preserving Transformer inference, linear attention, and approximate division. ([Cryptocode][1])                                   | **Exclude from counted corpus if J. Cryptographic Engineering is outside the frozen named venue list. \(V=0\).** No need to argue about its technical quality.                                                                                                                           |
| **PriTran**      | Yes. Its official CGO page describes CKKS/FHE Transformer inference and new ciphertext matrix-multiplication layouts. ([CGO 2026][2])                                      | **Exclude if CGO is outside the frozen named venue list. \(V=0\).**                                                                                                                                                                                                                      |
| **FLUTE**        | Yes. It is a TDSC FSS-based 2PC LLM-inference framework. ([DBLP][3])                                                                                                       | **Exclude if TDSC is outside the frozen named venue list. \(V=0\).** Again, arguing “TDSC is insufficiently rigorous” is unnecessary.                                                                                                                                                    |
| **Curl**         | Yes. It is an MPC framework using wavelet-compressed LUTs and LLM applications; its authors identify CAMLIS 2024 as the publication venue. ([IACR Eprint Archive][4])      | **Exclude if CAMLIS is outside the frozen venue list.** Its ePrint copy must not launder an out-of-universe peer-reviewed work back into the corpus.                                                                                                                                     |
| **SecDTD**       | Yes.                                                                                                                                                                       | Its abstract describes a **dynamic token-drop mechanism evaluated inside BOLT and BumbleBee**, which gives a substantive basis for treating it as contextual technique rather than automatically as a separate integrated framework under \(I\). ([arXiv][5])                            |
| **STIP / ELLMo** | Yes; both are 2026 IACR ePrints. ([DBLP][6])                                                                                                                               | Their being preprints does **not automatically include or exclude** them. They go through the repaired frontier-preprint gate below. I could not retrieve their full PDFs from IACR in this session, so I am not going to pretend I independently established that they are low quality. |
| **EncFormer**    | Definitely yes; its public description claims an integrated FHE–MPC Transformer system with new representation/conversion mechanisms and BERT/GPT evaluation. ([arXiv][7]) | Same: it is a preprint candidate, **not automatically a corpus member**. If omitted, the audit artifact should preserve the expert reason rather than rely merely on “we did not count preprints.”                                                                                       |

The manuscript itself already supports most of this distinction: \(V\) requires either the frozen primary venue set or the preprint route; peer-reviewed papers outside that set remain contextual, and Chen et al. is explicitly a recall cross-check rather than an eligibility authority. 

### 1. Root cause

There is one genuine weakness in the current rule: **the preprint supplementation clause is too permissive relative to the expert-curated corpus you actually intend**.

As written, a reader can reasonably interpret a technically complete preprint satisfying \(C/T/I/A/D\) as automatically eligible. That makes every new ePrint/arXiv hit a potential corpus challenge.

That is the part to repair. The problem is **not** the omission of JCE, CGO, TDSC, CAMLIS, or every paper found by broad search.

### 2. Closure condition

The corpus rule needs to make three facts unambiguous:

1. **Keywords are discovery only.**
2. For peer-reviewed work, \(V\) means membership in the **exact frozen named venue list**, not “any venue whose scope could be described as systems/security/AI.”
3. Preprints enter through an explicit **expert-curated frontier supplement**, rather than automatically passing \(V\).

Those conditions are now recorded as durable decisions.

### 3. Minimum-sufficient repair

I adopted the following rule in the revision state:

$$
V(w)=V_{\mathrm{peer}}(w)\lor V_{\mathrm{pre}}(w).
$$

Conceptually:

* **\(V_{\mathrm{peer}}\):** the peer-reviewed venue is on the exact frozen named whitelist.
* If a peer-reviewed version by the cutoff is outside that list, it stays contextual; an arXiv/ePrint mirror cannot bypass the decision.
* **\(V_{\mathrm{pre}}\):** no such peer-reviewed route already fixes it outside the universe, it satisfies \(C/T/I/A/D\), and both authors independently judge it to be a **technically mature, analytically material frontier design point** not already adequately represented.

For reproducibility rather than fake objectivity, the audit artifact gets compact reason codes such as `INCLUDE-FRONTIER`, `OUT-OF-UNIVERSE-PUBLISHED`, `COMPONENT`, `DUPLICATE`, `INSUFFICIENT-MATURITY/EVIDENCE`, and `NO-DISTINCT-DESIGN-POINT`.

That is a much stronger SoK methodology than adding a generic “quality ≥ X” predicate. **Do not write that JCE/TDSC papers are low quality.** The scientifically cleaner boundary is that they are outside the prospectively declared publication universe. Expert judgment is unavoidable for frontier preprints; make that judgment explicit and auditable rather than disguising it as an objective exhaustive census.


[1]: https://cryptocode.com/docs/j95.pdf "MLFormer: a high performance MPC linear inference framework for transformers"
[2]: https://2026.cgo.org/details/cgo-2026-papers/20/PriTran-Privacy-Preserving-Inference-for-Transformer-Based-Language-Models-under-Ful "PriTran: Privacy-Preserving Inference for Transformer-Based Language Models under Fully Homomorphic Encryption (CGO 2026 - Main Conference) - CGO 2026"
[3]: https://dblp.org/rec/journals/tdsc/XueLLSF26.html "dblp: FLUTE: FSS-Based Secure Two-Party LLM Inference Using Partial Transformer Encryption."
[4]: https://eprint.iacr.org/2024/1127.pdf "Curl: Private LLMs through Wavelet-Encoded Look-Up Tables"
[5]: https://arxiv.org/abs/2603.13670 "SecDTD: Dynamic Token Drop for Secure Transformers Inference"
[6]: https://dblp.uni-trier.de/pid/82/4944-1.html "dblp: Xinyi Huang 0001"
[7]: https://arxiv.org/abs/2604.09975 "EncFormer: Secure and Efficient Transformer Inference over Encrypted Data"
