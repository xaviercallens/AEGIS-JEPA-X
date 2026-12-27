# AEGIS-JEPA-X

**Exocortex Neuro-Symbolique Complémentaire aux LLM pour un Alignement Constitutionnel d'Inspiration Asimovienne**  
*Vision, Concept Dialectique, Architecture Bifocale (`GWAYA` / `Réflexive-JEPA-X` / `Reine-Cortex P₀` / `Lean 4`) et Spécification Formelle sous Registre Elenchus*

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
[![Lean 4 Kernel](https://img.shields.io/badge/Lean_4-21_Theorems_%7C_0_sorry-success)](lean4/AsimovElenchusSpec.lean)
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

## Structure du Dépôt (Extension Project HiveMind)

```text
AEGIS-JEPA-X/
├── docs/
│   ├── ARCHITECTURE_SPEC_FR.md        # Spécification complète (Sections 1 à 5, EP-1..EP-6, budget <= 8 Go VRAM)
│   └── HIVEMIND_EXTENSION_BRIDGE.md   # Pont d'intégration avec Project HiveMind (E₈, Thin-V₀, Nanoda, R-64)
├── lean4/
│   ├── AsimovElenchusSpec.lean        # Noyau formel Lean 4 à double polarité : 21 théorèmes (R1–R9 & A1–A12)
│   ├── lakefile.lean                  # Configuration Lake Core Lean 4 pur (sans dépendance externe)
│   └── lean-toolchain                 # leanprover/lean4:v4.15.0
├── prereg/
│   └── AEGIS-CN-01.json               # Protocole pré-enregistré : Contrôles CN-1..CN-6 et Kill Rules KR-1..KR-3
├── src/aegis_jepa_x/
│   ├── types.py                       # Tiers Elenchus, certificats de politiques, décisions Fail-Closed & reçus R-64
│   ├── stage0_laya_reflex.py          # Étage 0 : Triage réflexe Système 1 CPU (< 35 ms) & anti-injection NoulHead
│   ├── stage1_proposer.py             # Étage 1 : Proposeur Sémantique Tier C sans capacité d'actionnement
│   ├── stage2_bifocal_jepa.py         # Étage 2 : World-JEPA-X + Self-JEPA + Max-Pain + ancres de courbure O3 + J_stp
│   ├── stage3_elenchus_gate.py        # Étage 3 : Solveur CBF d'intervalles sortants + Juge lexicographique Loi 1 ≻ 2 ≻ 3
│   ├── reine_cortex_p0.py             # Projecteur Reine-Cortex Thin-V₀, clôture fédérée ker(V₀), codec E₈ & garde SHA-256
│   ├── lean_verifier.py               # Jalon M1 : LeanKernelVerifier + audit comment-stripped + reçu SHA-256 Tier A
│   ├── negative_controls.py           # Jalon M2 : Banc d'essai déterministe (5 seeds appariées) CN-1..CN-6 & KR-1..KR-3
│   ├── hivemind_bridge.py             # Connecteur dynamique vers Project HiveMind avec repli souverain autonome
│   └── cli.py                         # CLI `aegis-jepa-x`
├── scripts/
│   ├── lean_axioms_gate.py            # Porte d'audit statique et noyau des axiomes Lean 4
│   ├── prereg_lint.py                 # Validateur strict du pré-enregistrement JSON
│   └── run_all_gates.py               # Exécution reproductible complète + scellement SHA-256
└── tests/                             # Suite Pytest complète (noyau Lean 4, pipeline 4 étages, CN-1..CN-6, pont HiveMind)
```

---

## Démarrage Rapide & Vérification Reproductible

### 1. Vérifier le noyau formel Lean 4 (`Tier A`)

```bash
cd lean4 && lake env lean AsimovElenchusSpec.lean
python3 scripts/lean_axioms_gate.py --static lean4/AsimovElenchusSpec.lean --verify-kernel
```

### 2. Installer l'extension Python et exécuter les portes d'audit & tests

```bash
uv pip install -e ".[dev]"
pytest -q
python3 scripts/run_all_gates.py
```

### 3. Commandes CLI `aegis-jepa-x`

```bash
aegis-jepa-x verify-lean
aegis-jepa-x run-controls --seeds 5
aegis-jepa-x demo-airlock
aegis-jepa-x audit-hivemind-bridge
```

---

## Documentation Complète

- **[Spécification Architecturale & Formelle Complète (FR)](docs/ARCHITECTURE_SPEC_FR.md)** — Diagnostic épistémologique, 6 expériences de pensée (`EP-1` à `EP-6`), architecture bifocale, budget matériel `≤ 8 Go VRAM`, inventaire des 21 théorèmes Lean 4 et protocole expérimental.
- **[Pont d'Extension Project HiveMind](docs/HIVEMIND_EXTENSION_BRIDGE.md)** — Interfaçage avec `hivemind.jepa.nullspace_e8_codec`, `lean4_kernel_cache_optimizer` et `s35_03_elenchus_leanlib_sundials_r64`.
- **[Protocole Pré-Enregistré `AEGIS-CN-01`](prereg/AEGIS-CN-01.json)** — Hypothèses chiffrées, distributions d'entrée exécutables, contrôles négatifs `CN-1` à `CN-6` et critères d'abandon `KR-1` à `KR-3`.

## Licence

Distribué sous licence **GNU Affero General Public License v3.0 or later (`AGPL-3.0-or-later`)**, en cohérence avec [Project HiveMind](https://github.com/xaviercallens/HiveMind).
