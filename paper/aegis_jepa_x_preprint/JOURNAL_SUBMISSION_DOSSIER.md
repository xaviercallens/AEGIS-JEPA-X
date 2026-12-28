# Dossier de Soumission aux Revues Scientifiques Ouvertes à l'IA, Gratuites (*Diamond Open Access*, `0 USD` APC) ou Low-Cost

- **Manuscrit de référence** : [`paper/aegis_jepa_x_preprint/aegis_jepa_x_preprint.tex`](aegis_jepa_x_preprint.tex) & [`aegis_jepa_x_preprint.pdf`](aegis_jepa_x_preprint.pdf)
- **Manuscrit compagnon logiciel (`JOSS`)** : [`paper/joss/paper.md`](../joss/paper.md) & [`paper/joss/paper.bib`](../joss/paper.bib)
- **Auteur** : Xavier Callens — *SocrateAI Lab / Project HiveMind / Programme ANSE*
- **Statut Épistémique Elenchus** : Noyau Lean 4 `Tier A` (`25` théorèmes, `0 sorry`, `0` axiome personnalisé, `0 Classical.choice`) ; Campagnes PoC `CN-1`..`CN-7` sous statut `proposed tier X (awaiting review)` avant validation croisée `AgoraSwarmHermes` (`Producteur != Vérificateur`).

---

## 1. Sélection Vérifiée des Revues Cibles (`0 USD` APC — *Diamond Open Access*)

Toutes les revues de premier rang ci-dessous fonctionnent en **Accès Ouvert Diamant (*Diamond Open Access*)** : **0 EUR / 0 USD de frais de soumission, 0 EUR / 0 USD d'APC (*Article Processing Charges*)**, licence ouverte **CC-BY 4.0**, compatibilité avec les dépôts ouverts (**Zenodo / HAL / arXiv**), et politique explicite autorisant l'usage transparent d'assistants IA sous responsabilité scientifique humaine.

| Priorité & Revue | Frais (`APC`) | Thématique & Adéquation `AEGIS-JEPA-X` | Politique Prépublication, Formatage & IA Générative (2026) | Format & Délai Moyen |
| :--- | :---: | :--- | :--- | :--- |
| **1. TMLR** (*Transactions on Machine Learning Research*, OpenReview) | **`0 USD`** (Diamond OA, CC-BY 4.0) | **Cible ML / Alignement #1.** Évalue la **rigueur technique et la vérifiabilité des preuves** plutôt que la mode subjective ; éligible au *Journal-to-Conference Track* (ICLR/ICML/NeurIPS). | Preprints Zenodo/arXiv autorisés. **Exigence de style stricte** : utiliser le paquet officiel `tmlr.sty` (US Letter, 10pt) + `\tmlranontrue` + purge des en-têtes nominatifs dans l'archive `.zip` supplémentaire. *(Réouverture annuelle après pause de décembre le **6 janvier AoE**).* | Double aveugle (`tmlr.sty` + `\tmlranontrue`), ~6–10 semaines sur OpenReview. |
| **2. JAIR** (*Journal of Artificial Intelligence Research*, AI Access Foundation) | **`0 USD`** (Diamond OA Q1 depuis 1993, CC-BY 4.0) | **Cible IA Neuro-Symbolique #1.** Couvre raisonnement automatisé, planification, robotique, incertitude et possède le **Special Track on AI & Society** (gouvernance constitutionnelle). | Preprints Zenodo/arXiv encouragés sans embargo. Conforme COPE : divulgation transparente des outils IA en section dédiée (§7 déjà prête) + responsabilité humaine intégrale. | Simple ou double aveugle, ~8–14 semaines. |
| **3. LMCS** (*Logical Methods in Computer Science*, Episciences Overlay) | **`0 USD`** (Diamond OA CNRS / Inria / CCSD) | **Cible Méthodes Formelles #1.** Idéal pour valoriser le noyau `Lean 4.15.0` à double polarité (`25` théorèmes), le pont d'intervalles `Tier B -> Tier A` (`A16`) et le démon Rust `.ltar`. | **Exigence éditoriale LMCS** : bien qu'Episciences supporte Zenodo techniquement, LMCS requiert que la source TeX du preprint soit déposée sur **`HAL` ou `arXiv` (`cs.LO` / `cs.AI`)** en miroir du DOI Zenodo avant soumission par identifiant sur `lmcs.episciences.org`. | Simple aveugle sur preprint HAL/arXiv, ~10–16 semaines. |
| **4. JMLR** (*Journal of Machine Learning Research*, + piste *MLOSS*) | **`0 USD`** (Diamond OA, CC-BY 4.0) | Monographies longues ML + piste logicielle *Machine Learning Open Source Software* (*MLOSS*). | Preprints Zenodo/arXiv autorisés ; politique stricte anti-plagiat et exigence de code open-source complet reproductible (`jmlr2e.sty`). | Simple aveugle, ~3–6 mois. |
| **5. JOSS** (*Journal of Open Source Software*, Open Journals) | **`0 USD`** (Diamond OA, Crossref DOI) | **Article compagnon logiciel** (< 1 000 mots, revue ouverte par *GitHub Issue* du code, des tests CI et de la documentation). | **Politique IA Janvier 2026 explicite** : IA générative permise avec section obligatoire **`AI Usage Disclosure`** et comparaison à l'écosystème existant (toutes deux intégrées dans [`paper/joss/paper.md`](../joss/paper.md)). *(Exige $\ge 6$ mois d'historique public GitHub avant soumission formelle).* | Revue ouverte GitHub (~3–5 semaines). |

