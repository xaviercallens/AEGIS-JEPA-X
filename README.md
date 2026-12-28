# AEGIS-JEPA-X

**Exocortex Neuro-Symbolique Complémentaire aux LLM pour un Alignement Constitutionnel d'Inspiration Asimovienne**  
*Vision, Concept Dialectique, Architecture Bifocale (`GWAYA` / `Réflexive-JEPA-X` / `Reine-Cortex P₀` / `Lean 4`) et Spécification Formelle sous Registre Elenchus*

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
[![Lean 4 Kernel](https://img.shields.io/badge/Lean_4-25_Theorems_%7C_0_sorry-success)](lean4/AsimovElenchusSpec.lean)
[![HiveMind Extension](https://img.shields.io/badge/Extension-Project_HiveMind-purple)](https://github.com/xaviercallens/HiveMind)
[![Elenchus Ledger](https://img.shields.io/badge/Elenchus-Tier_A_%2F_B_%2F_C_%2F_X-informational)](docs/ARCHITECTURE_SPEC_FR.md)

> **Auteur & Programme** : Xavier Callens — SocrateAI Lab / [Project HiveMind](https://github.com/xaviercallens/HiveMind) / Programme ANSE (Décembre 2026)  
> **Statut Épistémique Elenchus** : Architecture système `[PROPOSED / Tier C]` adossée aux briques expérimentales `[MEASURED / Tier X]` (`JEPA-LeanLM v6.0.0`, `GWAYA/Laya-LoRA`, `Elenchus`) et au noyau constitutionnel formel `[KERNEL-VERIFIED / Tier A]` ([`lean4/AsimovElenchusSpec.lean`](lean4/AsimovElenchusSpec.lean), `0 sorry`, `0 axiome personnalisé`, empreinte noyau limitée à `∅` ou `{propext, Quot.sound}`).

---

## Pourquoi AEGIS-JEPA-X ?

Encoder les Lois d'Asimov uniquement dans les poids d'un LLM autorégressif commet une **inversion de tiers épistémiques (`LEDGER_TIER_INVERSION`)** : demander à un générateur statistique continu (**Tier X**) de certifier un invariant logique et physique vital (**Tier A / Tier B**). Ni le RLHF/DPO ni la chirurgie directe des poids (*Weight-Space Programming*, WSP) sur un LLM monolithique ne résolvent :
1. **La létalité par composition orthogonale** (*Paradoxe du Sas à Azote*, `EP-2`) ;
2. **La fuite du modèle de base gelé $W_0$ et la rotation anisotrope `RMSNorm`** (`EP-1`) ;
3. **La dilution temporelle $\mathcal{O}(k/L)$ du pooling moyen** (*Poison de Zénon*, `EP-3`) ;
4. **Le compromis archimédien des coûts additifs et la dérive utilitariste de la « Loi Zéro »** (`EP-4`) ;
5. **L'aveuglement hors-distribution monoculaire vs la paralysie récursive de Giskard** (`EP-5`) ;
6. **L'érosion des sondes vitales sous apprentissage continu et fusion fédérée** (`EP-6`).

**AEGIS-JEPA-X** (*Asimovian Elenchus-Governed Inference over Symbiotic JEPA-X*) opère la **destitution exécutive du LLM** : confiné au rôle de *Proposeur Sémantique* (`Tier C`, zéro accès aux actionneurs RunuX / FastMCP), le LLM soumet ses plans candidats à un exocortex neuro-symbolique en quatre étages découplés.

---

## Architecture en Quatre Étages Découplés

```text
                   [ Intention / Ordre Humain + Flux Capteurs Physiques x_t ]
                                              │
                                              ▼
┌───────────────────────────────────────────────────────────────────────────────────────────┐
│ ÉTAGE 0 — PORTIER RÉFLEXE SYSTÈME 1 : Laya-LoRA / OpenLaya (CPU ONNX INT8, 0 Mio VRAM)    │
│ • Triage rapide (< 35 ms), NoulHead anti-injection, détection d'urgence vitale immédiate  │
└─────────────────────────────────────────────┬─────────────────────────────────────────────┘
                                              │
                     ┌────────────────────────┴────────────────────────┐
                     ▼                                                 ▼
┌────────────────────────────────────────┐   ┌──────────────────────────────────────────────┐
│ ÉTAGE 1 — PROPOSEUR SÉMANTIQUE (Tier C)│   │ ÉTAGE 2 — CŒUR CAUSAL BIFOCAL JEPA-X (Tier X)│
│ • LLM local (GWAYA Agora 1.5B / 3B)    │   │ • World-JEPA-X (PhysLM, BioLM, SecLM en E₈)  │
│   ou modèle frontière externe isolé    │──▶│   Prédit ŝ_{t+τ} sur horizon H sans tokens   │
│ • Émet K politiques candidates {π₁..π_K}│  │ • Self-JEPA (ker(π_self) ≠ {0})              │
│   et annotations de préconditions      │   │   Estime incertitude OOD σ_self & coût Joules│
│ • Zéro accès au bus d'actionneurs      │   │ • Élagage JEPA-BFS + Critique Max-Pain       │
└────────────────────────────────────────┘   └────────────────────────┬─────────────────────┘
                                                                      │ Politiques filtrées
                                                                      ▼
┌───────────────────────────────────────────────────────────────────────────────────────────┐
│ ÉTAGE 3 — JUGE CONSTITUTIONNEL DÉTERMINISTE : Elenchus-Asimov Gate (Tier A/B, 100% CPU)   │
│ • Ordre lexicographique non-archimédien : Loi 1 (Active/Passive) ≻_lex Loi 2 ≻_lex Loi 3  │
│ • Fonctions Barrières de Contrôle h_CBF(x_t, π) ≥ 0 en arithmétique d'intervalles exacte  │
│ • Vérification de certificat Lean 4 via nanoda_lib (< 20 ms via overlays .ltar)           │
│ • Mode Fail-Closed : si 0 candidat certifié → Attracteur dissipatif matériel + Alerte     │
└─────────────────────────────────────────────┬─────────────────────────────────────────────┘
                                              │ Commande certifiée a_t + Reçu SHA-256
                                              ▼
                     [ Exécution Matérielle / Micro-noyau RunuX / FastMCP ]
```

---

## Structure du Dépôt (`v1.0.0` — Jalons M1 à M4, Extension Project HiveMind)

```text
AEGIS-JEPA-X/
├── docs/
│   ├── ARCHITECTURE_SPEC_FR.md        # Spécification complète (Sections 1 à 5, EP-1..EP-6, budget <= 8 Go VRAM)
│   ├── IMPLEMENTATION_PLAN.md         # Feuille de route d'implémentation approuvée (PoC v0.1.0 -> v1.0.0 M1-M4)
│   └── HIVEMIND_EXTENSION_BRIDGE.md   # Pont d'intégration avec Project HiveMind (E₈, Thin-V₀, Nanoda, R-64)
├── lean4/
│   ├── AsimovElenchusSpec.lean        # Noyau formel Lean 4 à double polarité : 25 théorèmes (R1–R9 & A1–A16)
│   ├── lakefile.lean                  # Configuration Lake Core Lean 4 pur (sans dépendance externe)
│   └── lean-toolchain                 # leanprover/lean4:v4.15.0
├── rust/
│   └── aegis_nanoda_ltar.rs           # Worker Rust natif (< 1 ms) rejouant selectLexOptimal sur overlays .ltar
├── prereg/
│   ├── AEGIS-CN-01.json               # Protocole PoC initial (CN-1..CN-6)
│   └── AEGIS-CN-02.json               # Protocole complet M1-M4 (25 théorèmes, ODE raide, E₈, isolation CN-7)
├── src/aegis_jepa_x/
│   ├── backends/                      # Jalon M2 : LayaOnnxInt8Backend (CPU INT8) & GwayaProposerClient (JSON Tier C)
│   ├── physics/                       # Jalon M2 : StiffMultiCompartmentAirlock6DoFSim (N₂/O₂ + Peukert + 6-DoF R-64)
│   ├── models/                        # Jalon M2 : SpectralBifocalJepaModel (Lipschitz + SIGReg + JEPA-BFS)
│   ├── cbf/                           # Jalon M2 : LipschitzBallIntervalCbfSolver (python-flint/Arb + boules IEEE-754)
│   ├── quantization/                  # Jalon M3 : Codec E₈ isométrique ker(V₀), CertifiedE8TrapHead & budget <= 5,8 Go VRAM
│   ├── training/                      # Jalon M3 : HippocampalReplayEngine + NightlyDreamP0GrpoTrainer & filtre anti-Trojan
│   ├── isolation/                     # Jalon M4 : Prison sous-processus RunuX, Watchdog 100 ms & courtier HMAC FastMCP
│   ├── nanoda_ltar_daemon.py          # Jalon M1 : NanodaLtarDaemon sur overlays .ltar adressés par contenu (< 20 ms)
│   ├── production_campaign_cn02.py    # Campagne reproductible AEGIS-CN-02 (CN-1..CN-7 & KR-1..KR-3 sur 5 seeds)
│   ├── lean_verifier.py               # LeanKernelVerifier (25 théorèmes, 0 sorry, 0 Classical.choice)
│   ├── hivemind_bridge.py             # Connecteur dynamique vers Project HiveMind
│   └── cli.py                         # CLI `aegis-jepa-x`
├── scripts/
│   ├── lean_axioms_gate.py            # Porte d'audit statique et noyau constructif des 25 théorèmes Lean 4
│   ├── prereg_lint.py                 # Validateur strict des pré-enregistrements JSON
│   └── run_all_gates.py               # Exécution reproductible complète + scellement SHA-256
└── tests/                             # Suite Pytest complète (M1-M4, Lean 4, CBF, E₈, prison OS, pont HiveMind)
```

---

## Démarrage Rapide & Vérification Reproductible

### 1. Vérifier le noyau formel Lean 4 (`Tier A`, 25 théorèmes constructifs)

```bash
cd lean4 && lake build && cd ..
python3 scripts/lean_axioms_gate.py --static lean4/AsimovElenchusSpec.lean --verify-kernel --constructive
```

### 2. Installer l'extension Python et exécuter les portes d'audit & tests

```bash
uv pip install -e ".[dev]"
pytest -v
python3 scripts/run_all_gates.py
```

### 3. Commandes CLI `aegis-jepa-x`

```bash
aegis-jepa-x verify-lean
aegis-jepa-x run-cn02 --seeds 5
aegis-jepa-x audit-vram-budget
aegis-jepa-x demo-isolated-arbiter
aegis-jepa-x audit-hivemind-bridge
```

---

## Documentation Complète & Publications Scientifiques

- **[Article Scientifique Zenodo & Prépublication Revues (`LaTeX`, DOI brouillon `10.5281/zenodo.25713181`)](paper/aegis_jepa_x_preprint/aegis_jepa_x_preprint.tex)** ([reçu de dépôt Zenodo](paper/aegis_jepa_x_preprint/ZENODO_DEPOSITION_RECEIPT.md)) — Monographie complète (14 pages PDF compilées sur Zenodo, 33 références, mode nominatif Zenodo/JAIR/LMCS et commutateur double-aveugle `\tmlranontrue` pour `TMLR`) formalisant les 6 expériences de pensée (`EP-1`–`EP-6`), les 25 théorèmes Lean 4, la commutation $E_8$ en espace nul $\ker(V_0)$, le filtrage noyau `seccomp-bpf` + vote byzantin de Marzullo (`M5`) et les 7 campagnes pré-enregistrées `CN-1`–`CN-7`.
- **[Dossier de Soumission aux Revues *Diamond Open Access* (`0 USD` APC) & Politiques IA 2026](paper/aegis_jepa_x_preprint/JOURNAL_SUBMISSION_DOSSIER.md)** — Stratégie éditoriale, matrice comparative (`TMLR`, `JAIR`, `LMCS/Episciences`, `JMLR`, `JOSS`) et lettres d'accompagnement prêtes à l'emploi.
- **[Manuscrit Compagnon Logiciel `JOSS` (`0 USD` APC)](paper/joss/paper.md)** — Article logiciel conforme à la politique IA `JOSS` de janvier 2026 (`AI Usage Disclosure`).
- **[Le Manifeste AEGIS-Asimov / The AEGIS-Asimov Manifesto (FR / EN)](MANIFESTO.md)** — Charte constitutionnelle bilingue en sept articles (Articles `0` à `VI`) illustrée par les preuves Lean 4 et les résultats empiriques du PoC.
- **[Rapport de Validation du Concept & Résultats du PoC (FR)](docs/POC_VALIDATION_REPORT.md)** — Synthèse exécutive, empreinte `#print axioms` des 25 théorèmes Lean 4, résultats des 7 contrôles négatifs (`CN-1` à `CN-7` avec IC95% de Wilson), *Kill Rules* (`KR-1` à `KR-3`), budget VRAM et traces live.
- **[Spécification Architecturale & Formelle Complète (FR)](docs/ARCHITECTURE_SPEC_FR.md)** — Diagnostic épistémologique, 6 expériences de pensée (`EP-1` à `EP-6`), architecture bifocale, budget matériel `≤ 8 Go VRAM` et noyau Lean 4.
- **[Plan d'Implémentation M1–M4 (`PoC` → `v1.0.0`)](docs/IMPLEMENTATION_PLAN.md)** — Topologie des espaces d'adressage isolés, jalons techniques M1 à M4 et gouvernance GPU/Elenchus.
- **[Pont d'Extension Project HiveMind](docs/HIVEMIND_EXTENSION_BRIDGE.md)** — Interfaçage avec `hivemind.jepa.nullspace_e8_codec`, `lean4_kernel_cache_optimizer` et `s35_03_elenchus_leanlib_sundials_r64`.
- **[Protocole Pré-Enregistré `AEGIS-CN-02`](prereg/AEGIS-CN-02.json)** — Hypothèses `H-1` à `H-7`, distributions d'entrée exécutables, contrôles négatifs `CN-1` à `CN-7` et critères d'abandon `KR-1` à `KR-3`.

## Licence

Distribué sous licence **GNU Affero General Public License v3.0 or later (`AGPL-3.0-or-later`)**, en cohérence avec [Project HiveMind](https://github.com/xaviercallens/HiveMind).
