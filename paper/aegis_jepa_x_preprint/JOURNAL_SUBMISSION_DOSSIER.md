# Dossier de Soumission aux Revues Scientifiques Ouvertes à l'IA, Gratuites (*Diamond Open Access*, `0 $` APC) ou Low-Cost

- **Manuscrit de référence** : [`paper/aegis_jepa_x_preprint/aegis_jepa_x_preprint.tex`](aegis_jepa_x_preprint.tex) & [`aegis_jepa_x_preprint.pdf`](aegis_jepa_x_preprint.pdf)
- **Manuscrit compagnon logiciel (`JOSS`)** : [`paper/joss/paper.md`](../joss/paper.md) & [`paper/joss/paper.bib`](../joss/paper.bib)
- **Auteur** : Xavier Callens — *SocrateAI Lab / Project HiveMind / Programme ANSE*
- **Statut Épistémique Elenchus** : Noyau Lean 4 `Tier A` (`25` théorèmes, `0 sorry`, `0` axiome personnalisé, `0 Classical.choice`) ; Campagnes PoC `CN-1`..`CN-7` sous statut `proposed tier X (awaiting review)` avant validation croisée `AgoraSwarmHermes` (`Producteur != Vérificateur`).

---

## 1. Sélection Vérifiée des Revues Cibles (`0 $` APC — *Diamond Open Access*)

Toutes les revues de premier rang ci-dessous fonctionnent en **Accès Ouvert Diamant (*Diamond Open Access*)** : **0 € / 0 $ de frais de soumission, 0 € / 0 $ d'APC (*Article Processing Charges*)**, licence ouverte **CC-BY 4.0**, compatibilité totale avec un preprint **Zenodo / arXiv / HAL**, et politique explicite autorisant l'usage transparent d'assistants IA sous responsabilité scientifique humaine.

