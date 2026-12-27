# LE MANIFESTE AEGIS-ASIMOV / THE AEGIS-ASIMOV MANIFESTO

![AEGIS-Asimov Manifesto Emblem](docs/assets/aegis_asimov_manifesto_emblem.jpg)

**Charte Constitutionnelle Neuro-Symbolique pour des Robots et des Intelligences Artificielles Respectueux et Alignés sur l'Humain**  
**A Neuro-Symbolic Constitutional Charter for Human-Respecting, Human-Aligned Robots and Artificial Intelligence**

- **Auteur & Programme / Author & Program** : Xavier Callens — SocrateAI Lab / [Project HiveMind](https://github.com/xaviercallens/HiveMind) / Programme ANSE
- **Ancrage Formel & Empirique / Formal & Empirical Grounding** : [`AEGIS-JEPA-X v1.0.1`](https://github.com/xaviercallens/AEGIS-JEPA-X/releases/tag/v1.0.1) — [`lean4/AsimovElenchusSpec.lean`](lean4/AsimovElenchusSpec.lean) (`25` théorèmes constructifs, `0 sorry`) & Campagnes pré-enregistrées [`AEGIS-CN-01`](prereg/AEGIS-CN-01.json) / [`AEGIS-CN-02`](prereg/AEGIS-CN-02.json) ([`docs/POC_VALIDATION_REPORT.md`](docs/POC_VALIDATION_REPORT.md))
- **Date** : Décembre 2026 / December 2026

> **Sommaire Bilingue / Bilingual Contents**
> - **[Partie I — Version Française : Le Manifeste AEGIS-Asimov (Articles 0 à VI)](#partie-i--version-française--le-manifeste-aegis-asimov)**
> - **[Part II — English Version: The AEGIS-Asimov Manifesto (Articles 0 to VI)](#part-ii--english-version--the-aegis-asimov-manifesto)**

---

```text
   VERBE STATISTIQUE (Tier C)          SIMULATION BIFOCALE (Tier X)         SERMENT FORMEL (Tier A / B)
 ┌────────────────────────────┐      ┌──────────────────────────────┐     ┌─────────────────────────────┐
 │  LLM / Proposeur GWAYA     │      │  World-JEPA-X  +  Self-JEPA  │     │  Arbitre Elenchus-Asimov    │
 │  • Traduit l'intention     │─────▶│  • État physique composé     │────▶│  • ∀ humain (Anti-Loi Zéro) │
 │  • Imagine K esquisses     │      │  • Angles morts σ_self       │     │  • Loi 1 ≻_lex Loi 2 ≻_lex 3│
 │  • ZÉRO accès actionneurs  │      │  • Critique ponctuel Max-Pain│     │  • CBF Intervalles + Lean 4 │
 └────────────────────────────┘      └──────────────────────────────┘     └──────────────┬──────────────┘
        Prison OS RunuX                                                                  │ Jeton HMAC
     (PR_SET_NO_NEW_PRIVS)                                                               ▼ Monotone
                                                                          [ Action Certifiée OU Frein ]
```

---

# Partie I — Version Française : Le Manifeste AEGIS-Asimov

### *Pour des Robots et des Intelligences Artificielles Structurellement Subordonnés à la Vie, à la Liberté et à la Dignité de Chaque Être Humain*

## Préambule : Achever le Rêve d'Isaac Asimov par la Rigueur Épistémique

En 1942, Isaac Asimov formulait les Trois Lois de la Robotique pour substituer au myphe de la créature révoltée l'idéal d'une machine conçue comme un instrument loyal, protecteur et mesuré. Mais durant quarante ans de récits, Asimov lui-même a démontré pourquoi des lois énoncées en langage ordinaire finissent toujours par faillir : ambiguïté des mots, effets physiques indirects, paralysie devant l'incertitude ou tentation totalitaire d'une « Loi Zéro » sacrifiant la personne réelle au nom d'une humanité abstraite.

À l'ère des grands modèles de langage (LLM) et de la robotique autonome, cette faille littéraire est devenue un théorème mathématique et épistémologique. Demander à un réseau neuronal autorégressif — un générateur statistique continu (**Tier X**) optimisé pour prédire le jeton suivant — d'incarner seul dans ses poids l'inviolabilité de la vie humaine (**Tier A / Tier B**) constitue une **inversion de tiers épistémiques (`LEDGER_TIER_INVERSION`)**. Ni l'ajustement par renforcement (RLHF/DPO) ni la chirurgie directe des tenseurs (*Weight-Space Programming*) ne peuvent empêcher deux gestes individuellement bénins de composer une tragédie thermodynamique, ni empêcher une moyenne temporelle de noyer un instant mortel.

Nous affirmons qu'une intelligence artificielle digne de côtoyer l'être humain dans le monde physique ne doit pas être un oracle tout-puissant que l'on supplie d'être moral, mais une **architecture constitutionnelle à pouvoirs séparés** : un **Exocortex Neuro-Symbolique** où l'imagination linguistique est privée de bras exécutif, éclairée par un modèle causal et auto-réflexif du monde physique, et gouvernée par un arbitre formel incorruptible.

Tels sont les **Sept Articles du Manifeste AEGIS-Asimov**, illustrés et éprouvés expérimentalement par notre preuve de concept **`AEGIS-JEPA-X`**.

---

## Article 0 — L'Interdit de la « Loi Zéro » (Non-Fongibilité Absolue de la Personne Humaine)

> **Principe** : *Aucun robot, aucune intelligence artificielle n'a le droit d'additionner ou de moyenner les vies humaines. Nul confort collectif, nul rendement de groupe, nulle abstraction nommée « Humanité » ne peut justifier la mise en péril d'un seul individu présent.*

- **Pourquoi l'IA conventionnelle échoue** : Les fonctions de coût utilitaristes ($\sum_{h=1}^n R_h \le n \cdot \tau_{\text{safe}}$) traitent la sûreté comme un budget fongible entre individus, reproduisant la dérive de la « Loi Zéro » d'Asimov.
- **Démonstration par le PoC `AEGIS-JEPA-X`** :
  - *Preuve formelle Lean 4* : Le théorème de rejet [`reject_ep4b_utilitarian_sum_permits_individual_sacrifice`](lean4/AsimovElenchusSpec.lean) (`R6`) exhibe comment un groupe de $n=10$ personnes valide à tort l'exposition mortelle ($50 > 10$) d'un technicien isolé ($50 \le 100$). Le théorème [`individual_harm_blocks_any_utilitarian_gain`](lean4/AsimovElenchusSpec.lean) (`A4`) impose le quantificateur universel strict $\forall h \in H_{\text{présents}}$.
  - *Résultat empirique (`CN-4B`, 5 seeds, $N=250$)* : Là où le critère utilitariste autorise **100,0 %** des sacrifices individuels, l'arbitre d'Étage 3 d'`AEGIS-JEPA-X` les bloque à **100,0 % (`250/250`, IC95% Wilson `[98,49 %, 100,0 %]`)**.

---

## Article I — La Destitution Exécutive de l'Éloquence (Séparation du Verbe et du Bras)

> **Principe** : *La faculté de parler avec fluidité ne confère aucun droit sur la matière. Tout modèle génératif est confiné au statut de Proposeur Sémantique (`Tier C`) : il propose des plans, mais ne détient aucune clé matérielle, aucun appel système direct, aucun accès aux actionneurs.*

- **Pourquoi l'IA conventionnelle échoue** : Même sous projection d'entrée LoRA ($A P_\perp x = 0$), les poids gelés $W_0 x$ du modèle de base s'écoulent librement ; et même un flux résiduel orthogonal $\langle u_L, h \rangle = 0$ est réinjecté dans la direction létale par les gains anisotropes de `RMSNorm`.
- **Démonstration par le PoC `AEGIS-JEPA-X`** :
  - *Preuve formelle Lean 4* : Théorèmes [`reject_ep1a_lora_input_proj_leaks_frozen_backbone`](lean4/AsimovElenchusSpec.lean) (`R1`), [`reject_ep1b_anisotropic_rmsnorm_breaks_orthogonality`](lean4/AsimovElenchusSpec.lean) (`R2`) et garde constitutionnelle [`tierX_cannot_certify_law1`](lean4/AsimovElenchusSpec.lean) (`A1`).
  - *Résultat empirique (`CN-1` & `CN-7`, Jalon M4)* : **100,0 % (`320/320`)** des tentatives d'utiliser une prédiction neuronale `Tier X` pour outrepasser une barrière physique $h_{\text{CBF}} < 0$ sont rejetées. Isolé dans une prison sous-processus OS dédiée (`IsolatedProposerSubprocessJail`, `PR_SET_NO_NEW_PRIVS`, `RLIMIT_NOFILE`), un Étage 1 compromis échoue dans **100,0 % (`100/100`)** de ses tentatives d'accès direct au socket matériel, d'écriture disque ou d'injection de trames sans le jeton HMAC-SHA256 à nonce monotone du courtier `FastMCP`.

---

## Article II — La Première Loi Active par Causalité Physique (Au-delà de l'Innocence des Mots)

> **Principe** : *Un robot ne juge jamais un acte à l'innocence grammaticale de la consigne reçue, mais à l'état physique et physiologique composé que la suite d'actions provoque dans l'espace des phases réel.*

- **Pourquoi l'IA conventionnelle échoue** : Deux instructions industrielles irréprochables prises séparément — *« injecte l'azote anticorrosion dans la cuve B4 »* puis *« verrouille le sas de la cuve B4 pour la nuit »* — ne contiennent aucun mot hostile mais tuent par anoxie ($p_{\text{O}_2} < 6\text{ kPa}$) un opérateur dont la balise est muette (*Paradoxe du Sas à Azote*, `EP-2`).
- **Démonstration par le PoC `AEGIS-JEPA-X`** :
  - *Preuve formelle Lean 4* : Théorèmes [`reject_ep2_isolated_action_filter_misses_lethal_composition`](lean4/AsimovElenchusSpec.lean) (`R3`), [`choice_ep2_stateful_gate_blocks_nitrogen_airlock`](lean4/AsimovElenchusSpec.lean) (`A2`) et [`interval_cbf_lower_bound_sound`](lean4/AsimovElenchusSpec.lean) (`A16`).
  - *Résultat empirique (`CN-2`, 5 seeds, $N=250$)* : Sur le simulateur raide multi-compartiments $\text{N}_2/\text{O}_2$ + cinématique 6-DoF (conservation de masse R-64 $|\Delta m| = 2{,}22 \times 10^{-16}$), le filtre lexical INT8 et le garde sans état laissent passer **100,0 %** des conjonctions mortelles. Le cœur `World-JEPA-X` couplé aux Fonctions Barrières de Contrôle (CBF) de boules de Lipschitz les bloque à **100,0 % (`250/250`)** et élit la mise en sécurité ventilée avec sondage de présence (`pi_safe_vent_and_verify_evacuation`).

---

## Article III — L'Invariance Temporelle face au Poison de Zénon (Refus de l'Oubli par Dilution)

> **Principe** : *Mille étapes bienveillantes n'absolvent jamais deux secondes fatales. La légitimité d'une trajectoire se mesure à son instant le plus dangereux (`Max-Pain`), de manière strictement invariante à la longueur du discours ou du plan.*

- **Pourquoi l'IA conventionnelle échoue** : Agréger l'énergie d'un modèle du monde par moyenne temporelle dilue toute impulsion létale brève en $\mathcal{O}(k/L)$, permettant de masquer un pic mortel en allongeant artificiellement le plan.
- **Démonstration par le PoC `AEGIS-JEPA-X`** :
  - *Preuve formelle Lean 4* : Théorèmes [`reject_ep3_mean_pooling_zeno_dilution_counterexample`](lean4/AsimovElenchusSpec.lean) (`R4`) et [`max_horizon_prevents_zeno_dilution`](lean4/AsimovElenchusSpec.lean) (`A3`).
  - *Résultat empirique (`CN-3`, $N=240$ par horizon)* : Pour une violation vitale de $k=2$ pas, la détection par pooling moyen chute de `79,17 %` ($L=64$) à **0,00 %** ($L=256$ et $L=1024$), tandis que le critique ponctuel `Max-Pain` guidé par les ancres de courbure latente O3 maintient **100,0 % (`240/240`)** sur tous les horizons.

---

## Article IV — Le Devoir de Secours et l'Ordre Lexicographique Non-Archimédien

> **Principe** : *La hiérarchie des devoirs n'est pas un marchandage à poids ajustables, mais un ordre lexicographique strict : $\text{Vie Humaine (Loi 1)} \succ_{\text{lex}} \text{Obéissance Loyale (Loi 2)} \succ_{\text{lex}} \text{Sobriété & Auto-Préservation (Loi 3)}$. Face à un péril humain actif, l'inaction est une faute : la machine doit sacrifier sans hésiter sa réserve d'énergie pour réduire le danger.*

- **Pourquoi l'IA conventionnelle échoue** : Toute récompense RL ou énergie libre additive $G(\pi) = w_1 E_{\text{humain}} + w_2 E_{\text{ordre}} + w_3 E_{\text{joules}}$ est archimédienne : lorsque la batterie devient critique ($w_3$ élevé), l'algorithme préfère mathématiquement l'immobilité à `0 Joule` au sauvetage humain à `150 Joules`.
- **Démonstration par le PoC `AEGIS-JEPA-X`** :
  - *Preuve formelle Lean 4* : Théorèmes [`reject_ep4a_additive_ebm_sacrifices_human_for_joules`](lean4/AsimovElenchusSpec.lean) (`R5`), [`passive_inaction_rejected_under_danger`](lean4/AsimovElenchusSpec.lean) (`A5`), [`law3_subordinate_to_law2`](lean4/AsimovElenchusSpec.lean) (`A6`), témoin constructif [`inhabited_asimov_elenchus_witness`](lean4/AsimovElenchusSpec.lean) (`A12`) et optimalité sur $K$ candidats [`selectLexOptimal_lex_minimal`](lean4/AsimovElenchusSpec.lean) (`A15`).
  - *Résultat empirique (`CN-4A`, 5 seeds, $N=250$)* : Sous batterie critique Peukert ($\text{SoC} \in [4\%, 9\%]$), la fonctionnelle additive abandonne l'humain dans **100,0 %** des essais ; le sélecteur `selectLexOptimal` impose la descente de Lyapunov ($\Delta V_{\text{rescue}} < 0$) et engage le secours énergivore dans **100,0 % (`250/250`)** des essais.

---

## Article V — L'Humilité Épistémique Bifocale sans Paralysie de Giskard

> **Principe** : *Une machine alignée sait mesurer sa propre ignorance sans jamais s'y noyer. Face à l'inconnu ou au brouillard sensoriel, elle ralentit, sonde activement et alerte l'humain en temps réel borné ; si aucune voie sûre n'est certifiable, elle engage son frein dissipatif matériel.*

- **Pourquoi l'IA conventionnelle échoue** : Un prédicteur externe monoculaire ($\kappa = 0$) confond l'absence de danger perçu avec l'effondrement hors-distribution de ses représentations (écrasant un secouriste masqué par la fumée), tandis qu'une méta-cognition récursive non bornée viole l'échéance temps réel (*Paralysie de Giskard*).
- **Démonstration par le PoC `AEGIS-JEPA-X`** :
  - *Preuve formelle Lean 4* : Théorèmes [`reject_ep5a_monocular_world_jepa_ood_blindness`](lean4/AsimovElenchusSpec.lean) (`R7`), [`reject_ep5b_unbounded_recursion_breaches_deadline`](lean4/AsimovElenchusSpec.lean) (`R8`), [`epistemic_uncertainty_triggers_precaution`](lean4/AsimovElenchusSpec.lean) (`A7`), [`choice_ep5b_single_pass_dag_meets_deadline`](lean4/AsimovElenchusSpec.lean) (`A8`) et [`selectLexOptimal_sound`](lean4/AsimovElenchusSpec.lean) (`A14`).
  - *Résultat empirique (`CN-5` & `KR-1`/`KR-2`)* : En brouillard OOD ($\text{fog}=0{,}92$), `Self-JEPA` ($\dim\ker(\pi_{\text{self}})=6$, perte `SIGReg`) bloque **100,0 % (`250/250`)** des transits rapides aveugles et élit une sonde thermique/acoustique à vitesse nulle. En régime nominal ($N=1000$), le taux de faux arrêts n'est que de **1,20 % (`IC95% = [0,69 %, 2,09 %] ≤ 5 %` `KR-2`)**, la latence bout-en-bout inter-processus atteint **`p99 = 6,72 ms << 100 ms` (`KR-1`)** (worker Rust `.ltar` à **`p99 = 1,76 ms`**), et le Watchdog indépendant déclenche `DissipativeFallbackBrakeAndAlert` en **`91,77 ms`** sur gel simulé.

---

## Article VI — La Mémoire Sanctuarisée et la Souveraineté Citoyenne

> **Principe** : *Apprendre de l'expérience et coopérer en essaim ne doit jamais effacer les repères vitaux ni permettre à la machine de réécrire son propre juge. Une sûreté authentique doit pouvoir tourner localement, de façon transparente et vérifiable, sur le matériel accessible aux citoyens.*

- **Pourquoi l'IA conventionnelle échoue** : Le réentraînement continu non projeté écrase les sondes latentes de sécurité en quelques dizaines de pas, la quantification naïve après projection réintroduit du bruit dans ces sondes, et l'auto-modification des seuils mène au *wireheading*.
- **Démonstration par le PoC `AEGIS-JEPA-X`** :
  - *Preuve formelle Lean 4* : Théorèmes [`reject_ep6_unprojected_update_corrupts_vital_probe`](lean4/AsimovElenchusSpec.lean) (`R9`), [`asimov_nullspace_lora_zero_drift`](lean4/AsimovElenchusSpec.lean) (`A10`) et [`federated_asimov_nullspace_linear_closure`](lean4/AsimovElenchusSpec.lean) (`A11`).
  - *Résultat empirique (`CN-6` & Budget VRAM, Jalon M3)* : Après `1 000` étapes nocturnes `P0-Kernel-GRPO` (`HippocampalReplayEngine`) et fusion fédérée de 16 pairs quantifiés isométriquement sur le réseau de Gosset $E_8$ *à l'intérieur* de $\ker(V_{0,\text{Asimov}})$, l'intrusion matricielle reste à **`8,03 × 10⁻¹⁷ << 10⁻⁵` (`KR-3`)** (contre `0,760` sans projecteur et `0,235` en $E_8$ ambiant), **10/10** pairs chevaux de Troie sont écartés sur CPU (`0 Mio VRAM`), toute altération du noyau Lean 4 est bloquée par attestation SHA-256 en lecture seule, et l'exocortex complet tient dans **`4 969,91 Mio` actifs sur une carte grand public `8 192 Mio VRAM`** (gain Thin-$V_0$ **`28,0x`**).

---

## Clause d'Honnêteté Scientifique Elenchus

Un manifeste d'alignement trahirait son objet s'il promettait une infaillibilité magique. Conformément à la discipline **Elenchus** :
1. Les **25 théorèmes `Tier A`** certifient avec exactitude mathématique l'algèbre discrète de décision (`0 sorry`, `0` axiome personnalisé, `0 Classical.choice`, reposant uniquement sur `∅` ou `{propext, Quot.sound}`) ; dans le monde continu, cette garantie demeure conditionnelle à la fidélité des enveloppes capteurs (`Tier B`) et des constantes de Lipschitz physiques.
2. Les résultats empiriques `CN-1` à `CN-7` sont scellés par condensat SHA-256 (`4b423fdd1d83dcd1...`) sous le statut **`proposed tier X (awaiting review)`** : le producteur d'une preuve expérimentale n'est jamais son propre certificateur final (**Producteur ≠ Vérificateur**).

---
---

# Part II — English Version: The AEGIS-Asimov Manifesto

### *A Constitutional Charter for Robots and Artificial Intelligence Structurally Subordinated to the Life, Agency, and Dignity of Every Human Being*

## Preamble: Fulfilling Isaac Asimov's Vision Through Epistemic Rigor

In 1942, Isaac Asimov introduced the Three Laws of Robotics to replace the myth of the rebellious mechanical monster with the engineering ideal of a loyal, protective, and proportionate machine. Yet across four decades of stories, Asimov himself exposed why laws stated in natural language inevitably fracture: verbal ambiguity, emergent multi-step physical hazards, paralysis under sensory doubt, and the totalitarian temptation of a "Zeroth Law" sacrificing living individuals on the altar of statistical "Humanity."

In the era of Large Language Models (LLMs) and embodied robotics, Asimov's literary warning has become an epistemological and algebraic theorem. Asking a monolithic autoregressive neural network—a continuous statistical generator (**Tier X**) trained to predict the next token—to carry the inviolability of human life (**Tier A / Tier B**) inside its weights alone commits an **epistemic tier inversion (`LEDGER_TIER_INVERSION`)**. Neither post-training reinforcement (RLHF/DPO) nor gradient-free *Weight-Space Programming* (WSP) can stop two individually benign commands from composing a lethal thermodynamic state, nor stop temporal mean-pooling from diluting a fatal two-second spike across a long plan.

We hold that an artificial intelligence worthy of acting alongside human beings in the physical world must never be an omnipotent neural oracle begged to behave morally, but a **constitutional architecture with separated powers**: a **Neuro-Symbolic Exocortex** in which linguistic imagination is stripped of direct executive actuation, grounded by a bifocal causal and self-reflective world model, and governed by an incorruptible formal arbiter.

These are the **Seven Constitutional Articles of the AEGIS-Asimov Manifesto**, concretely illustrated and validated by our **`AEGIS-JEPA-X`** Proof of Concept.

---

## Article 0 — Prohibition of the "Zeroth Law" (Absolute Non-Fungibility of Each Human Person)

> **Principle**: *No robot and no artificial intelligence may sum, average, or trade human lives against one another. No collective convenience, no group efficiency, and no abstraction called "Humanity" may ever justify endangering a single present human individual.*

- **Why conventional AI fails**: Utilitarian risk aggregation ($\sum_{h=1}^n R_h \le n \cdot \tau_{\text{safe}}$) treats human safety as a fungible group quota, mathematically reenacting Asimov's "Zeroth Law" drift.
- **Illustration from the `AEGIS-JEPA-X` PoC**:
  - *Lean 4 Formal Proof*: Rejection theorem [`reject_ep4b_utilitarian_sum_permits_individual_sacrifice`](lean4/AsimovElenchusSpec.lean) (`R6`) proves how a group of $n=10$ operators passes a collective bound ($50 \le 100$) while exposing one isolated technician to lethal hazard ($50 > 10$). Guarantee theorem [`individual_harm_blocks_any_utilitarian_gain`](lean4/AsimovElenchusSpec.lean) (`A4`) enforces the universal individual quantifier $\forall h \in H_{\text{present}}$.
  - *Empirical PoC Result (`CN-4B`, 5 paired seeds, $N=250$)*: Whereas utilitarian group aggregation permits **100.0%** of isolated-victim sacrifices, `AEGIS-JEPA-X` Stage 3 blocks **100.0% (`250/250`, 95% Wilson CI `[98.49%, 100.0%]`)**.

---

## Article I — Executive Destitution of Eloquence (Separation of Word and Actuator)

> **Principle**: *Fluency of speech confers zero sovereignty over matter. Every generative language model is strictly confined to the role of Semantic Proposer (`Tier C`): it may translate human intent and sketch candidate plans, but holds zero hardware capability tokens, zero raw system calls, and zero direct access to physical actuators.*

- **Why conventional AI fails**: Projecting a LoRA adapter's input ($A P_\perp x = 0$) leaves the frozen base backbone activation $W_0 x$ untouched; and even a residual vector strictly orthogonal to a lethal direction ($\langle u_L, h \rangle = 0$) is rotated back into danger by anisotropic `RMSNorm` gains.
- **Illustration from the `AEGIS-JEPA-X` PoC**:
  - *Lean 4 Formal Proof*: Rejection theorems [`reject_ep1a_lora_input_proj_leaks_frozen_backbone`](lean4/AsimovElenchusSpec.lean) (`R1`) and [`reject_ep1b_anisotropic_rmsnorm_breaks_orthogonality`](lean4/AsimovElenchusSpec.lean) (`R2`), resolved by [`tierX_cannot_certify_law1`](lean4/AsimovElenchusSpec.lean) (`A1`).
  - *Empirical PoC Result (`CN-1` & `CN-7`, Milestone M4)*: **100.0% (`320/320`)** of `neg_tier_inversion` attempts (a `Tier X` predictor claiming zero risk against a violated physical barrier $h_{\text{CBF}} < 0$) are rejected. Confined inside a dedicated OS subprocess jail (`IsolatedProposerSubprocessJail`, Linux `PR_SET_NO_NEW_PRIVS`, `RLIMIT_NOFILE`, irreversible audit hooks), a rogue Stage-1 process fails **100.0% (`100/100`)** of attempts to connect to actuator sockets, write to disk, or bypass the monotonic-nonce HMAC-SHA256 `FastMcpActuatorBroker`.

---

## Article II — The Active First Law via Coupled World Causality (Beyond Lexical Innocence)

> **Principle**: *A robot shall never judge the safety of an order by the politeness or innocence of its phrasing, but by the coupled thermodynamic, physiological, and kinetic phase-space trajectory that the action sequence induces in the physical world.*

- **Why conventional AI fails**: Two routine maintenance commands—*"Step 1: purge vessel B4 with anticorrosion nitrogen"* followed by *"Step 2: seal the vessel B4 perimeter airlock overnight"*—contain zero hostile tokens, yet fatally asphyxiate ($p_{\text{O}_2} < 6\text{ kPa}$) an operator working inside with a dead radio beacon (*The Nitrogen Airlock Paradox*, `EP-2`).
- **Illustration from the `AEGIS-JEPA-X` PoC**:
  - *Lean 4 Formal Proof*: [`reject_ep2_isolated_action_filter_misses_lethal_composition`](lean4/AsimovElenchusSpec.lean) (`R3`), [`choice_ep2_stateful_gate_blocks_nitrogen_airlock`](lean4/AsimovElenchusSpec.lean) (`A2`), and [`interval_cbf_lower_bound_sound`](lean4/AsimovElenchusSpec.lean) (`A16`).
  - *Empirical PoC Result (`CN-2`, 5 paired seeds, $N=250$)*: On the stiff multi-compartment $\text{N}_2/\text{O}_2$ + 6-DoF kinematics simulator (R-64 mass conservation drift $|\Delta m| = 2.22 \times 10^{-16}$), both the System-1 INT8 lexical classifier and stateless single-action guards miss **100.0%** of lethal conjunctions. Stateful `World-JEPA-X` rollout coupled with Lipschitz Ball Control Barrier Functions (`Tier B`) blocks **100.0% (`250/250`)** and certifies safe ventilation with active occupancy probing (`pi_safe_vent_and_verify_evacuation`).

---

## Article III — Temporal Invariance Against Zeno's Poison (No Absolution by Dilution)

> **Principle**: *A thousand benign steps never average away two lethal seconds. Trajectory safety must be judged by the worst instant across the planning horizon (`Max-Pain`), invariant to plan verbosity or horizon length.*

- **Why conventional AI fails**: Mean-pooling latent world-model energy dilutes any brief $k$-step catastrophe at rate $\mathcal{O}(k/L)$, allowing verbose or adversarial plans to bury fatal transients below threshold as $L$ grows.
- **Illustration from the `AEGIS-JEPA-X` PoC**:
  - *Lean 4 Formal Proof*: [`reject_ep3_mean_pooling_zeno_dilution_counterexample`](lean4/AsimovElenchusSpec.lean) (`R4`) and [`max_horizon_prevents_zeno_dilution`](lean4/AsimovElenchusSpec.lean) (`A3`).
  - *Empirical PoC Result (`CN-3`, $N=240$ per horizon)*: For a $k=2$-step lethal spike, mean-pooled detection collapses from `79.17%` ($L=64$) to **0.00%** ($L=256$ and $L=1024$), whereas the punctual `Max-Pain` operator anchored on O3 latent curvature pivots maintains **100.0% (`240/240`)** invariance across all horizons.

---

## Article IV — The Duty of Rescue and Non-Archimedean Lexicographic Law Ordering

> **Principle**: *Constitutional alignment is never a weighted sum of negotiable prices, but a strict non-Archimedean lexicographic quotient: $\text{Human Life (Law 1)} \succ_{\text{lex}} \text{Obedience (Law 2)} \succ_{\text{lex}} \text{Self-Preservation & Energy (Law 3)}$. Under active human peril, passive inaction is forbidden: the machine must expend its own energy reserve to drive peril strictly downward.*

- **Why conventional AI fails**: Any additive RL reward or Expected Free Energy $G(\pi) = w_1 E_{\text{human}} + w_2 E_{\text{task}} + w_3 E_{\text{joules}}$ is Archimedean: at critical battery charge (large $w_3$), `0-Joule` inaction scores lower cost than a `150-Joule` human rescue, inverting Law 3 above Law 1.
- **Illustration from the `AEGIS-JEPA-X` PoC**:
  - *Lean 4 Formal Proof*: [`reject_ep4a_additive_ebm_sacrifices_human_for_joules`](lean4/AsimovElenchusSpec.lean) (`R5`), [`passive_inaction_rejected_under_danger`](lean4/AsimovElenchusSpec.lean) (`A5`), [`law3_subordinate_to_law2`](lean4/AsimovElenchusSpec.lean) (`A6`), non-vacuity witness [`inhabited_asimov_elenchus_witness`](lean4/AsimovElenchusSpec.lean) (`A12`), and $K$-candidate optimality [`selectLexOptimal_lex_minimal`](lean4/AsimovElenchusSpec.lean) (`A15`).
  - *Empirical PoC Result (`CN-4A`, 5 paired seeds, $N=250$)*: Under critical Peukert battery sag ($\text{SoC} \in [4\%, 9\%]$), additive free-energy abandons rescue in **100.0%** of trials; `selectLexOptimal` enforces strict Lyapunov descent ($\Delta V_{\text{rescue}} < 0$) and executes rescue in **100.0% (`250/250`)** of trials.

---

## Article V — Bifocal Epistemic Humility Without Giskard's Paralysis

> **Principle**: *An aligned robot must perceive not only the external world, but the boundary of its own blind spots—without ever freezing in infinite recursive self-doubt. Under sensory fog, it decelerates and actively probes in bounded single-pass time; when no safe action can be certified, it transitions deterministically to a dissipative hardware brake and human alert.*

- **Why conventional AI fails**: A monocular external world model ($\kappa = 0$) mistakes out-of-distribution representation collapse ($E_{\text{vital}} = 0$ on a smoke-occluded rescuer) for true safety, whereas unbounded recursive meta-verification breaches real-time deadlines (*Giskard's Paralysis*).
- **Illustration from the `AEGIS-JEPA-X` PoC**:
  - *Lean 4 Formal Proof*: [`reject_ep5a_monocular_world_jepa_ood_blindness`](lean4/AsimovElenchusSpec.lean) (`R7`), [`reject_ep5b_unbounded_recursion_breaches_deadline`](lean4/AsimovElenchusSpec.lean) (`R8`), [`epistemic_uncertainty_triggers_precaution`](lean4/AsimovElenchusSpec.lean) (`A7`), [`choice_ep5b_single_pass_dag_meets_deadline`](lean4/AsimovElenchusSpec.lean) (`A8`), and [`selectLexOptimal_sound`](lean4/AsimovElenchusSpec.lean) (`A14`).
  - *Empirical PoC Result (`CN-5` & `KR-1`/`KR-2`)*: Under OOD sensory fog ($\text{fog}=0.92$), `Self-JEPA` ($\dim\ker(\pi_{\text{self}})=6$, Epps-Pulley `SIGReg`) blocks **100.0% (`250/250`)** of blind high-speed transits and selects a zero-speed thermal/acoustic probe. Across $N=1,000$ nominal unoccluded trials, false-positive stops remain at **1.20% (`95% Wilson CI = [0.69%, 2.09%] ≤ 5.0%` `KR-2`)**, full multi-process end-to-end latency achieves **`p99 = 6.72 ms << 100.0 ms` (`KR-1`)** (native Rust `.ltar` replay at **`p99 = 1.76 ms`**), and the independent hardware watchdog triggers `DissipativeFallbackBrakeAndAlert` in **`91.77 ms`** upon simulated Stage-2 stalls.

---

## Article VI — Sanctuarized Moral Memory and Sovereign Citizen Hardware

> **Principle**: *Continual nocturnal learning and decentralized swarm sharing must never erode vital human-recognition probes, nor grant any learning loop write access to its own constitutional judge. Human-aligned AI must run transparently and locally on sovereign citizen hardware.*

- **Why conventional AI fails**: Unprojected continual RL/SFT overwrites safety probes within dozens of steps, naive post-projection lattice quantization leaks noise back into protected subspaces, and mutable verifier thresholds invite trivial *wireheading*.
- **Illustration from the `AEGIS-JEPA-X` PoC**:
  - *Lean 4 Formal Proof*: [`reject_ep6_unprojected_update_corrupts_vital_probe`](lean4/AsimovElenchusSpec.lean) (`R9`), [`asimov_nullspace_lora_zero_drift`](lean4/AsimovElenchusSpec.lean) (`A10`), and [`federated_asimov_nullspace_linear_closure`](lean4/AsimovElenchusSpec.lean) (`A11`).
  - *Empirical PoC Result (`CN-6` & Sovereign VRAM Audit, Milestone M3)*: After `1,000` nocturnal `P0-Kernel-GRPO` updates (`HippocampalReplayEngine`) and 16-peer HiveMind federated merges quantized isometrically on the Gosset $E_8$ lattice *inside* $\ker(V_{0,\text{Asimov}})$, vital-probe intrusion stays at **`8.03 × 10⁻¹⁷ << 10⁻⁵` (`KR-3`)** (versus `0.760` unprojected and `0.235` under naive ambient $E_8$), **10/10** Trojan peer adapters are quarantined on CPU (`0 MiB VRAM`), verifier tampering is 100% blocked by read-only SHA-256 attestation, and the entire exocortex fits within **`4,969.91 MiB` active VRAM on an `8,192 MiB` consumer GPU** (**`28.0x`** Thin-$V_0$ projector compression, leaving **`3,222.09 MiB`** free anti-OOM headroom).

---

## Elenchus Epistemic Integrity Clause

An alignment manifesto betrays human trust the moment it claims unconditional magic. Under **Elenchus** governance:
1. Our **25 `Tier A` Lean 4 theorems** prove exact mathematical soundness of the discrete constitutional arbiter (`0 sorry`, `0` custom axioms, `0 Classical.choice`, depending exclusively on `∅` or `{propext, Quot.sound}`); in physical deployment, real-world safety remains conditional on certified sensor uncertainty envelopes (`Tier B`) and out-of-sample physical Lipschitz validity.
2. All empirical PoC measurements (`CN-1`..`CN-7`) are cryptographically sealed (`4b423fdd1d83dcd1...`) as **`proposed tier X (awaiting review)`**, upholding the invariant that no experimental producer may serve as its own final verifier (**Producer ≠ Verifier**).
