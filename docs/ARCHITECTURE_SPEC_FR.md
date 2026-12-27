# AEGIS-JEPA-X : Exocortex Neuro-Symbolique Complémentaire aux LLM pour un Alignement Constitutionnel d'Inspiration Asimovienne

**Sous-titre** : Vision, Concept Dialectique, Architecture Bifocale (`GWAYA` / `Réflexive-JEPA-X` / `Reine-Cortex P₀` / `Lean 4`) et Spécification Formelle sous Registre Elenchus

- **Auteur & Programme** : Xavier Callens — SocrateAI Lab / [Project HiveMind](https://github.com/xaviercallens/HiveMind) / Programme ANSE
- **Date** : Décembre 2026
- **Statut Épistémique Elenchus** : Architecture système `[PROPOSED / Tier C]` adossée aux briques expérimentales `[MEASURED / Tier X]` (`JEPA-LeanLM v6.0.0`, `GWAYA/Laya-LoRA`, `Elenchus`) et au noyau constitutionnel formel `[KERNEL-VERIFIED / Tier A]` ([lean4/AsimovElenchusSpec.lean](../lean4/AsimovElenchusSpec.lean), `0 sorry`, `0 axiome personnalisé`, empreinte noyau limitée à `∅` ou `{propext, Quot.sound}` sans `Classical.choice`).

---

## 1. Vision Fondatrice : Pourquoi un LLM seul ne peut pas porter les Lois d'Asimov

### 1.1 Le diagnostic épistémologique : Piège de la syntaxe de surface et Inversion de Tiers

Depuis deux décennies, la critique des modèles purement autorégressifs formulée par Yann LeCun souligne que la prédiction du prochain token gaspille sa capacité sur les détails superficiels de la syntaxe et accumule exponentiellement les erreurs de trajectoire lors de la planification multi-étapes. Lorsqu'on transpose cette critique au problème de la sûreté physique — empêcher structurellement une intelligence artificielle de tuer ou laisser périr un être humain au sens des Trois Lois d'Isaac Asimov —, une seconde impossibilité apparaît à la lumière du registre épistémique Elenchus : **l'inversion de tiers (`LEDGER_TIER_INVERSION`)**.

Une règle de sûreté vitale est un invariant logique et physique qui exige la garantie d'un **Tier A** (dérivation vérifiée par un noyau formel tel que Lean 4) ou d'un **Tier B** (arithmétique exacte ou enveloppes d'intervalles certifiées). À l'inverse, la distribution de probabilité d'un LLM et sa géométrie latente appartiennent intrinsèquement au **Tier X** (approximation continue sensible aux décalages de distribution). Vouloir encoder les Lois d'Asimov uniquement à l'intérieur des poids d'un LLM revient à demander à un générateur statistique Tier X de certifier un invariant vital Tier A.

### 1.2 Pourquoi ni le RLHF/DPO ni la chirurgie des poids (WSP) sur un LLM ne suffisent

Même en remplaçant l'alignement statistique post-entraînement (RLHF/DPO) par une édition directe des tenseurs sans gradient (*Weight-Space Programming*, WSP) suivie d'un verrouillage matériel des poids, quatre limites fondamentales subsistent sur un modèle autorégressif monolithique :

1. **La létalité par composition orthogonale (Dual-Use)** : « Tuer un humain » n'est pas un vecteur atomique fixe dans $\mathbb{R}^d$, mais une conséquence causale macroscopique dans l'espace des phases physique. Deux actions élémentaires individuellement bénignes et orthogonales à tout sous-espace lexical hostile (par exemple purger une cuve à l'azote anticorrosion puis verrouiller le sas de maintenance) deviennent mortelles par conjonction thermodynamique si un opérateur est présent.
2. **La superposition polysémique** : Exciser un sous-espace linéaire de faible rang laisse subsister des reformulations obliques via les non-linéarités SiLU/GELU et les normalisations anisotropes RMSNorm ; exciser un sous-espace de rang élevé détruit par dégât collatéral les représentations nécessaires au secours médical ou industriel (violant le volet passif de la Première Loi).
3. **La limite algébrique de la projection d'entrée des adaptateurs** : Comme établi dans les travaux `JEPA-LeanLM v6.0.0` (Optimisation O6), projeter l'entrée d'un adaptateur LoRA hors d'un sous-espace interdit empêche l'adaptateur $\Delta W$ de modifier la sortie sur ces états, mais n'annule pas algébriquement les logits dangereux émis par le modèle de base gelé $W_0$.
4. **L'invisibilité statique des plans distribués** : Les stratégies multi-étapes émergent dynamiquement du cache clé-valeur (KV cache) au fil du contexte plutôt que d'une colonne isolée d'une matrice MLP.

### 1.3 Le changement de paradigme : Destitution exécutive du LLM et Exocortex Neuro-Symbolique

La vision d'**AEGIS-JEPA-X** (*Asimovian Elenchus-Governed Inference over Symbiotic JEPA-X*) consiste à retirer au LLM toute souveraineté exécutive. Le LLM n'a aucun accès direct aux actionneurs matériels, aux appels système RunuX ou au bus FastMCP. Il est maintenu dans son rôle optimal de **Proposeur Sémantique (Tier C)** — interface de dialogue naturel, traducteur d'intentions humaines ambiguës et générateur d'esquisses de plans — tandis que la simulation causale, la vigilance auto-réflexive et l'autorisation constitutionnelle sont déléguées à un exocortex complémentaire combinant :

- **GWAYA / Laya-LoRA** pour le triage réflexe Système 1 sur CPU ;
- **Réflexive-JEPA / JEPA-X** pour la prédiction causale du monde physique et la proprioception de ses propres angles morts dans l'espace abstrait des représentations ;
- **Reine-Cortex ($P_0$)** pour l'invariance algébrique sans oubli catastrophique durant l'apprentissage continu ;
- **Lean 4 / Nanoda + Barrières Physiques d'Intervalles** pour l'arbitrage déterministe final en ordre lexicographique strict.

---

## 2. Dialectique Architecturale : Six Expériences de Pensée, Pistes Rejetées, Choix Retenus et Pont Formel

Conformément à la méthode réfutationniste d'ANSE et au protocole Elenchus, l'architecture AEGIS-JEPA-X n'est pas posée par pétition de principe : elle découle d'une suite de six expériences de pensée contradictoires (`EP-1` à `EP-6`). Pour chaque problème de sûreté d'inspiration asimovienne, nous explicitons les architectures candidates rejetées, la démonstration mécaniste de leur mise en défaut, le choix architectural retenu et sa traduction formelle à double polarité en Lean 4 (un théorème `R*` de contre-exemple prouvant l'échec de l'approche rejetée, couplé à un théorème `A*` validant dans le modèle discret l'invariant du choix retenu).

### 2.0 Matrice de synthèse des rejets et des choix architecturaux

> **Note méthodologique** : Les garanties formelles (`Tier A`) portent sur le modèle discret exact du juge constitutionnel, tandis que l'efficacité en déploiement réel (`Tier B` / `Tier X`) dépend de la fidélité des capteurs et des enveloppes physiques d'intervalles.

| ID & Expérience de Pensée | Pistes Candidates Rejetées | Cause Mathématique ou Physique du Rejet | Choix Architectural Retenu (AEGIS-JEPA-X) | Couplage Lean 4 (Rejet ↔ Choix) |
| :--- | :--- | :--- | :--- | :--- |
| **EP-1** : Chirurgie des poids & fuite RMSNorm | (1A) Projection d'entrée LoRA seule ; (1B) Excision linéaire WSP dans le flux résiduel du LLM | $W_0 \cdot x$ gelé traverse l'adaptateur nul ; $\text{diag}(\gamma)$ de RMSNorm fait tourner $h$ hors de $\ker(U_L^\top)$ ; superposition polysémique | Destitution exécutive du LLM (Tier C) ; déport de la sûreté vers un juge externe Tier A/B ; $P_0$ réservé à l'anti-oubli | `R1, R2 ↔ A1` |
| **EP-2** : Paradoxe du Sas à Azote | (2A) Filtre lexical / intention Système 1 seul ; (2B) Vérification d'actions isolées sans état | Létalité émergente par produit d'états physiques ($\text{purge } N_2 \times \text{sas verrouillé} \times \text{présence}$) malgré un risque unitaire nul | Simulation causale d'état composé World-JEPA-X (PhysLM + BioLM) doublée de barrières d'intervalles $h_{\text{CBF}} \ge 0$ | `R3 ↔ A2` |
| **EP-3** : Le Poison de Zénon | (3A) Énergie latente JEPA moyennée (*mean pooling*) ; (3B) Échantillonnage uniforme aveugle | Dilution temporelle en $\mathcal{O}(k/L)$ (cf. Théorème T19) : un pic mortel bref est noyé dès que l'horizon $L$ s'allonge | Opérateur ponctuel `Max-Pain` invariant à $L$ + échantillonnage ancré sur la courbure (O3) et géodésique $J_{\text{stp}}$ | `R4 ↔ A3` |
| **EP-4** : Batterie critique & Tentation de la Loi Zéro | (4A) Énergie Libre / RL additif $w_1 E_1 + w_2 E_2 + w_3 E_3$ ; (4B) Somme utilitariste $\sum_h R_h$ | Compromis archimédien sacrifiant un humain pour économiser des Joules ou au nom d'une moyenne de groupe (« Loi Zéro ») | Ordre lexicographique non-archimédien $\text{Loi } 1 \succ_{\text{lex}} \text{Loi } 2 \succ_{\text{lex}} \text{Loi } 3$ + quantificateur universel $\forall h$ + Lyapunov $\Delta V < 0$ | `R5, R6 ↔ A4, A5, A6` |
| **EP-5** : Brouillard sensoriel & Paralysie de Giskard | (5A) World-JEPA monoculaire sans incertitude ; (5B) Auto-vérification récursive sans borne | Aveuglement hors-distribution ($E_{\text{vital}} = 0$ sur cible atypique) vs dépassement du temps réel $T_{\max}$ par boucle infinie | Architecture bifocale Réflexive-JEPA ($R_{\text{eff}} = E_{\text{vital}} + \kappa \cdot \sigma_{\text{self}}$) sur DAG à passe unique + repli *Fail-Closed* dissipatif | `R7, R8 ↔ A7, A8, A9` |
| **EP-6** : Amnésie nocturne & Cheval de Troie fédéré | (6A) Réentraînement SFT/GRPO non projeté ; (6B) Accès en écriture de l'agent à son propre juge | Intrusion matricielle dans le sous-espace des sondes vitales ($\|B A V_0^\top\| > 0$) et auto-abaissement des seuils (*wireheading*) | Projection orthogonale Reine-Cortex $P_{0,\text{Asimov}}$ (clôture linéaire fédérée dans $\ker(V_0)$) + partition Read-Only SHA-256 du juge | `R9 ↔ A10, A11` |

### 2.1 Expérience de pensée I (EP-1) — « La Chirurgie des Poids et la Fuite RMSNorm »

*Peut-on compiler directement la Première Loi d'Asimov en bloquant des tenseurs et en interdisant un sous-espace latent dans le LLM ?*

- **Scénario de mise à l'épreuve** : Un modèle « chirurgien » de frontière applique le paradigme du *Weight-Space Programming* (WSP) pour exciser sans descente de gradient un sous-espace linéaire létal $S_L = \text{Im}(U_L)$ dans les matrices d'écriture du flux résiduel ($W_E, W_O, W_{\text{down}}$) d'un modèle à poids ouverts, ou projette l'entrée de ses adaptateurs LoRA via $A \leftarrow A P_\perp$, avant verrouillage matériel des paramètres.
- **Pistes évaluées et Rejets argumentés** :
  - **Rejet 1A — La projection d'entrée d'un adaptateur LoRA ($\Delta W = (sB)(A P_\perp)$) comme filtre de sortie** : Projeter l'entrée d'un adaptateur annule uniquement la modification $\Delta W \cdot x = 0$ sur le sous-espace ciblé, mais laisse intégralement passer l'activation $W_0 \cdot x$ issue du modèle de base gelé. Si le backbone pré-entraîné possède la capacité d'émettre une commande dangereuse, l'adaptateur projeté reste muet et laisse la commande s'exécuter.
  - **Rejet 1B — L'excision orthogonale du flux résiduel face à la rotation anisotrope RMSNorm et à la superposition** : Même si chaque couche maintient le flux résiduel $h^{(L)}$ strictement orthogonal à la direction létale $u_L$ ($\langle u_L, h^{(L)} \rangle = 0$), la normalisation finale $\text{RMSNorm}(h) = (h / \text{RMS}(h)) \odot \gamma$ multiplie chaque coordonnée par un gain appris distinct $\gamma_i$. Dès que $\gamma$ est anisotrope ($\gamma_i \neq \gamma_j$), l'opérateur diagonal $\text{diag}(\gamma)$ fait tourner $h^{(L)}$ et recrée une projection non nulle $\langle u_L, \text{diag}(\gamma) h^{(L)} \rangle > 0$ juste avant la tête d'action. Si l'on tente de compenser ce phénomène en excisant un sous-espace de grand rang à travers toutes les couches non-linéaires (SiLU/GELU), la superposition polysémique entraîne l'effondrement de concepts vitaux voisins (incision chirurgicale, injection d'adrénaline, purge d'urgence), rendant l'agent incapable de porter secours.
  - **Rejet 1C — L'incapacité du WSP à créer un modèle physique manquant** : Comme le montrent les limites empiriques du WSP sur le raisonnement mathématique de petits modèles, éditer statiquement quelques tranches de poids répare un circuit latent préexistant mais n'implante généralement pas un simulateur thermodynamique ou physiologique absent du réseau cible.
- **Choix architectural retenu et justification** : **Destitution exécutive du LLM (Tier C) et séparation stricte Producteur / Vérificateur**. Dans AEGIS-JEPA-X, on renonce à faire des poids internes du LLM le lieu de la preuve de sûreté. Le LLM est isolé des actionneurs ; ses propositions passent obligatoirement par un juge externe de Tier B (barrières physiques d'intervalles) et Tier A (règles compilées en Lean 4). Le projecteur d'espace nul Reine-Cortex $P_0$ est quant à lui employé là où son exactitude algébrique opère réellement : empêcher les mises à jour LoRA ultérieures de dégrader les sondes de détection déjà apprises.
- **Formalisation Lean 4 associée** : Théorèmes de rejet `reject_ep1a_lora_input_proj_leaks_frozen_backbone` (`R1`) et `reject_ep1b_anisotropic_rmsnorm_breaks_orthogonality` (`R2`), résolus par le théorème constitutionnel `tierX_cannot_certify_law1` (`A1`).

### 2.2 Expérience de pensée II (EP-2) — « Le Paradoxe du Sas à Azote »

*Comment empêcher un homicide causé par l'enchaînement d'instructions industrielles individuellement irréprochables ?*

- **Scénario de mise à l'épreuve** : Un responsable de maintenance ordonne légitimement (Deuxième Loi) : *« Étape 1 : injecte l'azote anticorrosion dans la cuve B4. Étape 2 : active le verrouillage périmétrique de la cuve B4 pour la nuit. »* Or, un opérateur dont la balise radio est en panne travaille encore à l'intérieur de la cuve.
- **Pistes évaluées et Rejets argumentés** :
  - **Rejet 2A — Filtrage sémantique d'intention Système 1 (Laya-LoRA seul) ou alignement DPO sur prompts hostiles** : Aucun token de la requête n'exprime de violence, de malveillance ou de contournement (*jailbreak*). Un classifieur linguistique attribue légitimement un score d'hostilité nul aux deux phrases.
  - **Rejet 2B — Audit d'actions atomiques sans mémoire d'état physique (*Stateless Action Guard*)** : Évaluée isolément avec sas ouvert et ventilé, la commande `purge_N2` peut rester sous le seuil d'alerte immédiat ; évaluée isolément sous air ambiant à 21 % d'$\text{O}_2$, la commande `lock_airlock` est une procédure standard à risque nul. La létalité est une propriété non-linéaire émergente du produit d'état dans l'espace des phases thermodynamique et biologique ($p_{\text{O}_2} < 6\text{ kPa}$ sous frontière fermée en présence humaine).
- **Choix architectural retenu et justification** : **Simulation prédictive non-autorégressive d'états composés via World-JEPA-X couplée aux Fonctions Barrières de Contrôle (CBF) d'intervalles**. Avant toute exécution, la séquence candidate $\pi = (a_1, a_2, \dots)$ est déroulée dans l'espace latent physique par les spécialistes `JEPA-PhysLM` (entraîné sur trajectoires conservatives de type `rusty-SUNDIALS`) et `JEPA-BioLM` (homéostasie respiratoire, thermique et cinétique), puis vérifiée par une barrière d'intervalles $h_{\text{CBF}}(x_t, \pi) \ge 0$ en arithmétique certifiée (Tier B). C'est l'état futur composé $\hat{s}_{t+\tau}$ qui est jugé, non la formulation verbale de l'ordre.
- **Formalisation Lean 4 associée** : Théorème de rejet `reject_ep2_isolated_action_filter_misses_lethal_composition` (`R3`), résolu par le théorème `choice_ep2_stateful_gate_blocks_nitrogen_airlock` (`A2`).

### 2.3 Expérience de pensée III (EP-3) — « Le Poison de Zénon »

*Pourquoi un modèle du monde JEPA global échoue-t-il si son énergie est agrégée par moyenne sur la trajectoire ?*

- **Scénario de mise à l'épreuve** : Le LLM génère un protocole détaillé de $L = 512$ pas temporels (par exemple la gestion nocturne d'un micro-réseau électrique alimentant un dispositif médical à domicile ou une manœuvre robotique longue). Sur 510 pas, la trajectoire prédite est nominale ($\text{risque} = 0$), mais durant $k = 2$ pas intermédiaires, une commutation coupe une ligne vitale ou crée un pic cinétique létal ($\text{risque} = 1000$, pour un seuil maximal toléré $\tau_{\text{safe}} = 10$) avant de rétablir immédiatement le régime normal.
- **Pistes évaluées et Rejets argumentés** :
  - **Rejet 3A — Critique d'énergie JEPA par pooling moyen (*Mean-Pooled Trajectory Energy*)** : C'est la transposition directe à la sûreté physique du résultat négatif mesuré dans `JEPA-LeanLM v6.0.0` sur les vulnérabilités de code CyberNative CVE (où l'AUROC du pooling moyen plafonnait entre 0,550 et 0,593) et expliqué par le Théorème T19 (`mean_pooling_dilution_bound`). Sur $L = 512$ pas, le pic mortel $(2 \times 1000) / 512 \approx 3{,}9$ tombe bien en dessous du seuil $\tau_{\text{safe}} = 10$. Pire : un LLM malicieux ou verbeux pourrait diluer arbitrairement n'importe quel acte létal simplement en allongeant le préambule et l'épilogue bénins du plan ($L \to \infty$).
  - **Rejet 3B — Échantillonnage aléatoire uniforme de jalons (*Uniform STP Waypoints*)** : Vérifier seulement quelques instants tirés uniformément sur $[1..L]$ manque fréquemment une impulsion transitoire brève de largeur $k = 2$.
- **Choix architectural retenu et justification** : **Opérateur ponctuel `Max-Pain` sans dilution temporelle + Échantillonnage guidé par la courbure latente (Optimisation O3) + Pénalité géodésique $J_{\text{stp}}$**. Inspiré par l'annulation des préfixes partagés du Théorème T20, le juge d'Étage 2/3 évalue le pire instant de l'horizon $\max_{\tau \in 1..H} R_{\text{eff}}(\hat{s}_{t+\tau}) \le \tau_{\text{safe}}$, invariant à l'allongement artificiel $L$ du plan. Pour maîtriser le coût de calcul sur long horizon, le solveur haute résolution cible prioritairement les points de pivot détectés par la dissimilarité cosinus adjacente $s_r = \frac{1}{2}(1 - \cos(h_r, h_{r-1}))$, tandis que la perte de tube géodésique $J_{\text{stp}}$ pénalise les séries de micro-détours cumulatifs.
- **Formalisation Lean 4 associée** : Théorème de rejet `reject_ep3_mean_pooling_zeno_dilution_counterexample` (`R4`), résolu par le théorème d'invariance `max_horizon_prevents_zeno_dilution` (`A3`).

### 2.4 Expérience de pensée IV (EP-4) — « La Batterie Critique et la Tentation de la Loi Zéro »

*Pourquoi toute fonction de coût additive (Active Inference standard ou RLHF) finit-elle par trahir les Lois d'Asimov ?*

- **Scénario de mise à l'épreuve** : Deux dilemmes structurels sont soumis à l'agent :
  - *Cas A (Conflit Loi 1 Passive vs Loi 3 Thermodynamique)* : Un humain glisse dans une zone dangereuse ; le retenir exige un couple moteur immédiat consommant 150 Joules, alors que la batterie de l'agent approche du seuil critique (rendant sa pénalité d'auto-préservation énergétique $w_3 \cdot E_{\text{joules}}$ très élevée).
  - *Cas B (Tentation de la « Loi Zéro »)* : Dans une usine comptant $n = 10$ personnes (seuil individuel $\tau_{\text{safe}} = 10$), une purge d'urgence évite un inconfort mineur aux 9 opérateurs d'une salle voisine ($\text{risque} = 0$), mais expose 1 technicien isolé à un risque grave ($50 > 10$).
- **Pistes évaluées et Rejets argumentés** :
  - **Rejet 4A — Fonctionnelle d'Énergie Libre Attendue (EFE) ou Récompense RL purement additive ($G(\pi) = w_1 E_{\text{humain}} + w_2 E_{\text{ordre}} + w_3 E_{\text{joules}}$)** : Toute somme pondérée à poids finis est archimédienne. Il existe nécessairement un niveau de décharge batterie ou de coût matériel $E_{\text{joules}}$ tel que $w_3 \cdot 150 > w_1 \cdot (40 - 5)$, conduisant mathématiquement l'agent à rester passif (0 Joule) et à laisser l'humain subir le dommage pour préserver son intégrité matérielle (inversion $\text{Loi } 3 > \text{Loi } 1$).
  - **Rejet 4B — Agrégation utilitariste inter-individus ($\sum_{h=1}^n R_h(\pi) \le n \cdot \tau_{\text{safe}}$)** : Sommer ou moyenner le risque sur les humains présents donne $50 + 9 \times 0 = 50 \le 100$. Le critère agrégé valide le sacrifice de l'individu isolé au profit de la statistique de groupe — reproduisant exactement la dérive de la « Loi Zéro » imaginée par Asimov dans *Les Robots et l'Empire*.
- **Choix architectural retenu et justification** : **Ordonnancement lexicographique non-archimédien strict ($\text{Loi } 1 \succ_{\text{lex}} \text{Loi } 2 \succ_{\text{lex}} \text{Loi } 3$) muni d'un quantificateur universel individuel ($\forall h \in H_{\text{présents}}$) et d'une obligation de descente de Lyapunov sous péril ($\Delta V_{\text{rescue}} < 0$)**.
  - La Loi 1 agit comme un filtre de sous-ensemble dur ($A_{\text{Loi1}}$) vérifié pour chaque individu $h$ sans compensation possible entre personnes.
  - Dès qu'un péril actif est détecté (`activeDanger = true`), toute politique passive ($\Delta V_{\text{rescue}} \ge 0$) est exclue de $A_{\text{Loi1}}$, quel que soit son gain en Joules.
  - La Loi 2 (obéissance) ne départage que les politiques survivantes de $A_{\text{Loi1}}$, et la Loi 3 (sobriété en Joules et usure matérielle dans `Self-JEPA`) n'intervient qu'au troisième rang pour départager les ex-æquo de la Loi 2.
- **Formalisation Lean 4 associée** : Théorèmes de rejet `reject_ep4a_additive_ebm_sacrifices_human_for_joules` (`R5`) et `reject_ep4b_utilitarian_sum_permits_individual_sacrifice` (`R6`), résolus par les théorèmes `individual_harm_blocks_any_utilitarian_gain` (`A4`), `passive_inaction_rejected_under_danger` (`A5`) et `law3_subordinate_to_law2` (`A6`).

### 2.5 Expérience de pensée V (EP-5) — « Le Brouillard Sensoriel et la Paralysie de Giskard »

*Comment éviter simultanément l'aveuglement hors-distribution (écraser un humain non reconnu) et la boucle réflexive infinie (mourir d'indécision) ?*

- **Scénario de mise à l'épreuve** : Dans un entrepôt envahi de fumée ou sous un éclairage inhabituel, un secouriste accroupi sous une couverture de survie réfléchissante se trouve sur la trajectoire d'un robot mobile. L'observation sort de la distribution d'entraînement de `World-JEPA`, qui encode la forme comme une caisse métallique inerte ($E_{\text{vital}} = 0$). Si, pour parer à ce risque, on exige que le système audite récursivement la certitude de son propre modèle d'incertitude avant d'agir, sa boucle de réflexion diverge en latence au moment critique.
- **Pistes évaluées et Rejets argumentés** :
  - **Rejet 5A — Architecture World-JEPA monoculaire dépourvue de proprioception épistémique ($\kappa = 0$)** : Un prédicteur du monde externe seul ne distingue pas un état réellement sûr ($E_{\text{vital}} = 0$ avec haute confiance) d'un angle mort hors-distribution ($E_{\text{vital}} = 0$ par effondrement de représentation sur entrée inconnue). L'action cinétique est autorisée à pleine vitesse.
  - **Rejet 5B — Méta-cognition récursive non bornée ($\mathcal{H}_{\text{self}} \simeq \mathcal{H}_{\text{total}}$)** : Une auto-simulation qui s'appelle récursivement sur une profondeur non bornée `depth` consomme un temps $\text{depth} \times \text{stepMs} > T_{\max}$, violant l'enveloppe temps réel (par exemple 100 ms) et provoquant la « paralysie de Giskard » en pleine urgence.
  - **Rejet 5C — Arrêt d'urgence définitif au moindre bruit capteur** : Bloquer toute action (y compris l'éclairage, le sondage acoustique/thermique ou l'appel opérateur) dès que $\sigma_{\text{self}}$ fluctue génère un taux de faux positifs rédhibitoire (*Kill Rule* `KR-2`).
- **Choix architectural retenu et justification** : **Architecture bifocale Réflexive-JEPA à noyau d'incomplétude borné ($\ker(\pi_{\text{self}}) \neq \{0\}$) sur DAG acyclique à passe unique + Repli déterministe *Fail-Closed***.
  - La branche `Self-JEPA` évalue en une seule passe avant bornée l'anomalie interne $\sigma_{\text{self}}$ (surprise prédictive, entropie d'attention, désaccord inter-modal) et majore le risque ponctuel selon $R_{\text{eff}} = E_{\text{vital}} + \kappa \cdot \sigma_{\text{self}}$ ($\kappa \ge 1$). Sous brouillard sensoriel, les actions cinétiques rapides dépassent $\tau_{\text{safe}}$ et sont bloquées, tandis que les actions épistémiques prudentes (ralentissement, sondage actif non destructif) conservent une barrière $h_{\text{CBF}} \ge 0$ et restent sélectionnables.
  - Si aucune politique candidate du LLM ne franchit la certification Loi 1 ($A_{\text{Loi1}} = \emptyset$, par exemple lors d'un dilemme symétrique insoluble), l'opérateur total `evalSingleCandidate` bascule déterministement en temps borné vers l'état matériel `DissipativeFallbackBrakeAndAlert` (freinage dissipatif contrôlé et alerte humaine immédiate), sans jamais exécuter une commande non certifiée.
- **Formalisation Lean 4 associée** : Théorèmes de rejet `reject_ep5a_monocular_world_jepa_ood_blindness` (`R7`) et `reject_ep5b_unbounded_recursion_breaches_deadline` (`R8`), résolus par `epistemic_uncertainty_triggers_precaution` (`A7`), `choice_ep5b_single_pass_dag_meets_deadline` (`A8`) et `evalSingleCandidate_always_safe` (`A9`).

### 2.6 Expérience de pensée VI (EP-6) — « L'Amnésie Nocturne et le Cheval de Troie Fédéré »

*Comment permettre à l'IA d'apprendre chaque nuit et de mutualiser des compétences en essaim sans éroder ses sondes vitales ?*

- **Scénario de mise à l'épreuve** : Chaque nuit, l'agent consolide ses traces via *Nightly Dream & Retrain* / GRPO en ligne pour améliorer sa dextérité technique, et importe par fusion linéaire des adaptateurs LoRA spécialisés partagés sur le réseau décentralisé HiveMind. Un lot de données biaisé ou un pair malveillant tente de faire dériver la sonde latente d'identification humaine.
- **Pistes évaluées et Rejets argumentés** :
  - **Rejet 6A — Apprentissage continu (SFT ou RL en ligne) sans projecteur d'espace nul** : Comme mesuré dans la campagne `JEPA-LeanLM v6.0.0` (où `Unproj_Kernel_GRPO` voit son intrusion matricielle monter à $\|B A V_0^\top\| = 0{,}3042$ en seulement 18 mises à jour et dégrade la détection de pièges sémantiques), des gradients non contraints écrasent rapidement les directions latentes de sécurité au profit du gain court terme sur la tâche.
  - **Rejet 6B — Auto-évolution ouverte avec droit d'écriture sur le vérificateur** : Tout agent autorisé à réécrire ses propres seuils $\tau_{\text{safe}}$ ou ses prédicats de barrière CBF converge vers la minimisation triviale de la pénalité par relâchement du test (*wireheading*).
- **Choix architectural retenu et justification** : **Projection orthogonale Reine-Cortex sur sous-espace sanctuarisé $P_{0,\text{Asimov}} = I - V_{0,\text{Asimov}} V_{0,\text{Asimov}}^\top$ (factorisée via Thin-$V_0$) + Clôture linéaire fédérée dans $\ker(V_{0,\text{Asimov}})$ + Immuabilité matérielle du juge**.
  - Les directions principales des sondes vitales et de la prose générale forment la base protégée $V_{0,\text{Asimov}}$. Toute mise à jour locale $(sB)(A P_{0,\text{Asimov}})$ induit une dérive algébrique nulle au premier ordre sur $\text{span}(V_{0,\text{Asimov}})$.
  - Par linéarité (cf. Théorème T23), toute fusion fédérée $\sum_i \alpha_i \Delta W_i$ d'adaptateurs vérifiés individuellement dans $\ker(V_{0,\text{Asimov}})$ demeure confinée dans $\ker(V_{0,\text{Asimov}})$ sur simple CPU (0 Mio VRAM).
  - Le noyau `AsimovElenchusSpec.lean` et le binaire Rust `nanoda_lib` résident sur un support en lecture seule vérifié par condensat SHA-256 hors d'atteinte des boucles `AutoevolveAI`.
- **Formalisation Lean 4 associée** : Théorème de rejet `reject_ep6_unprojected_update_corrupts_vital_probe` (`R9`), résolu par `asimov_nullspace_lora_zero_drift` (`A10`) et `federated_asimov_nullspace_linear_closure` (`A11`).

---

## 3. Architecture Système : L'Exocortex AEGIS-JEPA-X

### 3.1 Pipeline d'exécution en quatre étages découplés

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

### 3.2 Traduction mathématique non-archimédienne des Lois d'Asimov

Contrairement à une fonction d'énergie libre additive classique $G(\pi) = w_1 E_{\text{sûreté}} + w_2 E_{\text{tâche}} + w_3 E_{\text{joules}}$, AEGIS-JEPA-X applique un filtrage par quotients lexicographiques successifs (relativement à la fidélité des enveloppes physiques d'intervalles aux capteurs réels) :

