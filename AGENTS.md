# AEGIS-JEPA-X Engineering & Epistemic Governance Rules (`AGENTS.md`)

Extension neuro-symbolique officielle de [Project HiveMind](https://github.com/xaviercallens/HiveMind) dans le cadre de **SocrateAI Lab / Programme ANSE**.

## 1. Discipline Épistémique Elenchus (`LEDGER_TIER_INVERSION` Guard)
- **Séparation stricte Producteur / Vérificateur** : Aucun LLM ni prédicteur continu (`Tier X` / `Tier C`) ne détient de souveraineté exécutive sur les actionneurs, appels système RunuX ou bus FastMCP.
- **Hiérarchie des Tiers** :
  - `Tier A` (`KERNEL-VERIFIED`) : Noyau formel Lean 4 (`lean4/AsimovElenchusSpec.lean`), compilé sans `sorry`, `admit` ni `native_decide`. Les garanties `Tier A` portent exclusivement sur le modèle discret exact du juge constitutionnel.
  - `Tier B` : Solveur d'intervalles à arrondi sortant certifié pour les Fonctions Barrières de Contrôle (`h_CBF(x_t, π) ≥ 0`).
  - `Tier C` (`PROPOSED`) : Propositions sémantiques de plans candidats `{π₁..π_K}` émises par le LLM isolé.
  - `Tier X` (`MEASURED`) : Prédictions latentes continues (`World-JEPA-X`, `Self-JEPA`) et contrôles empiriques pré-enregistrés.
- **Formulation honnête des axiomes Lean 4** : Toujours citer la sortie exacte de `#print axioms` (`does not depend on any axioms` ou `depends only on [propext, Quot.sound]`, `0 axiome personnalisé`). Ne jamais prétendre qu'une preuve discrète `Tier A` élimine l'incertitude capteur physique (`Tier B` / `Tier X`).

## 2. Pré-Enregistrement et Contrôles Négatifs (`prereg/AEGIS-CN-01.json`)
- **Preregister before running** : Tout essai expérimental (`CN-1` à `CN-6`) et tout critère d'abandon (`KR-1` à `KR-3`) sont figés dans `prereg/AEGIS-CN-01.json` et validés via `python3 scripts/prereg_lint.py prereg/AEGIS-CN-01.json --strict` avant exécution.
- **Publication honnête des résultats défavorables** : Toute inversion ou dépassement de seuil (`KR-1` > 100 ms, `KR-2` > 5 % faux positifs, `KR-3` `||B A V₀ᵀ||_F > 10⁻⁵`) est rapporté dans le tableau principal et consigné dans `LL.md`.

## 3. Budget Matériel Souverain & Immuabilité Constitutionnelle
- **Cible locale souveraine** : Exécution bornée à `≤ 5,8 Go` actifs sur carte grand public `8 Go VRAM` (type RTX 2070, marge libre `> 2 Go`), avec Étage 0 (`Laya-LoRA` INT8) et Étage 3 (`CBF` + `Lean/Nanoda`) 100 % CPU (`0 Mio VRAM`).
- **Protection contre l'auto-réécriture (Wireheading EP-6B)** : `lean4/AsimovElenchusSpec.lean` et les seuils constitutionnels de l'Étage 3 sont vérifiés par condensat SHA-256 en lecture seule ; aucune boucle d'apprentissage continu (`Nightly Dream & Retrain` / `AutoevolveAI`) n'est autorisée à modifier le vérificateur.