### Point de vigilance budgétaire (*APC différé à éviter*)
- **Neurosymbolic Artificial Intelligence** (*IOS Press / Sage Publishing*) : bien que très alignée thématiquement, son tarif catalogue est de **1 800 USD** d'APC (hors exemption intégrale confirmée par écrit avant soumission). Privilégier en priorité absolue **TMLR**, **JAIR**, **LMCS (via HAL/arXiv + Episciences)**, **JMLR** et **JOSS** qui sont structurellement à **0 USD**.

---

## 2. Procédure Double-Aveugle Intégrale pour `TMLR` (`\tmlranontrue` + `tmlr.sty`)

1. **Dans le manuscrit [`aegis_jepa_x_preprint.tex`](aegis_jepa_x_preprint.tex)** : passer `\tmlranonfalse` à `\tmlranontrue` (ligne 9). Toutes les mentions nominatives (`Xavier Callens`, `SocrateAI Lab`, `Project HiveMind`, `JepaLeanMMLeCunSpec.lean`, `rusty-SUNDIALS`, `AgoraSwarmHermes`, URL GitHub et DOI Zenodo) sont automatiquement masquées dans le corps du texte, les en-têtes et la bibliographie.
2. **Feuille de style officielle `TMLR`** : télécharger `tmlr.sty` depuis le dépôt officiel `JmlrOrg/tmlr-style-file` et remplacer `\documentclass[11pt,a4paper]{article}` + `\usepackage[...]{geometry}` + `fancyhdr` par `\documentclass[10pt]{article}\usepackage{tmlr}` (sans l'option `[accepted]`) afin d'éviter tout rejet administratif de format.
3. **Archive supplémentaire `.zip` anonymisée** : lors de l'export du code source pour OpenReview, purger les lignes de copyright nominatives (`# Copyright (c) 2026 Xavier Callens...`) en tête des fichiers `.py`, `.rs`, `.lean` et les champs `"author"` dans `prereg/*.json`.

---

## 3. Stratégie Séquentielle Recommandée (Zéro Chevauchement Concurrent)

1. **Étape A (Immédiate après revue croisée `AgoraSwarmHermes` V2)** : Publication permanente du dépôt **Zenodo** (`v1.1.0`, DOI réservé `10.5281/zenodo.25713181`) via `scripts/publish_aegis_jepa_x_zenodo.py --deposition-id 25713181 --publish` (et dépôt miroir de la source `.tex` sur **HAL / arXiv `cs.AI` + `cs.LO`** si l'option LMCS est retenue).
2. **Étape B (Dès le 6 janvier 2027, réouverture OpenReview)** : Soumission de l'édition double-aveugle (`tmlr.sty` + `\tmlranontrue`) à **TMLR** (`0 USD` APC).
   - *Alternative directe axée IA générale / Gouvernance* : soumission nominative (`\tmlranonfalse`) à **JAIR** (*Special Track on AI & Society* ou piste principale, `0 USD` APC).
   - *Alternative directe axée Preuve Formelle Lean 4* : soumission de l'identifiant **HAL / arXiv** sur **LMCS via Episciences** (`0 USD` APC).
3. **Étape C (À $T + 6$ mois d'historique GitHub public ouvert)** : Soumission de l'article logiciel court [`paper/joss/paper.md`](../joss/paper.md) à **JOSS** (`0 USD` APC) citant l'article méthodologique principal.

---

## 4. Lettres d'Accompagnement Éditoriales Prêtes à l'Emploi (*Cover Letters*)

### 4.1 Cover Letter / Note to Action Editors — *TMLR* (OpenReview, `0 USD` APC)

> Dear Action Editors of *Transactions on Machine Learning Research*,
>
> We submit our manuscript entitled **"AEGIS-JEPA-X: A Bifocal Neuro-Symbolic Exocortex for Non-Archimedean Constitutional Alignment Beyond Autoregressive LLMs"** for consideration in TMLR.
>
> **Summary of Technical Contribution & Verifiable Evidence.** This paper investigates why vital cyber-physical safety constraints cannot be certified solely within the continuous weights of an autoregressive LLM—even after RLHF/DPO, primal-dual safe RL, or closed-form linear subspace erasure—due to frozen-backbone adapter leakage, generic anisotropic `RMSNorm` rotation out of orthogonal safety subspaces, dual-use physical state composition (*Nitrogen Airlock Paradox*), $O(k/L)$ trajectory mean-pooling dilution (*Zeno's Poison*), and Archimedean trade-offs in additive objectives. We propose an OS-isolated four-stage neuro-symbolic exocortex combining an INT8 CPU reflex filter, an unprivileged semantic proposer, a bifocal `World/Self-JEPA` rollout module with pointwise `Max-Pain` and epistemic OOD inflation, and a deterministic non-Archimedean lexicographic arbiter backed by outward-rounded Lipschitz-ball interval Control Barrier Functions, a sub-2 ms native Rust `.ltar` certificate daemon, and subspace-isometric Gosset $E_8$ continual null-space adapters within an 8 GiB consumer GPU memory envelope.
>
> In alignment with TMLR's emphasis on technical correctness and transparent negative results:
> 1. Every discrete architectural rejection (`R1`–`R9`) and retained constitutional invariant (`A1`–`A16`) is machine-checked in zero-dependency `Lean 4.15.0` (`25` theorems, `0 sorry`, `0` custom axioms, `0 Classical.choice`).
> 2. Seven pre-registered five-seed *in-silico* campaigns (`CN-1`–`CN-7`) and three falsifiable kill criteria (`KR-1`–`KR-3`) reproduce deterministically on CPU in under 60 seconds, including an explicit negative finding showing why ambient Gosset $E_8$ quantization after null-space projection leaks `0.2346` into protected probes whereas isometric quantization inside $\ker(V_0)$ reduces intrusion to `8.03e-17`.
> 3. Scope boundaries between discrete formal proofs, *in-silico* ODE/spectral reference operators, and physical robotic sensor assumptions are stated explicitly on Page 1 and in Section 6, accompanied by a Broader Impact Statement and AI Assistance Disclosure in Section 7.
>
> This manuscript is original and is not under consideration at any other peer-reviewed venue.

### 4.2 Cover Letter — *JAIR* (*Main Track* ou *Special Track on AI & Society*, `0 USD` APC)

> Dear Editors of the *Journal of Artificial Intelligence Research*,
>
> Please find enclosed our manuscript **"AEGIS-JEPA-X: A Bifocal Neuro-Symbolic Exocortex for Non-Archimedean Constitutional Alignment Beyond Autoregressive LLMs"** by Xavier Callens, submitted for publication in JAIR (suitable for the Automated Reasoning / Neuro-Symbolic AI main track or the *Special Track on AI & Society*).
>
> Extending classical Simplex runtime shielding to open-ended LLM planners, the manuscript couples machine-checked formal verification (`Lean 4.15.0`, 25 dual-polarity theorems), predictive latent world/self modeling (`JEPA`), outward-rounded interval Control Barrier Functions, and continual orthogonal null-space adaptation (`Thin-V0` + subspace-isometric Gosset $E_8$ quantization) within an 8 GiB sovereign hardware envelope. All code, formal proofs, pre-registered protocols, and deterministic reproduction scripts are openly available under an FSF/OSI-approved license, with full COPE-compliant disclosure of AI-assisted engineering and human verification in Section 7.

### 4.3 Note de Soumission — *LMCS* via *Episciences* (`0 USD` APC, via Identifiant `HAL / arXiv` + `Zenodo`)

> Dear Editorial Board of *Logical Methods in Computer Science*,
>
> We submit our preprint **"AEGIS-JEPA-X: A Bifocal Neuro-Symbolic Exocortex for Non-Archimedean Constitutional Alignment Beyond Autoregressive LLMs"** (deposited with full LaTeX sources on HAL/arXiv and archived with code and proofs on Zenodo) for overlay peer review in LMCS. The formal contribution (`lean4/AsimovElenchusSpec.lean`, `Lean 4.15.0`, zero external dependencies, `0 sorry`, `0 Classical.choice`) establishes a dual-polarity specification methodology pairing nine constructive counterexamples against naive neural safety filters (`R1`–`R9`) with sixteen constructive soundness, transitivity (`prefersPolicy_trans`), list-inductive lexicographic optimality (`selectLexOptimal_lex_minimal`), and outward-rounded interval-bridge (`interval_cbf_lower_bound_sound`) theorems (`A1`–`A16`), coupled to a native Rust `.ltar` runtime attestation and decision daemon.
