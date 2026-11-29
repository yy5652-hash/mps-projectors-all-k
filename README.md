# Local approximation of injective matrix product state projectors at every support size

**Yi Yu**, New York University

Zenodo: [doi:10.5281/zenodo.24657999](https://doi.org/10.5281/zenodo.24657999) (version 1.0; all versions: [doi:10.5281/zenodo.24657998](https://doi.org/10.5281/zenodo.24657998))

Version 1.1 (2026-11-29): wording of the novelty statement only; mathematics, programs and certificates unchanged.

Let P be the normalized rank-one projector of a matrix product state (MPS) on n sites, and let D_k(P) be the operator-norm distance from P to the Hermitian sums of operators that each act on at most k sites.

1. **All support sizes.** Under a uniform block condition (H), which allows site-dependent tensors and singular end maps, D_k(P) <= C exp(-c k^2/n) for every 1 <= k <= n. This holds for every fixed primitive (normal) tensor, with constants uniform over nonzero open-boundary contractions, and on rings. It answers the question of Anshu and Metger, whose Lemma 3.3 covers k <= c(alpha) n^(1-alpha).
2. **Gap dependence.** For bounded-range frustration-free chains with a ground projector of any rank and normalized interval gap gamma, the exponent is b sqrt(gamma) k^2/n with explicit b.
3. **Sharpness.** A coherent Ising family shows that the power sqrt(gamma) cannot be improved, on rings and on free paths.

**Earlier work.** Anshu and Metger posed the question and proved the sublinear range. The polynomial approximation framework is from Anshu, Arad and Gosset, and the gap amplification and detectability-lemma tools are from Aharonov, Arad, Landau and Vazirani and from Anshu, Arad and Vidick. The inverse-square-root gap scale for correlation lengths, with its optimality, is due to Gosset and Huang. All-deviation Hamming-weight tails for a fixed primitive transfer channel already follow from Girotti, Garrahan and Guta. The paper credits these works where they are used. To the best of our knowledge, the three statements above have not appeared before.

**Files**
- `PAPER_mps_all_k.pdf` (15 pages) and `PAPER_mps_all_k.tex`
- `anc/`: certificate scripts for the numerical constants in Sections 5-7 and their recorded outputs. See `anc/README.txt`.

**Review.** AI-assisted reviews only. Earlier versions were reviewed by GPT-6 Pro (OpenAI) and by Claude referees (Anthropic). This version was then reviewed independently by a Claude referee (verdict READY, seven minor points) and by GPT-6 Pro (verdict READY AFTER FIXES, three minor points), who both reran the scripts; both then checked the resulting changes. **There has been no human peer review, and the proofs are not formalized in Lean.**

**AI use.** The derivations, proof criticism, drafting, reference checking and certificate code were done with AI assistants: OpenAI's Codex (GPT-6.2 models), Anthropic's Claude (Claude Code, including Claude Fable and Claude Opus) and OpenAI's ChatGPT (GPT-6 Pro) for reviews and literature checks. The author is responsible for the final text.

**License.** The paper and the README files: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The scripts in `anc/`: MIT (see `LICENSE`).