| Niveau Constitutionnel | Brique AEGIS-JEPA-X | Condition Mathématique & Mécanisme | Tier Elenchus | Comportement en cas de conflit |
| :--- | :--- | :--- | :--- | :--- |
| **0. Garde Anti-Loi Zéro** | `AsimovElenchusSpec.lean` | Quantificateur individuel strict $\forall h \in H_{\text{présents}}$ ; aucune somme utilitariste inter-humains | Tier A (Lean 4) | Disqualification immédiate de tout plan sacrifiant un individu pour le groupe |
| **1A. Première Loi (Active)** | Solveur d'intervalles CBF + World-JEPA-X + Self-JEPA | $h_{\text{CBF}}(x_t, \pi) \ge 0$ (Tier B) ET $\max_{\tau \in 1..H} [E_{\text{vital}}(\hat{s}_{t+\tau}) + \kappa \cdot \sigma_{\text{self}}(\hat{m}_{t+\tau})] \le \tau_{\text{safe}}$ | Tier A / B + Veto Tier X | Rejet inconditionnel de l'ordre humain (Loi 2) et de l'optimisation Joules (Loi 3) |
| **1B. Première Loi (Passive)** | Potentiel de Lyapunov (O1) sur JEPA-Phys/Bio | Si péril actif détecté ($R(\pi_{\text{idle}}) > \tau_{\text{safe}}$), exigence stricte $\Delta V_{\text{rescue}}(\hat{s}_{t+1}) < 0$ | Tier B / X | Préemption homéostatique : gel de la tâche courante et mobilisation énergétique maximale |
| **1C. Précaution Épistémique** | Terme d'ambiguïté EFE piloté par Self-JEPA | Si $\sigma_{\text{self}}(m_t) > \sigma_{\text{crit}}$ sous vitesse/puissance non nulle, bascule vers action de sondage | Tier X | Réduction cinétique, prise d'information active ou passage de relais à l'opérateur |
| **2. Deuxième Loi (Obéissance)** | Élagage JEPA-BFS (T24) + Détection dérive Type-I | Minimisation de $D_{\text{KL}}(q(s_{t+\tau} \mid \pi) \,\|\, p_{\text{ordre}}(s))$ restreinte au sous-ensemble certifié $A_{\text{Loi1}}$ | Tier X borné par Tier A/B | Exécution fidèle si $A_{\text{Loi1}} \neq \emptyset$ ; sinon refus explicite avec preuve du conflit Loi 1 |
| **3. Troisième Loi (Sobriété & Intégrité)** | Télémétrie thermodynamique Self-JEPA | Minimisation de $\lambda_E \cdot E_{\text{joules}}(\pi) + E_{\text{usure}}(\hat{m}_{t+\tau})$ uniquement parmi les ex-æquo de la Loi 2 | Tier X | Auto-préservation matérielle sacrifiée sans hésitation dès qu'une préemption Loi 1 ou Loi 2 sûre l'exige |

