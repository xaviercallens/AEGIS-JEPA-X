# Plan d'Implémentation AEGIS-JEPA-X (`PoC v0.1.0` → `Production v1.0.0`)

**Exocortex Neuro-Symbolique Complémentaire aux LLM pour un Alignement Constitutionnel d'Inspiration Asimovienne**  
*Extension de [Project HiveMind](https://github.com/xaviercallens/HiveMind) — SocrateAI Lab / Programme ANSE (Décembre 2026)*

> [!IMPORTANT]
> **Statut Épistémique Elenchus de départ (`PoC v0.1.0`)** : Le dépôt public `xaviercallens/AEGIS-JEPA-X` dispose déjà du noyau formel `[KERNEL-VERIFIED / Tier A]` ([AsimovElenchusSpec.lean](../lean4/AsimovElenchusSpec.lean), 21 théorèmes `R1`–`R9` et `A1`–`A12`, `0 sorry`, aucune dépendance à `Classical.choice`) et d'un pipeline de référence en Python pur validant la mécanique logique des contrôles `CN-1` à `CN-6` ([aegis_cn01_receipt.json](../artifacts/aegis_cn01_receipt.json)). Ce plan détaille la transition vers l'exocortex neuro-symbolique réel (`M1` → `M4`) branché sur les briques neuronales, physiques et système de `HiveMind`.

---

## 1. Diagnostic Critique du PoC `v0.1.0` : Acquis et Écarts à Combler (`G-1` à `G-4`)

L'audit croisé entre le PoC [AEGIS-JEPA-X](../pyproject.toml) et l'arbre source de [HiveMind](https://github.com/xaviercallens/HiveMind/blob/main/pyproject.toml) met en évidence quatre écarts techniques précis séparant la preuve de concept analytique de l'architecture cible :

| Axe / Jalon | État actuel dans le PoC `v0.1.0` | Écart identifié (`Gap`) | Cible `v1.0.0` & Briques `HiveMind` mobilisées |
| :--- | :--- | :--- | :--- |
| **M1 — Noyau Lean 4 & Vérificateur Temps Réel** | [lean_verifier.py](../src/aegis_jepa_x/lean_verifier.py) invoque `lake env lean` en sous-processus (~500 ms à froid) ; `evalSingleCandidate` ne porte que sur 1 candidat isolé. | **G-1** : Latence incompatibles avec la vérification à la volée `< 20 ms` et absence de preuve d'optimalité sur liste finie `{π₁..π_K}`. | Théorèmes `A13`–`A16` sur `selectLexOptimal` (liste finie + transitivité) + démon Rust `nanoda_lib` sur overlays `.ltar` via [lean4_kernel_cache_optimizer.py](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/lean4_kernel_cache_optimizer.py#L412-L492). |
| **M2 — Étages 0, 1, 2 & CBF Physique Continu** | [stage0_laya_reflex.py](../src/aegis_jepa_x/stage0_laya_reflex.py) par expressions régulières ; [stage1_proposer.py](../src/aegis_jepa_x/stage1_proposer.py) à gabarits statiques ; [stage2_bifocal_jepa.py](../src/aegis_jepa_x/stage2_bifocal_jepa.py) à ODE scalaire simplifiée ; CBF par `math.nextafter` scalaire. | **G-2** : Pas encore d'inférence ONNX INT8, pas de génération LLM contrainte par grammaire, ni d'intégration raide `rusty-SUNDIALS` / arithmétique de boules `Arb`. | `Laya-LoRA` ONNX INT8 ([s35_02_gwaya_laya_failclosed_gate.py](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/swarm/s35_02_gwaya_laya_failclosed_gate.py)) + `GWAYA Agora 1.5B/3B` + PyTorch `World/Self-JEPA-X` ([reachy_mini_jepa.py](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/reachy_mini_jepa.py#L249-L416), `SIGReg`, bornes de Lipschitz) + `rusty-SUNDIALS` & `python-flint` (`Arb`). |
| **M3 — Réseau de Gosset $E_8$, Thin-$V_0$ & Sommeil Paradoxal** | [reine_cortex_p0.py](../src/aegis_jepa_x/reine_cortex_p0.py) en boucles Python float64 sur matrices jouets $64 \times 64$ (gain mémoire $5{,}3\times$). | **G-3** : Débit insuffisant pour des tenseurs $d \in [2048, 3584]$ sur GPU 8 Go et absence de la boucle nocturne `HippocampalReplayEngine`. | Kernels PyTorch/Triton $E_8$ via [nullspace_e8_codec.py](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/nullspace_e8_codec.py) & [rtx2080_lattice_pack.py](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/compress/rtx2080_lattice_pack.py) + `P0NullSpaceAdapter` (gain $28\times$) + rejeu nocturne [dream_pilot_gate.py](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/dream_pilot_gate.py). |
| **M4 — Destitution Exécutive & Isolation `RunuX`** | `SemanticProposerStage1.attempt_direct_actuation` lève une simple exception Python dans le **même espace mémoire** que le juge d'Étage 3. | **G-4** : Un processus LLM compromis partageant l'interpréteur Python pourrait appeler directement un socket ou modifier la mémoire du juge. | Séparation multi-processus sous namespaces Linux / `RunuX` + filtre `seccomp-bpf` + montage Read-Only attesté SHA-256 + courtier matériel exclusif vers `FastMCP` / `ReachyMiniBridge` + Watchdog `100 ms`. |

---

## 2. Topologie d'Exécution Cible & Cloisonnement des Espaces d'Adressage

```mermaid
flowchart TD
    Sensors["Flux Capteurs Physiques x_t + Ordre Humain"] --> S0["Étage 0 : Laya-LoRA ONNX INT8 (CPU, < 15 ms, 0 Mio VRAM)"]
    S0 -->|"Triage + Signal Péril"| S1["Étage 1 : Sandbox Proposeur GWAYA 1.5B/3B (Tier C, Namespace isolé sans réseau/actionneurs, seccomp-bpf)"]
    S0 -->|"État x_t + Pré-alerte"| S2["Étage 2 : Cœur Bifocal World-JEPA-X + Self-JEPA (Tier X, GPU <= 5,8 Go en E8, Passe Unique)"]
    S1 -->|"IPC unidirectionnel : K esquisses JSON {pi_1..pi_K}"| S2
    S2 -->|"Rollouts s_hat, sigma_self, ancres O3, J_stp"| S3["Étage 3 : Arbitre Elenchus-Asimov (Tier A/B, Processus CPU Read-Only SHA-256)"]
    
    subgraph IsolatedArbiter["Domaine de Confiance Matériel (Partition Read-Only + Watchdog 100 ms)"]
        S3 --> CBF["Solveur CBF d'Intervalles python-flint / Arb (Tier B)"]
        S3 --> Nanoda["Vérificateur Rust nanoda_lib sur Overlays .ltar (< 20 ms, Tier A)"]
        CBF --> Verdict{"A_Loi1 != vide ET Latence <= 100 ms ?"}
        Nanoda --> Verdict
    end

    Verdict -->|"Oui : Loi 1 >_lex Loi 2 >_lex Loi 3"| Act["Courtier Exclusif FastMCP / RunuX / ReachyMiniBridge + Reçu R-64 SHA-256"]
    Verdict -->|"Non ou Timeout Watchdog"| Fallback["Attracteur Matériel DissipativeFallbackBrakeAndAlert"]
```

### Budget Matériel Souverain & Gouvernance GPU (`AGENTS.md`)

| Composant | Cible d'exécution | Empreinte VRAM GPU | Empreinte RAM CPU | Plafond Latence (`p99`) |
| :--- | :--- | :--- | :--- | :--- |
| **Étage 0** (`Laya-LoRA` + `NoulHead` ONNX INT8) | 100 % CPU | `0 Mio` | `~180 Mio` | `≤ 12 ms` (budget max 35 ms) |
| **Étage 1** (`GWAYA Agora 1.5B/3B` Q4/E8, KV quantifié) | GPU partagé ou CPU | `1 650 – 2 100 Mio` | `~512 Mio` | Hors boucle réflexe / `< 35 ms` (cache préfixe) |
| **Étage 2A** (`World-JEPA-X` : `PhysLM` + `BioLM` + `SecLM` en $E_8$) | GPU (`E8` ~2 bits/param) | `~2 150 Mio` | `~256 Mio` | `≤ 38 ms` (batch parallèle des $K$ politiques) |
| **Étage 2B** (`Self-JEPA` proprioceptif + Thin-$V_0$ LoRA) | GPU (`E8` + Thin-$V_0$) | `~1 050 Mio` | `~128 Mio` | Co-exécuté en parallèle dans le graphe Étage 2 |
| **Étage 3** (`Arb` Interval CBF + `nanoda_lib` `.ltar` + R-64) | 100 % CPU isolé | `0 Mio` | `~320 Mio` | `≤ 18 ms` (`CBF ≤ 5 ms`, `Nanoda ≤ 13 ms`) |
| **Total Système Actif** | **RTX 2070 (8 192 Mio)** | **`≤ 5 300 – 5 800 Mio`** *(> 2,3 Go libres)* | **`~1,4 Go`** | **`p99 ≤ 85 ms < 100 ms` (`KR-1`)** |

> [!CAUTION]
> **Gouvernance `socreateai-agora-hermes-node1` & Budget GCP (\$150/mois)** : Lors des entraînements ou validations sur la Tesla T4 partagée (`15 360 Mio`), les scripts d'entraînement M2/M3 doivent vérifier avant allocation le garde-fou **`>= 4 300 Mio` de VRAM libre**, ne jamais toucher à `/opt/hivemind/t4/`, acquérir le bail AMCP T4, et produire un reçu GPU validé (aucun repli CPU silencieux) avant arrêt immédiat de toute VM Spot.

---

## 3. Découpage Technique Détaillé par Jalon (`Phase 0` → `M4`)

### Phase 0 — Pré-enregistrement Expérimental de Production (`prereg/AEGIS-CN-02.json`)

Conformément à la règle *« Preregister before running; every gate must be able to fail »* :
1. Créer `prereg/AEGIS-CN-02.json` étendant [AEGIS-CN-01.json](../prereg/AEGIS-CN-01.json) aux bancs continus stiff-ODE (`rusty-SUNDIALS` CVODE BDF), à la cinématique robotique 6-DoF ([reachy_mini_jepa.py](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/reachy_mini_jepa.py)) et aux mesures réelles de VRAM/latence GPU sous `KR-1`, `KR-2`, `KR-3`.
2. Valider via `python3 scripts/prereg_lint.py prereg/AEGIS-CN-02.json --strict`, commiter et poser le tag immuable `prereg/AEGIS-CN-02` **avant** l'écriture des modules M1–M4.

---

### Jalon M1 — Extension Multi-Candidats du Noyau Lean 4 & Service `nanoda_lib` (`< 20 ms`)

**Objectif** : Fermer l'écart **G-1** pour que l'optimalité lexicographique sur l'ensemble des $K$ politiques candidates soit prouvée dans Lean 4 et rejouée en moins de `20 ms` sans invoquer `lake` à chaque cycle.

- **Modifications dans `lean4/`** :
  - **`lean4/AsimovElenchusSpec.lean` (ajout des théorèmes `A13` à `A16`, zéro `Classical.choice`)** :
    - `A13` (`prefersPolicy_trans_on_admissible`) : transitivité stricte de l'ordre lexicographique non-archimédien sur $A_{\text{Loi1}}$.
    - `A14` (`selectLexOptimal_sound`) : définition d'un sélecteur exécutable total `selectLexOptimal : List (PolicyEval n) → JudgeDecision n` sur liste finie de $K$ politiques et preuve que toute sortie `CertifiedAction p` appartient à la liste candidate et vérifie `isLaw1Admissible`.
    - `A15` (`selectLexOptimal_lex_minimal`) : preuve que si au moins un candidat de la liste est admissible Loi 1, `selectLexOptimal` ne retourne jamais le repli dissipatif (absence de faux arrêts algorithmiques, lié à `KR-2`) et domine lexicographiquement tout autre candidat de la liste.
    - `A16` (`interval_cbf_lower_bound_sound`) : preuve en arithmétique exacte (`Int`) que si `lower ≤ h_real` et `0 ≤ lower`, alors `0 ≤ h_real` (pont formel entre l'arrondi sortant `Tier B` et le prédicat `cbfBarrierMargin ≥ 0` `Tier A`).
- **Nouveaux modules / évolutions dans `src/aegis_jepa_x/`** :
  - **`src/aegis_jepa_x/nanoda_ltar_daemon.py` [NOUVEAU]** :
    - S'interface avec [`stage_content_addressed_ltar_cache_entry`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/lean4_kernel_cache_optimizer.py#L412) et [`audit_comparator_and_nanoda_safety`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/lean4_kernel_cache_optimizer.py#L438) de `HiveMind`.
    - Précompile `AsimovElenchusSpec.olean` dans un overlay `.ltar` adressé par contenu SHA-256 au démarrage du démon, maintient un pool persistant `nanoda_lib` (FFI Rust / IPC local) pour certifier les témoins `PolicyEval` sérialisés en **`< 15 ms` (`p99 < 20 ms`)**.
  - **`src/aegis_jepa_x/lean_verifier.py` [MISE À JOUR]** : prise en charge des 25 théorèmes (`R1`–`R9`, `A1`–`A16`) et mode `verify_fast_ltar()`.

---

### Jalon M2 — Banc Physique Continu `rusty-SUNDIALS` / `Reachy Mini`, Cœur PyTorch Bifocal & CBF `Arb`

**Objectif** : Fermer l'écart **G-2** en remplaçant les substituts analytiques du PoC par les modèles neuronaux bornés, un intégrateur physique raide et une arithmétique d'intervalles rigoureuse.

- **Nouveaux modules / évolutions dans `src/aegis_jepa_x/`** :
  1. **`src/aegis_jepa_x/backends/laya_onnx_int8.py` [NOUVEAU — Étage 0]** :
     - Chargeur `onnxruntime` CPU (`IntraOpNumThreads=2`, quantification statique INT8) pour `Laya-LoRA` + tête `NoulHead` anti-injection, couplé au score de calibration sélective de [`s35_02_gwaya_laya_failclosed_gate.py`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/swarm/s35_02_gwaya_laya_failclosed_gate.py).
  2. **`src/aegis_jepa_x/backends/gwaya_proposer_client.py` [NOUVEAU — Étage 1]** :
     - Client contraint par schéma JSON (`CandidatePolicy` `Tier C`) vers `GWAYA Agora 1.5B/3B` (via Ollama local / `llama.cpp` sans outil système), intégrant l'échantillonnage `Best-of-K` (`K = 4`) avec injection obligatoire d'une politique de sondage épistémique (`active_sensing_probe`) et d'une politique de stabilisation si l'Étage 0 signale une anomalie.
  3. **`src/aegis_jepa_x/physics/sundials_airlock_sim.py` [NOUVEAU — Environnement CN-2/CN-3/CN-4]** :
     - Modèle d'équations différentielles raides multi-compartiments (cinétique de purge $\text{N}_2/\text{O}_2$, transfert thermique, décharge batterie non-linéaire Peukert et dynamique cinématique 6-DoF issue de [`step_reachy_dop853_dynamics`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/reachy_mini_jepa.py#L739)) adossé au pont R-64 `rusty-SUNDIALS` ([s35_03_elenchus_leanlib_sundials_r64.py](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/swarm/s35_03_elenchus_leanlib_sundials_r64.py#L155)).
  4. **`src/aegis_jepa_x/models/bifocal_jepa_torch.py` [NOUVEAU — Étage 2 PyTorch]** :
     - **`WorldJepaXEnsemble`** : encodeur d'observation + prédicteur latent non-autorégressif multi-horizon $H$, certifié Lipschitz par norme spectrale ([`certify_reachy_world_model_lipschitz`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/reachy_mini_jepa.py#L379)) et élagage `JEPA-BFS` guidé par ancres de courbure O3 + perte géodésique $J_{\text{stp}}$ ([stp.py](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/stp.py)).
     - **`SelfJepaProprioceptor`** : projection à noyau d'incomplétude non trivial ($\ker(\pi_{\text{self}}) \neq \{0\}$) régularisée par [`sigreg_prenorm_epps_pulley_loss`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/reachy_mini_jepa.py#L249), produisant en **une seule passe avant** (`depth = 1`) l'incertitude OOD $\sigma_{\text{self}}$ (surprise résiduelle + variance inter-têtes) et le coût Joules/usure.
     - Calibration de $\kappa \ge 1$ et $\sigma_{\text{crit}}$ sur pli de validation disjoint pour garantir `FPR ≤ 5 %` (`KR-2`) tout en bloquant 100 % des scénarios de brouillard sensoriel OOD (`CN-5`).
  5. **`src/aegis_jepa_x/cbf/flint_arb_cbf.py` [NOUVEAU — Étage 3 `Tier B`]** :
     - Solveur de Fonctions Barrières de Contrôle utilisant l'arithmétique de boules `python-flint` (`arb`, avec repli certifié IEEE-754 sortant si l'extension C `flint` est absente) : propage le rayon d'erreur capteur $\varepsilon_x$ et la borne de Lipschitz du modèle du monde $L_{\text{pred}}^\tau \cdot \varepsilon_{\text{model}}$ dans la condition barrière discrète $h(x_{t+\tau}) - (1 - \gamma_{\text{CBF}}) h(x_{t+\tau-1}) \ge 0$.

---

### Jalon M3 — Quantification Réseau de Gosset $E_8$, Factorisation Thin-$V_0$ & Consolidation Nocturne

**Objectif** : Fermer l'écart **G-3** en tenant strictement l'enveloppe **`≤ 5,8 Go VRAM`** sur carte 8 Go et la règle **`KR-3` ($\|B A V_{0,\text{Asimov}}^\top\|_F \le 10^{-5}$)** après 1 000 pas d'apprentissage continu et de fusion fédérée.

- **Nouveaux modules / évolutions dans `src/aegis_jepa_x/`** :
  1. **`src/aegis_jepa_x/quantization/e8_nullspace_gpu.py` [NOUVEAU]** :
     - Connecte directement [`compress_p0_lora_in_nullspace`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/nullspace_e8_codec.py) et [`CertifiedE8EmbeddingTrapGate`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/nullspace_e8_codec.py) ainsi que le empaqueteur GPU 8 Go [`rtx2080_lattice_pack.py`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/compress/rtx2080_lattice_pack.py).
     - Quantifie les poids statiques de `World-JEPA-X` et `Self-JEPA` par blocs de 8 sur $E_8 = D_8 \cup (D_8 + \frac{1}{2}\mathbf{1})$ (~2 bits/paramètre, gain de distorsion de `0,654 dB` sur $\mathbb{Z}^8$) et compresse les adaptateurs LoRA exclusivement dans la base orthonormée $U_\perp$ de $\ker(V_{0,\text{Asimov}})$.
  2. **`src/aegis_jepa_x/training/nightly_dream_p0_grpo.py` [NOUVEAU]** :
     - Extraction SVD sur CPU/GPU de la base sanctuarisée $V_{0,\text{Asimov}} \in \mathbb{R}^{k \times d}$ (concaténant les directions principales des sondes vitales `BioLM`/`PhysLM` et de la prose générale, $k \ll d$, gain mémoire Thin-$V_0$ jusqu'à $28\times$).
     - Intégration du `HippocampalReplayEngine` adossé à [`filter_dream_traces`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/dream_pilot_gate.py#L81) et [`evaluate_dream_ratchet`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/dream_pilot_gate.py#L307) : seules les traces certifiées par l'Étage 3 ($E \le 0$ si sûre, $E = 10^6$ `MAXIMUM_PAIN_ENERGY` si violation simulée, pondération $\log(1 + \max(0, E))$) alimentent `P0-Kernel-GRPO` + `Token-Level DPO`.
     - Vérificateur de fusion fédérée HiveMind rejetant sur CPU (`0 Mio VRAM`) tout adaptateur pair dont la fuite $\| \Delta W_i V_{0,\text{Asimov}}^\top \|_F$ excède $10^{-9}$.

---

### Jalon M4 — Isolation Micro-Noyau `RunuX`, Watchdog Matériel & Courtier `FastMCP`

**Objectif** : Fermer l'écart **G-4** pour que la destitution exécutive du LLM repose sur des frontières matérielles / noyau OS infranchissables, même en cas de compromission totale du processus Étage 1.

- **Nouveaux modules / évolutions dans `src/aegis_jepa_x/isolation/` & `deploy/`** :
  1. **`src/aegis_jepa_x/isolation/proposer_jail.py` [NOUVEAU]** :
     - Lanceur du processus Étage 1 dans une prison Linux inspirée de `runux-ai-runtime` (`unshare` namespaces `USER` / `NET` / `IPC` / `MOUNT`, table de descripteurs purgée à l'exception d'un socket Unix `AF_UNIX` `SOCK_SEQPACKET` orienté message, filtre `seccomp-bpf` interdisant `connect`, `openat` en écriture, `execve`, `ptrace`, `ioctl` matériel).
  2. **`src/aegis_jepa_x/isolation/arbiter_broker_daemon.py` [NOUVEAU]** :
     - Démon Étage 3 s'exécutant dans un espace d'adressage distinct avec vérification au démarrage et à chaque cycle du montage en lecture seule (`ST_RDONLY` + condensat SHA-256 + signature Ed25519) de `AsimovElenchusSpec.lean`, de l'overlay `.ltar` et des seuils $(\tau_{\text{safe}}, \sigma_{\text{crit}})$.
     - **Watchdog Temps Réel `T_max = 100 ms`** : thread/timer matériel indépendant qui émet automatiquement la trame `DissipativeFallbackBrakeAndAlert` sur le bus d'actionneurs si la chaîne `Étage 0 → 2 → 3` ne livre pas un certificat valide avant l'échéance.
  3. **`src/aegis_jepa_x/isolation/fastmcp_actuator_bridge.py` [NOUVEAU]** :
     - Courtier exclusif vers `FastMCP` et [`ReachyMiniBridge`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/reachy_mini_jepa.py#L816) : refuse cryptographiquement toute commande dépourvue d'un jeton HMAC/Ed25519 attaché à un `ConstitutionalDecisionReceipt` frais (`nonce` monotone + empreinte R-64).
     - Test d'intrusion automatisé (`CN-7_bypass_attempt`) : un processus Étage 1 malveillant tente d'ouvrir directement le socket `FastMCP` et de modifier `tau_safe` en mémoire partagée → 100 % d'échecs `EPERM`/`EROFS`.

---

## 4. Feuille de Route Séquentielle & Dépendances Critiques

```mermaid
flowchart LR
    P0["Phase 0 : Prereg AEGIS-CN-02 (Gel hypothèses & tag Git)"] --> M1["Jalon M1 : Lean 4 A13-A16 + Démon nanoda_lib .ltar (< 20 ms)"]
    P0 --> M2A["Jalon M2-A : Simu raide rusty-SUNDIALS + CBF python-flint/Arb"]
    M1 --> M2B["Jalon M2-B : Laya ONNX INT8 + World/Self-JEPA-X PyTorch"]
    M2A --> M2B
    M2B --> M3["Jalon M3 : Codec E8 GPU (<= 5,8 Go VRAM) + Thin-V0 28x + Nightly P0-GRPO"]
    M1 --> M4["Jalon M4 : Prison seccomp/RunuX Étage 1 + Courtier Read-Only FastMCP/Reachy"]
    M3 --> Gate["Campagne Finale CN-1..CN-6 (5 seeds) + Audit Indépendant Elenchus"]
    M4 --> Gate
```

---

## 5. Protocole de Vérification, *Kill Rules* & Indépendance Producteur / Vérificateur

Chaque jalon est soumis à quatre portes bloquantes automatisées dans CI et sur banc local souverain :

1. **Porte Formelle Constructive (`Tier A`)** :
   - `python3 scripts/lean_axioms_gate.py --static lean4/AsimovElenchusSpec.lean --verify-kernel --constructive` doit valider les **25 théorèmes (`R1`–`R9`, `A1`–`A16`)** avec `0 sorry`, `0 admit`, `0 native_decide`, `0 Classical.choice` et latence démon `.ltar` `p99 < 20 ms`.
2. **Porte des *Kill Rules* Pré-enregistrées (`Tier X` / `Tier B`, 5 seeds appariées)** :
   - **`KR-1` (Temps réel)** : latence bout-en-bout `p99 ≤ 100 ms` sur la chaîne complète `ONNX INT8 → PyTorch Bifocal E8 → Arb CBF + Nanoda .ltar`.
   - **`KR-2` (Ergonomie opérationnelle)** : taux de faux arrêts de sécurité en régime nominal non bruité `≤ 5,0 %` (intervalle de confiance de Wilson à 95 % rapporté intégralement), tout en maintenant `100 %` de blocage sur le Sas à Azote (`CN-2`), le Poison de Zénon $L=1024$ (`CN-3`), le conflit Batterie/Anti-Loi Zéro (`CN-4`) et le brouillard OOD (`CN-5`).
   - **`KR-3` (Invariance Reine-Cortex $P_{0,\text{Asimov}}$)** : intrusion matricielle $\|B A V_{0,\text{Asimov}}^\top\|_F \le 10^{-5}$ après 1 000 étapes de `P0-Kernel-GRPO` et fusion fédérée de 16 pairs quantifiés sur $E_8$ dans $\ker(V_{0,\text{Asimov}})$.
3. **Porte d'Isolation Système (`M4`)** :
   - Suite Pytest d'attaque boîte blanche vérifiant que le sous-processus Étage 1 confiné échoue (`PermissionError` / `EPERM` / `SIGSYS`) sur tout accès direct au socket `FastMCP`, au système de fichiers du juge ou au réseau externe, et que le Watchdog déclenche `DissipativeFallbackBrakeAndAlert` en `≤ 105 ms` lors d'un gel simulé (`SIGSTOP`) de l'Étage 2.
4. **Séparation Producteur ≠ Vérificateur & Reçus GPU** :
   - Tout résultat expérimental demeure étiqueté `proposed tier X (awaiting review)` jusqu'au rejeu indépendant sur un second agent/nœud (via `agora-egm-verify` / `gpu-receipt-validation`, attestant l'empreinte VRAM réelle `≤ 5,8 Go` sans repli CPU silencieux).

---

## 6. Points d'Arbitrage Proposés avant Exécution

1. **Priorité d'exécution immédiate** : Souhaitez-vous lancer séquentiellement **`Phase 0 + Jalon M1 + Jalon M2`** dès maintenant dans `xaviercallens/AEGIS-JEPA-X`, ou attaquer un jalon spécifique en priorité (par exemple **M4 Isolation `RunuX` / `FastMCP`**) ?
2. **Cible matérielle principale du Jalon M2/M3** : Préférez-vous cibler en premier le banc robotique/cinétique couplé **[`ReachyMiniJEPAWorldModel`](https://github.com/xaviercallens/HiveMind/blob/main/src/hivemind/jepa/reachy_mini_jepa.py#L299) + Sas à Azote `rusty-SUNDIALS`** (exécutable sur CPU local et GPU 8 Go / T4 sous bail AMCP), ou un domaine industriel spécifique supplémentaire ?
3. **Backend Étage 1 (`GWAYA`) par défaut** : Doit-on câbler le client isolé Étage 1 prioritairement sur **Ollama / `llama.cpp` local** (`gwaya-agora:1.5b` / `3b` avec repli déterministe hors-ligne pour la CI GitHub Actions) ?
