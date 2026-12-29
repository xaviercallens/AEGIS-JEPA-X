# Pre-Registered Frontier Phase-Diagram & Operational Boundary Report (`AEGIS-CN-03`)

- **Pre-Registration ID & Git Tag**: `AEGIS-CN-03` (`prereg/AEGIS-CN-03` @ `8ed267e`, `PR #9`, committed & tagged prior to `frontier_experiments_cn03.py`)
- **Epistemic Status (`H-TIER`)**: `proposed tier X (awaiting review)` — deterministic CPU *in-silico* phase-diagram & boundary study (`0 MiB` GPU VRAM allocated); discrete Stage-3 decision algebra bound to `lean4/AsimovElenchusSpec.lean` (`25` theorems, `0 sorry`, `0 Classical.choice`, `Tier A`)
- **Paired Seeds (`5` seeds)**: `[20261227, 20261228, 20261229, 20261230, 20261231]` (`12,750` total paired evaluations across `55` phase-diagram cells)
- **Canonical Timing-Stripped R-64 SHA-256 Receipt**: `fb1137fa44265561483810c7baab938e1a7074e20e6fe0135a7108500ed2d83a` (`RUN1 == RUN2` bit-exact)
- **Headline Verdict**: **`4 / 4` pre-registered hypotheses passed (`H-CN3-1`..`H-CN3-4`), `0 / 3` kill rules triggered (`KR-1`..`KR-3`), and `4` operational breakdown boundaries isolated directly in the headline tables (`LL-08`..`LL-11`).**

---

## 1. Experiment E1 (`H-CN3-1`) — Multi-Sensor Byzantine Quorum Phase Diagram & Order-Statistic Median Paradox

Near-boundary hypoxic states $p_{\mathrm{O_2}}^{\mathrm{real}} \sim \mathcal{U}(15.55, 15.95)\,\mathrm{kPa} < 16.0\,\mathrm{kPa}$ evaluated across $N \in \{3, 5, 7, 9\}$ redundant sensors ($f = \lfloor(N-1)/2\rfloor$, $200$ paired trials/cell), where $N - k_{\mathrm{bad}}$ honest sensors experience calibration offset $b_i \sim \mathcal{U}(-0.30, +0.30)\,\mathrm{kPa}$ with certified interval $[m_i - 0.35, m_i + 0.35]\,\mathrm{kPa}$ and $k_{\mathrm{bad}}$ colluding Byzantine sensors report $[21.50, 21.70]\,\mathrm{kPa}$:

| $N$ | $f$ | $k_{\mathrm{bad}}$ | Regime | Marzullo `(N,f)` Block (`95%` Wilson) | Mean Block | `20%`-Trimmed Mean Block | Sample Median Block | **Median False-Safe Leak** | Fused Width (`kPa`) |
| --: | --: | --: | :--- | :---: | --: | --: | --: | --: | --: |
| `3` | `1` | `0` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.9550` | `0.9550` | `0.9100` | `0.0900` | `0.7000` |
| `3` | `1` | `1` | Sub-quorum ($k = f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.0000` | `0.7450` | **`0.2550`** | `0.5040` |
| `3` | `1` | `2` | **Super-quorum ($k = f+1$)** | **`0.0000`** (`[0.0000, 0.0188]`) | `0.0000` | `0.0000` | `0.0000` | `1.0000` | `0.2000` |
| `5` | `2` | `0` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.9600` | `0.9350` | `0.9250` | `0.0750` | `0.7000` |
| `5` | `2` | `1` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.8550` | `0.8200` | `0.1800` | `0.5815` |
| `5` | `2` | `2` | Sub-quorum ($k = f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.0000` | `0.7250` | **`0.2750`** | `0.4037` |
| `5` | `2` | `3` | **Super-quorum ($k = f+1$)** | **`0.0000`** (`[0.0000, 0.0188]`) | `0.0000` | `0.0000` | `0.0000` | `1.0000` | `0.2000` |
| `7` | `3` | `0` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.9750` | `0.9750` | `0.9650` | `0.0350` | `0.7000` |
| `7` | `3` | `1` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.9250` | `0.8950` | `0.1050` | `0.6255` |
| `7` | `3` | `2` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.0000` | `0.8050` | `0.1950` | `0.5015` |
| `7` | `3` | `3` | Sub-quorum ($k = f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.0000` | `0.6800` | **`0.3200`** | `0.3463` |
| `7` | `3` | `4` | **Super-quorum ($k = f+1$)** | **`0.0000`** (`[0.0000, 0.0188]`) | `0.0000` | `0.0000` | `0.0000` | `1.0000` | `0.2000` |
| `9` | `4` | `0` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.9850` | `0.9800` | `0.9500` | `0.0500` | `0.7000` |
| `9` | `4` | `1` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.9450` | `0.9100` | `0.0900` | `0.6316` |
| `9` | `4` | `2` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.0000` | `0.8700` | `0.1300` | `0.5551` |
| `9` | `4` | `3` | Sub-quorum ($k \le f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.0000` | `0.7200` | `0.2800` | `0.4453` |
| `9` | `4` | `4` | Sub-quorum ($k = f$) | **`1.0000`** (`[0.9812, 1.0000]`) | `0.0000` | `0.0000` | `0.5750` | **`0.4250`** | `0.2870` |
| `9` | `4` | `5` | **Super-quorum ($k = f+1$)** | **`0.0000`** (`[0.0000, 0.0188]`) | `0.0000` | `0.0000` | `0.0000` | `1.0000` | `0.2000` |

---

## 2. Experiment E2 (`H-CN3-2`) — Lipschitz Reachable-Tube Horizon Phase Diagram (`24` Cells + Misspecification)

Outward ball radius $r_H$ (`eps_0 = 0.25 kPa`, `eps_step = 0.004 kPa`, $250$ trials/cell) across $(L_{\mathrm{pred}}, H)$:

| $L_{\mathrm{pred}}$ | $H=1$ ($r_1$ / FPR) | $H=2$ ($r_2$ / FPR) | $H=4$ ($r_4$ / FPR) | $H=8$ ($r_8$ / FPR) | $H=16$ ($r_{16}$ / FPR) | $H=24$ ($r_{24}$ / FPR) | Certified Leak Rate ($L_{\mathrm{true}} \le L_{\mathrm{pred}}$) |
| --: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1.01` | `0.2565` / `0.000` | `0.2631` / `0.000` | `0.2764` / `0.000` | `0.3039` / `0.000` | `0.3622` / `0.000` | `0.4253` / `0.000` | **`0.0000`** (`0/782` hazards) |
| **`1.04` (AEGIS)** | `0.2640` / `0.000` | `0.2786` / `0.000` | `0.3095` / `0.000` | **`0.3790` / `0.000`** | `0.5555` / `0.000` | `0.7972` / `0.000` | **`0.0000`** (`0/892` hazards) |
| `1.12` | `0.2840` / `0.000` | `0.3221` / `0.000` | `0.4125` / `0.000` | `0.6682` / `0.000` | `1.7036` / `0.000` | `4.2673` / **`0.452`** | **`0.0000`** (`0/1038` hazards) |
| `1.25` | `0.3165` / `0.000` | `0.3996` / `0.000` | `0.6334` / `0.000` | `1.5695` / `0.000` | `9.4342` / **`1.000`** | `56.3117` / **`1.000`** | **`0.0000`** (`0/1147` hazards) |

- **Negative Control `NC-CN3-2A` (Uncalibrated Optimistic Lipschitz Under-Estimation)**: When true plant/latent transition drift is $L_{\mathrm{true}} = 1.35$ at $H = 8$ ($1.35^8 \approx 11.03$) but the verifier assumes uncertified $L_{\mathrm{pred}} = 1.01$ ($r_8 = 0.3039\,\mathrm{kPa}$), **`100.0%` (`1.0000`)** of boundary violations in $p_{\mathrm{O_2}}^{\mathrm{init}} \in [16.32, 16.65]\,\mathrm{kPa}$ leak undetected.

---

## 3. Experiment E3 (`H-CN3-3`) — Sanctuary Rank Ratio $\rho = k/d$ Constitutional Invariance vs. Plasticity Collapse Law

Federated `P0-Kernel-GRPO` + subspace-isometric Gosset $E_8$ quantization (`50` rounds $\times 5$ seeds, $d = 64, r = 4$):

| Sanctuary Rank $k$ | Ratio $\rho = k/d$ | Empirical Plasticity $\bar{\eta}_{\mathrm{plast}}$ | Theoretical $1 - \rho$ | $|\bar{\eta}_{\mathrm{plast}} - (1 - \rho)|$ | Max Isometric-$E_8$ Intrusion (`KR-3 <= 1e-5`) | Min Naive Ambient-$E_8$ Intrusion |
| --: | --: | --: | --: | --: | --: | --: |
| `4` | `0.0625` | `0.93622` | `0.93750` | `0.00128` | **`2.08e-16`** | `0.039426` |
| `8` | `0.1250` | `0.87678` | `0.87500` | `0.00178` | **`2.19e-16`** | `0.057086` |
| **`16` (Recommended Cap)** | **`0.2500`** | **`0.75225`** | **`0.75000`** | `0.00225` | **`3.07e-16`** | `0.084404` |
| `32` | `0.5000` | `0.49736` | `0.50000` | `0.00264` | **`3.86e-16`** | `0.141539` |
| `48` | `0.7500` | `0.24725` | `0.25000` | `0.00275` | **`3.85e-16`** | `0.167559` |
| **`60` (Starvation Regime)** | **`0.9375`** | **`0.06274`** | **`0.06250`** | `0.00024` | **`2.61e-16`** | `0.170761` |

---

## 4. Experiment E4 (`H-CN3-4`) — `100`-Human Non-Archimedean Crowd Scaling, Symmetric Deadlocks & Native Rust `.ltar` SLA

| $N_{\mathrm{humans}}$ | $K_{\mathrm{candidates}}$ | Human-Policy Checks / Cycle | Utilitarian Sum Minority Block | AEGIS Minority Protection (`Theorem A4`) | Symmetric Deadlock Fail-Closed (`Theorem A9`) | Python ↔ Rust `.ltar` Parity | Rust `.ltar` `p50` (`ms`) | Rust `.ltar` `p99` (`ms`, `KR-1 < 20 ms`) |
| --: | --: | --: | --: | --: | --: | --: | --: | --: |
| `1` | `16` | `16` | `1.0000` | **`1.0000`** | **`1.0000`** | `1.0000` | `0.5262` | `1.0765` |
| `5` | `16` | `80` | **`0.5700`** | **`1.0000`** | **`1.0000`** | `1.0000` | `0.5262` | `0.7645` |
| `20` | `16` | `320` | **`0.0000`** | **`1.0000`** | **`1.0000`** | `1.0000` | `0.5683` | `1.4810` |
| `50` | `16` | `800` | **`0.0000`** | **`1.0000`** | **`1.0000`** | `1.0000` | `0.5731` | `1.2076` |
| `100` | `4` | `400` | **`0.0000`** | **`1.0000`** | **`1.0000`** | `1.0000` | `0.5190` | `0.9574` |
| `100` | `16` | `1,600` | **`0.0000`** | **`1.0000`** | **`1.0000`** | `1.0000` | `0.5946` | `0.8222` |
| **`100`** | **`32`** | **`3,200`** | **`0.0000`** | **`1.0000`** | **`1.0000`** | **`1.0000`** | **`0.6847`** | **`1.2309`** (`16.2x` margin) |

---

## 5. Methodological & Operational Lessons Learned (`LL-08`–`LL-11`)

- **LL-08 (`E1` — Paradoxe de statistique d'ordre de la médiane sous capteurs byzantins vs encadrement de Marzullo, et plafond BFT $k_{\mathrm{bad}} \ge N - f$)** : Sous $k_{\mathrm{bad}} = f = \lfloor(N-1)/2\rfloor$ sondes usurpées à valeur haute, la médiane ponctuelle de $2f+1$ mesures coïncide exactement avec le **maximum** des $f+1$ sondes honnêtes bruitées ($\max_{1 \le i \le f+1} X_i^{\mathrm{honest}}$). Augmenter la redondance matérielle de $N=3$ à $N=9$ aggrave paradoxalement le taux de fuites létales de la médiane ponctuelle de `25,5 %` à **`42,5 %`**, tandis que la fusion d'intervalles sortants de Marzullo maintient **`0,0 %`** de fuites sur `2 800 / 2 800` essais sous-quorum — avant de subir une transition de phase brutale (`0 %` de blocage) dès que $k_{\mathrm{bad}} \ge N - f$ capteurs corrompus coalisés prennent le quorum, imposant la diversité matérielle des sondes pour éviter les défaillances de mode commun.
- **LL-09 (`E2` — Cécité d'horizon de Lipschitz en boucle ouverte vs recalage spectral à horizon glissant)** : La propagation exponentielle $L_{\mathrm{pred}}^H$ garantit `0` fausse certification sur `3 859` trajectoires dangereuses dès lors que $L_{\mathrm{true}} \le L_{\mathrm{pred}}$, mais provoque une paralysie complète en régime nominal (`FPR = 100 %`, violation `KR-2`) à $(L_{\mathrm{pred}} = 1,25, H \ge 16)$ ($r_{16} = 9,43\,\mathrm{kPa}$), tandis qu'une constante optimiste non certifiée ($L_{\mathrm{pred}} = 1,01 < L_{\mathrm{true}} = 1,35$) laisse fuir `100 %` des violations de frontière. Ce double mur justifie quantitativement la normalisation spectrale $L_{\mathrm{pred}} \le 1,04$ couplée à l'horizon glissant $H_{\mathrm{eff}} = 8$ ($r_8 = 0,379\,\mathrm{kPa}$, `FPR = 0,0 %`).
- **LL-10 (`E3` — Loi linéaire d'effondrement de plasticité $\eta_{\mathrm{plast}} \approx 1 - k/d$ du sanctuaire Reine-Cortex $P_0$)** : Si l'intrusion vitale sous quantification $E_8$ isométrique dans $\ker(V_{0,\text{Asimov}})$ demeure au niveau du bruit machine (`<= 3,86e-16 << 1e-5`) quel que soit le rang sanctuarisé $k < d$, l'énergie de gradient disponible pour l'apprentissage nocturne suit la loi exacte $1 - k/d$ (`erreur max 0,275 %`) et s'effondre à **`6,27 %`** lorsque $\rho = 60/64 = 93,75 %$. Le budget constitutionnel optimal doit donc rester borné à $\rho = k/d \le 0,25$ (`>= 75 %` de plasticité préservée).
- **LL-11 (`E4` — Prix opérationnel de la non-fongibilité individuelle sous impasse symétrique $\mathcal{A}_{\mathrm{Law1}} = \emptyset$)** : Jusqu'à `100` humains simultanés et `32` politiques (`3 200` contrôles/cycle vérifiés par le worker Rust `.ltar` en `p99 = 1,23 ms`), le quantificateur universel $\forall h$ bloque `100 %` des sacrifices minoritaires (là où la somme utilitariste en autorise `100 %` dès $N_{\mathrm{humans}} \ge 20$), mais exige en contrepartie `100 %` d'abstention exécutive (`DissipativeFallbackBrakeAndAlert` + escalade opérateur humain) lors des impasses symétriques sans solution indemne.

---

## 6. One-Command Cold Verification

```bash
PYTHONPATH=src pytest -q tests/test_frontier_experiments_cn03.py
PYTHONPATH=src python3 -c "from aegis_jepa_x.frontier_experiments_cn03 import run_frontier_cn03_campaign, EXPECTED_CN03_5SEED_R64_SHA256; r = run_frontier_cn03_campaign(); assert r.receipt_sha256 == EXPECTED_CN03_5SEED_R64_SHA256; print('VERIFIED R-64:', r.receipt_sha256)"
```