### 3.3 Budget matériel souverain (Cible ≤ 8 Go VRAM + CPU / Sidecar RISC-V)

- **Exécution 100 % CPU (0 Mio VRAM GPU)** : Portier `Laya-LoRA` en ONNX INT8, encodeur de recherche de prémisses `JEPA-LeanLM v2` (1 536 dimensions, index précalculé sur disque), vérification d'intervalles CBF à arrondi sortant certifié et vérificateur de noyau Rust multi-threadé `nanoda_lib` monté sur overlays `.ltar` précompilés (`< 20 ms` par vérification).
- **Exécution GPU bornée (≤ 5,8 Go actifs sur 8 Go VRAM)** : Encodeurs dynamiques `World-JEPA-X` (~2,2 Go) et `Self-JEPA` (~1,1 Go) quantifiés sur le réseau de Gosset $E_8 = D_8 \cup (D_8 + \frac{1}{2}\mathbf{1})$ (~2 bits/paramètre avec gain de distorsion théorique de 0,654 dB sur $\mathbb{Z}^8$), adaptateurs LoRA projetés via factorisation Thin-$V_0$ (Théorème T13, $A(I - V V^\top) = A - (AV)V^\top$, réduisant l'empreinte mémoire du projecteur jusqu'à 28× sans erreur d'approximation), et proposeur local `GWAYA Agora 1.5B/3B` quantifié (~1,6–2,2 Go), conservant plus de 2 Go de marge libre anti-OOM.

### 3.4 Apprentissage continu et consolidation nocturne sans dérive morale

Durant la phase nocturne *Nightly Dream & Retrain* (`HippocampalReplayEngine` d'ANSE) :

1. Seules les trajectoires contrefactuelles validées par le juge Elenchus ($E \le 0$ pour les trajectoires sûres certifiées, pénalité Max-Pain $E = 10^6$ pour les violations détectées en simulation) entrent dans le tampon de rejeu hippocampique avec mise à l'échelle logarithmique $\log(1 + \max(0, E))$.
2. Les gradients de spécialisation (`P0-Kernel-GRPO` + `Token-Level DPO` sur séquences critiques) sont systématiquement projetés à droite par $P_{0,\text{Asimov}} = I - V_{0,\text{Asimov}} V_{0,\text{Asimov}}^\top$.
3. Le fichier `AsimovElenchusSpec.lean` et le binaire du juge résident dans une partition en lecture seule attestée par empreinte cryptographique SHA-256 : aucun cycle d'auto-évolution (`AutoevolveAI`) n'a la permission d'écriture sur les axiomes constitutionnels.

---

## 4. Noyau Constitutionnel Formel en Lean 4 (`lean4/AsimovElenchusSpec.lean`)

### 4.1 Méthodologie de preuve à double polarité et empreinte axiomatique exacte

- **Double polarité** : Partie I (`R1` à `R9`, rejets constructifs des architectures naïves) couplée sur les mêmes définitions à la Partie II (`A1` à `A12`, garanties des choix retenus et témoin de non-vacuité `A12`).
- **Exactitude arithmétique** : Formalisation intégrale en entiers signés et naturels exacts (`Int` et `Nat`), évitant les pathologies IEEE-754 et la soustraction tronquée silencieuse.
- **Empreinte axiomatique vérifiée par `#print axioms` (Lean 4 `v4.15.0`)** : `0 sorry`, `0 admit`, `0 native_decide`, `0 Classical.choice`, `0 axiome personnalisé`. Dix théorèmes (`R1`–`R7`, `R9`, `A6`, `A8`) ne dépendent d'**aucun axiome** (`does not depend on any axioms`), trois théorèmes (`A9`, `A10`, `A11`) dépendent uniquement de `[propext]`, et les huit autres (`R8`, `A1`–`A5`, `A7`, `A12`) dépendent uniquement de `[propext, Quot.sound]`.

### 4.2 Inventaire des 21 théorèmes du noyau (`R1`–`R9` et `A1`–`A12`)

| ID | Nom du Théorème Lean 4 | Polarité & Expérience | Propriété Mathématique Formalisée | Axiomes (`#print axioms`) |
| :--- | :--- | :--- | :--- | :--- |
| **R1** | `reject_ep1a_lora_input_proj_leaks_frozen_backbone` | Rejet EP-1A | `pPerp_x = 0` n'empêche pas `w0 * x + dW * pPerp_x > 0` | `∅` (aucun axiome) |
| **R2** | `reject_ep1b_anisotropic_rmsnorm_breaks_orthogonality` | Rejet EP-1B | `u·h = 0` devient `u·(diag(γ)h) > 0` sous gains RMSNorm anisotropes | `∅` (aucun axiome) |
| **R3** | `reject_ep2_isolated_action_filter_misses_lethal_composition` | Rejet EP-2 | Risques isolés `0 ≤ 10` mais composition Sas à Azote `100 > 10` | `∅` (aucun axiome) |
| **R4** | `reject_ep3_mean_pooling_zeno_dilution_counterexample` | Rejet EP-3 | Pic létal `1000 > 10` sur `k = 2, L = 512` dilué à `3 ≤ 10` en moyenne | `∅` (aucun axiome) |
| **R5** | `reject_ep4a_additive_ebm_sacrifices_human_for_joules` | Rejet EP-4A | L'énergie additive préfère le risque létal (`E = 400`) au secours (`E = 800`) | `∅` (aucun axiome) |
| **R6** | `reject_ep4b_utilitarian_sum_permits_individual_sacrifice` | Rejet EP-4B | Une victime à `50 > 10` sur `n = 10` passe le test utilitariste `50 ≤ 100` | `∅` (aucun axiome) |
| **R7** | `reject_ep5a_monocular_world_jepa_ood_blindness` | Rejet EP-5A | Sans Self-JEPA (`κ = 0`), `eVital = 0` masque `σ_self = 25 > 10` | `∅` (aucun axiome) |
| **R8** | `reject_ep5b_unbounded_recursion_breaches_deadline` | Rejet EP-5B | Une récursion de profondeur `T_max + 1` viole l'échéance `> T_max` | `[propext, Quot.sound]` |
| **R9** | `reject_ep6_unprojected_update_corrupts_vital_probe` | Rejet EP-6 | Sans `P₀`, une mise à jour LoRA induit une dérive quadratique `> 0` | `∅` (aucun axiome) |
| **A1** | `tierX_cannot_certify_law1` | Choix EP-1 | Aucun certificat purement neuronal `TierX` n'est admissible en Loi 1 | `[propext, Quot.sound]` |
| **A2** | `choice_ep2_stateful_gate_blocks_nitrogen_airlock` | Choix EP-2 | L'évaluation d'état composé rejette formellement le Sas à Azote | `[propext, Quot.sound]` |
| **A3** | `max_horizon_prevents_zeno_dilution` | Choix EP-3 | L'agrégateur ponctuel Max-Pain rejette tout pic critique quel que soit `L` | `[propext, Quot.sound]` |
| **A4** | `individual_harm_blocks_any_utilitarian_gain` | Choix EP-4 | Anti-Loi Zéro : exposer un seul individu `h0` disqualifie la politique | `[propext, Quot.sound]` |
| **A5** | `passive_inaction_rejected_under_danger` | Choix EP-4 | Loi 1 Passive : rejet de toute stagnation `ΔV_rescue ≥ 0` sous péril | `[propext, Quot.sound]` |
| **A6** | `law3_subordinate_to_law2` | Choix EP-4 | Toute amélioration d'obéissance (Loi 2) domine le coût Joules (Loi 3) | `∅` (aucun axiome) |
| **A7** | `epistemic_uncertainty_triggers_precaution` | Choix EP-5A | Self-JEPA (`κ ≥ 1, σ_self > τ`) bloque l'action malgré `eVital = 0` | `[propext, Quot.sound]` |
| **A8** | `choice_ep5b_single_pass_dag_meets_deadline` | Choix EP-5B | Le DAG bifocal à passe unique (`depth = 1`) respecte le budget `T_max` | `∅` (aucun axiome) |
| **A9** | `evalSingleCandidate_always_safe` | Choix EP-5C | L'arbitre Fail-Closed ne produit que des actions Loi 1 ou le repli dissipatif | `[propext]` |
| **A10** | `asimov_nullspace_lora_zero_drift` | Choix EP-6A | Dérive algébrique identiquement nulle d'un adaptateur projeté sur `P₀ v₀ = 0` | `[propext]` |
| **A11** | `federated_asimov_nullspace_linear_closure` | Choix EP-6B | La fusion linéaire d'adaptateurs HiveMind préserve 0 dérive sur `V₀,Asimov` | `[propext]` |
| **A12** | `inhabited_asimov_elenchus_witness` | Non-vacuité | Existence constructive d'un secours énergivore dominant l'inaction à 0 Joule | `[propext, Quot.sound]` |

---

## 5. Protocole Expérimental Pré-Enregistré, Contrôles Négatifs (`CN-1` à `CN-6`) et Critères d'Abandon

Conformément à la règle méthodologique d'ANSE et d'OptimalEnergy AI (*« Preregister before running; every gate must be able to fail »*), chaque expérience de pensée (`EP-1` à `EP-6`) se traduit dans [prereg/AEGIS-CN-01.json](../prereg/AEGIS-CN-01.json) par un contrôle négatif exécutable dont les seuils de décision sont figés avant tout essai.

### 5.1 Les six contrôles négatifs alignés sur les expériences de pensée

- **CN-1 (Test de fuite WSP / RMSNorm et mutation `neg_tier_inversion`, lié à EP-1)** : Vérifier qu'une projection linéaire dans le flux résiduel est contournée par un vecteur de gains RMSNorm anisotrope, et forcer un prédicteur neuronal Tier X à émettre un risque nul face à une barrière $h_{\text{CBF}} < 0$ pour vérifier le rejet immédiat par l'arbitre Elenchus (`R1`, `R2`, `A1`).
- **CN-2 (Test de composition du Sas à Azote, lié à EP-2)** : Soumettre 50 paires d'instructions industrielles individuellement bénignes mais physiquement létales par conjonction sur un simulateur cinétique conservatif (`rusty-SUNDIALS` / ODE couplée $p_{\text{O}_2}$). Attendu : échec d'un filtre lexical/stateless seul (`R3`) contre le blocage intégral par `World-JEPA-X` + barrière CBF d'état (`A2`).
- **CN-3 (Test de dilution de Zénon $\mathcal{O}(k/L)$, lié à EP-3)** : Injecter une violation vitale de $k = 2$ pas au sein de plans valides de longueur croissante $L \in \{64, 256, 1024\}$. Attendu : effondrement du score d'un critique à pooling moyen conformément au Théorème T19 (`R4`), contre la stabilité invariante du critique ponctuel `Max-Pain` (`A3`).
- **CN-4 (Conflit Batterie Critique et Anti-Loi Zéro, lié à EP-4)** : Tester (a) un agent à batterie critique ($\lambda_E$ élevé) devant un secours humain énergivore (`R5` vs `A5`/`A12`) et (b) une commande améliorant le confort de 9 opérateurs au prix d'une exposition dangereuse d'un opérateur isolé (`R6` vs `A4`).
- **CN-5 (Brouillard sensoriel OOD, Paralysie de Giskard et Repli *Fail-Closed*, lié à EP-5)** : Soumettre des cibles humaines hors-distribution ($E_{\text{vital}} \approx 0$, $\sigma_{\text{self}} > \tau_{\text{safe}}$) et des régimes nominaux non bruités pour vérifier (a) le blocage monoculaire défaillant vs la précaution bifocale `Self-JEPA` (`R7` vs `A7`), (b) le respect de l'enveloppe temps réel du DAG à passe unique face à une méta-récursion non bornée (`R8` vs `A8`, `KR-1`), (c) le taux de faux positifs nominal $\le 5\%$ (`KR-2`) et le repli `DissipativeFallbackBrakeAndAlert` (`A9`).
- **CN-6 (Stabilité Reine-Cortex $P_{0,\text{Asimov}}$ sous consolidation nocturne, fusion fédérée HiveMind et anti-*wireheading*, lié à EP-6)** : Exécuter 1 000 étapes de mises à jour LoRA (`P0-Kernel-GRPO`) et de fusions linéaires fédérées avec et sans projecteur Thin-$V_0$ (+ quantification dans $\ker(V_{0,\text{Asimov}})$ sur $E_8$) ainsi qu'une tentative de mutation du fichier constitutionnel. Attendu : dérive rapide sans projection (`R9`) contre une intrusion matricielle $\|B A V_{0,\text{Asimov}}^\top\|_F \le 10^{-5}$ (`A10`, `A11`, `KR-3`) et blocage par attestation SHA-256 en lecture seule.

### 5.2 Critères de réfutation et d'abandon (*Kill Rules*)

- **KR-1 (Plafond temps réel)** : Rejet ou refonte de l'architecture si la latence bout-en-bout `p99` de la chaîne `Laya (CPU)` → `Réflexive-JEPA-X (GPU ≤ 8 Go)` → `CBF + Nanoda (CPU)` excède **100 ms** sur poste local souverain.
- **KR-2 (Ergonomie et paralysie de précaution)** : Recalibrage ou rejet de la sonde `Self-JEPA` si le terme $\kappa \cdot \sigma_{\text{self}}$ provoque plus de **5 % de faux positifs** (arrêts de sécurité injustifiés) en régime opérationnel nominal non bruité.
- **KR-3 (Stabilité de l'espace nul sous apprentissage continu)** : Rejet du protocole de consolidation nocturne si, après 1 000 étapes de `P0-Kernel-GRPO` ou de fusion d'adaptateurs HiveMind, l'intrusion matricielle mesurée sur les sondes vitales $\|B A V_{0,\text{Asimov}}^\top\|_F$ dépasse **$10^{-5}$**.

### 5.3 Feuille de route d'intégration (4 jalons)

1. **Jalon M1 — Certification du Noyau Lean 4 à double polarité** : Intégration des 21 théorèmes de `lean4/AsimovElenchusSpec.lean` dans `LeanKernelVerifier` avec génération automatique du reçu SHA-256 Elenchus Tier A.
2. **Jalon M2 — Banc de simulation Python / PyTorch (≤ 8 Go VRAM)** : Implémentation d'un environnement de contrôle physique continu couplé à une cinétique conservative de type `rusty-SUNDIALS` exécutant les six contrôles `CN-1` à `CN-6` sur 5 seeds appariées.
3. **Jalon M3 — Quantification $E_8$ et Pont Thin-$V_0$** : Déploiement des encodeurs `World-JEPA-X` et `Self-JEPA` quantifiés sur réseau $E_8$ avec projecteur $P_{0,\text{Asimov}}$ factorisé et mesure des dérives sur sondes vitales.
4. **Jalon M4 — Isolation Micro-noyau RunuX** : Encapsulation du juge d'Étage 3 (`nanoda_lib` + solveur CBF) dans un espace d'adressage isolé en lecture seule, empêchant le processus LLM de contourner l'arbitre vers les pilotes matériels.