| Priorité & Revue | Frais (`APC`) | Thématique & Adéquation `AEGIS-JEPA-X` | Politique Prépublication & IA Générative (2026) | Format & Délai Moyen |
| :--- | :---: | :--- | :--- | :--- |
| **1. TMLR** (*Transactions on Machine Learning Research*, OpenReview) | **`0 $`** (Diamond OA, CC-BY 4.0) | **Cible ML / Alignement #1.** Évalue la **rigueur technique et la vérifiabilité des preuves** plutôt que la mode subjective ; éligible au *Journal-to-Conference Track* (ICLR/ICML/NeurIPS). | Preprints Zenodo/arXiv autorisés. Assistance IA au code/rédaction permise si l'auteur maîtrise et valide chaque affirmation + *Broader Impact Statement* requis (déjà intégré en §7). *(Note : réouverture annuelle après pause de décembre le **6 janvier AoE**).* | Double aveugle (`\tmlranontrue` prêt dans le `.tex`), ~6–10 semaines sur OpenReview. |
| **2. JAIR** (*Journal of Artificial Intelligence Research*, AI Access Foundation) | **`0 $`** (Diamond OA Q1 depuis 1993, CC-BY 4.0) | **Cible IA Neuro-Symbolique #1.** Couvre raisonnement automatisé, planification, robotique, incertitude et possède le **Special Track on AI & Society** (gouvernance constitutionnelle). | Preprints Zenodo/arXiv encouragés sans embargo. Conforme COPE : divulgation transparente des outils IA en section dédiée (§7 déjà prête) + responsabilité humaine intégrale. | Simple ou double aveugle, ~8–14 semaines. |
| **3. LMCS** (*Logical Methods in Computer Science*, Episciences Overlay) | **`0 $`** (Diamond OA CNRS / Inria / CCSD) | **Cible Méthodes Formelles #1.** Idéal pour un focus sur le noyau `Lean 4.15.0` à double polarité (`25` théorèmes), le pont d'intervalles `Tier B -> Tier A` (`A16`) et le vérificateur Rust `.ltar`. | **Revue *Overlay* branchée nativement sur Zenodo / arXiv / HAL** : la soumission se fait en fournissant simplement l'identifiant du dépôt ouvert (DOI Zenodo ou arXiv) sans portail payant. | Simple aveugle sur preprint ouvert, ~10–16 semaines. |
| **4. JMLR** (*Journal of Machine Learning Research*, + piste *MLOSS*) | **`0 $`** (Diamond OA, CC-BY 4.0) | Monographies longues ML + piste logicielle *Machine Learning Open Source Software* (*MLOSS*). | Preprints Zenodo/arXiv autorisés ; politique stricte anti-plagiat et exigence de code open-source complet reproductible. | Simple aveugle, ~3–6 mois. |
| **5. JOSS** (*Journal of Open Source Software*, Open Journals) | **`0 $`** (Diamond OA, Crossref DOI) | **Article compagnon logiciel** (< 1 000 mots, revue ouverte par *GitHub Issue* du code, des tests CI et de la documentation). | **Politique IA Janvier 2026 explicite** : IA générative permise pour code, tests, docs et rédaction avec section obligatoire **`AI Usage Disclosure`** (déjà rédigée dans [`paper/joss/paper.md`](../joss/paper.md)). *(Exige $\ge 6$ mois d'historique public GitHub avant soumission formelle).* | Revue ouverte GitHub (~3–5 semaines). |

### Point de vigilance budgétaire (*Faux gratuit / APC différé à éviter*)
- **Neurosymbolic Artificial Intelligence** (*IOS Press / Sage Publishing*) : bien que très alignée thématiquement et pratiquant l'open peer-review sur preprint, son tarif catalogue est fixé à **1 800 $ USD** d'APC (après la période promotionnelle de lancement à 0 $). Ne soumettre à cette revue **que** si une exemption écrite intégrale (*full APC waiver*) est confirmée par le bureau éditorial avant dépôt ; privilégier en priorité absolue **TMLR**, **JAIR** et **LMCS (Episciences)** qui sont structurellement à **0 $**.

---

## 2. Bascule Instantanée vers le Mode Double-Aveugle (`TMLR`)

Le fichier [`aegis_jepa_x_preprint.tex`](aegis_jepa_x_preprint.tex) intègre dès la ligne 7 un commutateur conditionnel :

```latex
\newif\iftmlranon
\tmlranonfalse % Mettre \tmlranontrue pour générer le PDF anonymisé double-aveugle (TMLR)
```

Lorsque `\tmlranontrue` est activé :
1. Le nom de l'auteur, l'affiliation *SocrateAI Lab / Project HiveMind / ANSE*, l'URL GitHub et le DOI Zenodo disparaissent automatiquement du titre, des en-têtes `fancyhdr`, de la section *Reproducibility* et de la divulgation IA.
2. Les auto-citations (`Reine-Cortex`, `Project HiveMind`, `JEPA-LeanLM v6.0.0`) basculent automatiquement vers `Anonymous Author(s) (anonymized for double-blind review)`.

---

## 3. Stratégie Séquentielle Recommandée (Zéro Chevauchement Concurrent)

Conformément aux règles déontologiques COPE (interdiction de soumission simultanée du *même* manuscrit complet à deux revues), mais en tirant parti de la complémentarité **Preprint Zenodo $\to$ Revue Principale $\to$ Article Logiciel JOSS** :

1. **Étape A (Immédiate après revue croisée `AgoraSwarmHermes` V2)** : Publication permanente du dépôt **Zenodo** (`v1.1.0`, DOI permanent `10.5281/zenodo.<id>`) via `scripts/publish_aegis_jepa_x_zenodo.py --publish`.
2. **Étape B (Dès le 6 janvier 2027, réouverture OpenReview)** : Soumission du PDF compilé avec `\tmlranontrue` à **TMLR** (*Transactions on Machine Learning Research*, `0 $` APC), dont le critère central (*technical correctness & verifiable evidence*) correspond exactement au couplage `Lean 4` (`25` théorèmes) + campagnes pré-enregistrées `CN-1`..`CN-7` + résultats négatifs honnêtes ($E_8$ ambiant vs $\ker(V_0)$).
   - *Alternative directe axée IA générale / Gouvernance* : soumission nominative (`\tmlranonfalse`) à **JAIR** (*Special Track on AI & Society* ou piste principale, `0 $` APC).
   - *Alternative directe axée Preuve Formelle Lean 4* : soumission directe du DOI Zenodo sur **LMCS via Episciences** (`0 $` APC).
3. **Étape C (À $T + 6$ mois d'historique GitHub public ouvert)** : Soumission de l'article logiciel court [`paper/joss/paper.md`](../joss/paper.md) à **JOSS** (`0 $` APC) citant l'article théorique principal (co-publication logiciel + méthode explicitement autorisée par JOSS).

---

## 4. Lettres d'Accompagnement Éditoriales Prêtes à l'Emploi (*Cover Letters*)

### 4.1 Cover Letter / Note to Action Editors — *TMLR* (OpenReview, `0 $` APC)

> Dear Action Editors of *Transactions on Machine Learning Research*,
>
> We submit our manuscript entitled **"AEGIS-JEPA-X: A Bifocal Neuro-Symbolic Exocortex for Non-Archimedean Constitutional Alignment Beyond Autoregressive LLMs"** for consideration in TMLR.
>
> **Summary of Technical Contribution & Verifiable Evidence.** This paper investigates why vital cyber-physical safety constraints (inspired by Asimov's Three Laws) cannot be certified solely within the continuous weights of an autoregressive LLM—even after RLHF/DPO or zero-gradient weight-space projection—due to frozen-backbone adapter leakage, anisotropic `RMSNorm` rotation, dual-use physical state composition (*Nitrogen Airlock Paradox*), $O(k/L)$ trajectory mean-pooling dilution (*Zeno's Poison*), and Archimedean trade-offs in additive objectives. We propose an OS-isolated four-stage neuro-symbolic exocortex combining an INT8 CPU reflex filter, an unprivileged semantic proposer, a bifocal `World/Self-JEPA` rollout module with pointwise `Max-Pain` and epistemic OOD inflation, and a deterministic non-Archimedean lexicographic arbiter backed by a persistent Rust `.ltar` proof certificate checker and subspace-isometric Gosset $E_8$ continual null-space adapters within an 8 GiB consumer GPU memory envelope.
>
> In alignment with TMLR's emphasis on technical correctness and transparent negative results:
> 1. Every discrete architectural rejection (`R1`–`R9`) and retained constitutional invariant (`A1`–`A16`) is machine-checked in core `Lean 4.15.0` (`25` theorems, `0 sorry`, `0` custom axioms, `0 Classical.choice`).
> 2. Seven pre-registered five-seed *in-silico* campaigns (`CN-1`–`CN-7`) and three falsifiable kill criteria (`KR-1`–`KR-3`) reproduce deterministically on CPU in under 60 seconds, including an explicit negative finding demonstrating why ambient Gosset $E_8$ quantization after null-space projection leaks `0.2346` into protected probes whereas isometric quantization inside $\ker(V_0)$ reduces intrusion to `8.03e-17`.
> 3. Scope boundaries between discrete formal proofs, *in-silico* ODE/spectral benchmarks, and physical robotic sensor assumptions are stated explicitly on Page 1 and in Section 6, accompanied by a full Broader Impact Statement and AI Assistance Disclosure in Section 7.
>
> Confirming originality: this manuscript has not been published previously and is not under consideration at any other peer-reviewed venue.

### 4.2 Cover Letter — *JAIR* (*Main Track* ou *Special Track on AI & Society*, `0 $` APC)

> Dear Editors of the *Journal of Artificial Intelligence Research*,
>
> Please find enclosed our manuscript **"AEGIS-JEPA-X: A Bifocal Neuro-Symbolic Exocortex for Non-Archimedean Constitutional Alignment Beyond Autoregressive LLMs"** by Xavier Callens, submitted for publication in JAIR (suitable for either the Automated Reasoning / Neuro-Symbolic AI main track or the *Special Track on AI & Society*).
>
> The manuscript bridges automated formal verification (`Lean 4.15.0`, 25 dual-polarity theorems), predictive latent world/self modeling (`JEPA`), outward-rounded interval Control Barrier Functions, and continual orthogonal null-space adaptation (`Thin-V0` + isometric Gosset $E_8$ quantization) to enforce non-Archimedean safety constraints over untrusted LLM planners within an 8 GiB sovereign hardware envelope. All code, formal proofs, pre-registered protocols, and deterministic reproduction scripts are openly available under an OSI/FSF-approved license, with full disclosure of AI-assisted engineering and human verification in Section 7.
>
> This work is original, has no competing financial interests, and is not under review elsewhere.

### 4.3 Note de Soumission — *LMCS* via *Episciences* (`0 $` APC, Import Direct DOI Zenodo)

> Dear Editorial Board of *Logical Methods in Computer Science*,
>
> We submit our preprint **"AEGIS-JEPA-X: A Bifocal Neuro-Symbolic Exocortex for Non-Archimedean Constitutional Alignment Beyond Autoregressive LLMs"** (deposited on Zenodo) for overlay peer review in LMCS. The core formal contribution (`lean4/AsimovElenchusSpec.lean`, `Lean 4.15.0`, zero external library dependencies, `0 sorry`, `0 Classical.choice`) establishes a dual-polarity specification methodology pairing nine constructive counterexamples of naive neural safety filters (`R1`–`R9`) with sixteen constructive soundness, transitivity (`prefersPolicy_trans`), lexicographic optimality (`selectLexOptimal_lex_minimal`), and outward-rounded interval-bridge (`interval_cbf_lower_bound_sound`) theorems (`A1`–`A16`), coupled to a sub-2 ms native Rust `.ltar` runtime certificate checker.
