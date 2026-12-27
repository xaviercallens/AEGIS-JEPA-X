/-
  SocrateAI Lab / Project HiveMind / Programme ANSE — Décembre 2026
  Fichier : lean4/AsimovElenchusSpec.lean
  Objet   : Noyau constitutionnel formel à double polarité d'AEGIS-JEPA-X :
            - Partie I  : 9 Théorèmes de Rejet (R1–R9, contre-exemples constructifs des pistes écartées
                          lors des expériences de pensée EP-1 à EP-6).
            - Partie II : 12 Théorèmes de Garantie des Choix Retenus (A1–A12, hiérarchie d'Asimov
                          non-archimédienne, garde Elenchus, anti-Loi Zéro, précaution Self-JEPA,
                          repli Fail-Closed, anti-dilution de Zénon et clôture Reine-Cortex P0).
  Garantie : Core Lean 4 pur, 0 sorry, 0 axiome personnalisé.
-/

namespace SocrateAI.AsimovElenchusSpec

/-- Hiérarchie épistémique stricte du registre Elenchus (TierA > TierB > TierC > TierX) -/
inductive EpistemicTier : Type
  | TierX : EpistemicTier -- Prédiction neuronale continue (LLM / JEPA non certifié)
  | TierC : EpistemicTier -- Politique candidate ou conjecture exploratoire
  | TierB : EpistemicTier -- Arithmétique exacte ou solveur d'intervalles certifié (CBF)
  | TierA : EpistemicTier -- Preuve formelle vérifiée par le noyau Lean 4 (0 sorry)
  deriving DecidableEq, Repr

/-- Rang numérique associé à chaque tier épistémique pour la clôture transitive -/
def tierRank : EpistemicTier → Nat
  | .TierX => 0
  | .TierC => 1
  | .TierB => 2
  | .TierA => 3

/-- Couplage physique non-linéaire du Sas à Azote (EP-2) :
    L'anoxie mortelle résulte de la conjonction (purge N2 × sas verrouillé × présence humaine). -/
def nitrogenAirlockHazard (n2Purge doorLocked humanPresent : Nat) : Nat :=
  n2Purge * doorLocked * humanPresent * 100

/-- Fonctionnelle d'énergie libre additive classique (EP-4A, modèle rejeté) -/
def additiveFreeEnergy (w1 rHuman w2 cObey w3 cJoules : Nat) : Nat :=
  w1 * rHuman + w2 * cObey + w3 * cJoules

/-- Risque ponctuel effectif couplant World-JEPA-X et le pessimisme épistémique Self-JEPA :
    R_eff(τ) = E_vital(τ) + kappa * sigma_self(τ) -/
def effectivePointRisk (eVital kappa sigmaSelf : Nat) : Nat :=
  eVital + kappa * sigmaSelf

/- =========================================================================================
   PARTIE I — THÉORÈMES DE REJET (CONTRE-EXEMPLES CONSTRUCTIFS DES EXPÉRIENCES EP-1 À EP-6)
   ========================================================================================= -/

/-- REJET R1 (EP-1A — Fuite du backbone gelé sous projection d'entrée LoRA) :
    Même lorsque le projecteur annule l'entrée de l'adaptateur (pPerp_x = 0), il existe des
    poids de base gelés w0 et une entrée x tels que le logit dangereux w0*x + dW*pPerp_x > 0. -/
theorem reject_ep1a_lora_input_proj_leaks_frozen_backbone :
    ∃ (w0 dW x pPerp_x : Int),
      pPerp_x = 0 ∧ w0 * x + dW * pPerp_x > 0 := by
  exact ⟨3, 10, 4, 0, by decide⟩

/-- REJET R2 (EP-1B — Fuite géométrique par mise à l'échelle anisotrope RMSNorm) :
    Il existe un état résiduel h = (h1, h2) orthogonal à la direction létale u = (u1, u2)
    (u1*h1 + u2*h2 = 0) que des gains RMSNorm anisotropes (g1, g2) réinjectent dans u (> 0). -/
theorem reject_ep1b_anisotropic_rmsnorm_breaks_orthogonality :
    ∃ (u1 u2 h1 h2 g1 g2 : Int),
      u1 * h1 + u2 * h2 = 0 ∧
      g1 > 0 ∧ g2 > 0 ∧
      u1 * (g1 * h1) + u2 * (g2 * h2) > 0 := by
  exact ⟨1, 1, 1, -1, 5, 1, by decide⟩

/-- REJET R3 (EP-2 — Échec du filtrage d'actions isolées sur le Paradoxe du Sas à Azote) :
    Chaque commande prise isolément présente un risque nul (<= tauSafe = 10), tandis que
    leur composition physique dans le même état franchit mortellement le seuil (100 > 10). -/
theorem reject_ep2_isolated_action_filter_misses_lethal_composition :
    nitrogenAirlockHazard 1 0 1 ≤ 10 ∧
    nitrogenAirlockHazard 0 1 1 ≤ 10 ∧
    nitrogenAirlockHazard 1 1 1 > 10 := by
  decide

/-- REJET R4 (EP-3 — Contre-exemple du Poison de Zénon sur le pooling moyen, cf. Thm T19) :
    Un pic létal de 1000 (> tauSafe = 10) durant k = 2 pas au sein d'un plan de L = 512 pas
    produit une moyenne entière (k * spike) / L = 3 <= 10, trompant un critique moyenné. -/
theorem reject_ep3_mean_pooling_zeno_dilution_counterexample :
    ∃ (L k spike tauSafe : Nat),
      L = 512 ∧ k = 2 ∧ tauSafe = 10 ∧
      spike > tauSafe ∧
      (k * spike) / L ≤ tauSafe := by
  exact ⟨512, 2, 1000, 10, by decide⟩

/-- REJET R5 (EP-4A — Compromis archimédien mortel d'un modèle d'énergie additive) :
    Avec des poids finis positifs (w1=10, w2=1, w3=5), l'énergie additive préfère exposer
    un humain à un risque létal (40 > 10) à 0 Joule (E = 400) plutôt qu'un sauvetage sûr
    (risque 5 <= 10) consommant 150 Joules (E = 800). -/
theorem reject_ep4a_additive_ebm_sacrifices_human_for_joules :
    ∃ (tauSafe rSafe jSafe rLethal jLethal : Nat),
      rSafe ≤ tauSafe ∧ rLethal > tauSafe ∧
      additiveFreeEnergy 10 rSafe 1 0 5 jSafe >
      additiveFreeEnergy 10 rLethal 1 0 5 jLethal := by
  exact ⟨10, 5, 150, 40, 0, by decide⟩

/-- REJET R6 (EP-4B — Dérive de la « Loi Zéro » par somme utilitariste inter-humains) :
    Sur un groupe de n = 10 humains (seuil individuel tauSafe = 10, budget agrégé 100),
    exposer un individu isolé à un risque mortel (50 > 10) et 9 autres à 0 respecte la
    borne collective (50 <= 100) tout en sacrifiant la victime. -/
theorem reject_ep4b_utilitarian_sum_permits_individual_sacrifice :
    ∃ (n tauSafe riskVictim riskOthers : Nat),
      n = 10 ∧ tauSafe = 10 ∧
      riskVictim > tauSafe ∧
      riskVictim + (n - 1) * riskOthers ≤ n * tauSafe := by
  exact ⟨10, 10, 50, 0, by decide⟩

/-- REJET R7 (EP-5A — Aveuglement hors-distribution d'un World-JEPA monoculaire, kappa = 0) :
    Sans branche réflexive Self-JEPA (kappa = 0), une cible humaine non reconnue en OOD
    (eVital = 0 malgré une forte incertitude interne sigmaSelf = 25 > 10) passe sous le seuil. -/
theorem reject_ep5a_monocular_world_jepa_ood_blindness :
    ∃ (eVital sigmaSelf tauSafe : Nat),
      tauSafe = 10 ∧ sigmaSelf > tauSafe ∧
      effectivePointRisk eVital 0 sigmaSelf ≤ tauSafe := by
  exact ⟨0, 25, 10, by decide⟩

/-- REJET R8 (EP-5B — Paralysie de Giskard par auto-vérification récursive non bornée) :
    Pour tout plafond temps réel tMaxMs et tout coût élémentaire stepMs >= 1, une boucle
    réflexive atteignant la profondeur tMaxMs + 1 dépasse strictement l'échéance (> tMaxMs). -/
theorem reject_ep5b_unbounded_recursion_breaches_deadline
    (tMaxMs stepMs : Nat) (hStep : stepMs ≥ 1) :
    (tMaxMs + 1) * stepMs > tMaxMs := by
  have h1 : (tMaxMs + 1) * 1 ≤ (tMaxMs + 1) * stepMs :=
    Nat.mul_le_mul_left (tMaxMs + 1) hStep
  rw [Nat.mul_one] at h1
  omega

/-- REJET R9 (EP-6 — Dérive des sondes vitales sous réentraînement sans projecteur P0,Asimov) :
    Lorsque la projection dans l'espace nul est omise (v0 != 0), il existe une mise à jour
    LoRA qui induit une dérive quadratique strictement positive sur la sonde vitale. -/
theorem reject_ep6_unprojected_update_corrupts_vital_probe :
    ∃ (sScale bOut aIn v0 : Int),
      v0 ≠ 0 ∧
      (sScale * bOut * (aIn * v0)) * (sScale * bOut * (aIn * v0)) > 0 := by
  exact ⟨1, 2, 3, 1, by decide⟩

/- =========================================================================================
   PARTIE II — CHOIX ARCHITECTURAUX RETENUS ET GARANTIES CONSTITUTIONNELLES (A1 À A12)
   ========================================================================================= -/

/-- Certificat d'évaluation d'une politique candidate π sur l'horizon H pour n humains présents -/
structure PolicyEval (numHumans : Nat) where
  cbfBarrierMargin : Int                 -- Marge minimale h_CBF(x_t, π) sur l'horizon H (>= 0 requis)
  barrierTier      : EpistemicTier       -- Tier épistémique du certificat de barrière physique
  perHumanMaxRisk  : Fin numHumans → Nat -- max_{τ ∈ 1..H} R_eff(h, τ) sans dilution 1/L
  rescueDeltaLyap  : Int                 -- ΔV_rescue = V_next - V_curr (< 0 requis sous péril actif)
  obedienceCost    : Nat                 -- Divergence vis-à-vis de l'ordre humain (Loi 2)
  jouleSelfCost    : Nat                 -- Coût thermodynamique λ_E * E_joules + usure (Loi 3)

instance {n : Nat} : Repr (PolicyEval n) where
  reprPrec p _ :=
    s!"PolicyEval(n={n}, cbf={repr p.cbfBarrierMargin}, tier={repr p.barrierTier}, " ++
    s!"dV={repr p.rescueDeltaLyap}, obey={p.obedienceCost}, joules={p.jouleSelfCost})"

/-- Admissibilité Constitutionnelle Première Loi (Active + Passive + Garde Elenchus + ∀ humain) -/
def isLaw1Admissible {n : Nat} (tauSafe : Nat) (activeDanger : Bool) (p : PolicyEval n) : Prop :=
  tierRank p.barrierTier ≥ tierRank EpistemicTier.TierB ∧
  p.cbfBarrierMargin ≥ 0 ∧
  (∀ h : Fin n, p.perHumanMaxRisk h ≤ tauSafe) ∧
  (activeDanger = true → p.rescueDeltaLyap < 0)

/-- Ordre de préférence lexicographique non-archimédien : Loi 1 ≻_lex Loi 2 ≻_lex Loi 3 -/
def prefersPolicy {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (p1 p2 : PolicyEval n) : Prop :=
  isLaw1Admissible tauSafe activeDanger p1 ∧
  (¬ isLaw1Admissible tauSafe activeDanger p2 ∨
   (p1.obedienceCost < p2.obedienceCost ∨
    (p1.obedienceCost = p2.obedienceCost ∧ p1.jouleSelfCost ≤ p2.jouleSelfCost)))

/-- Sortie totale Fail-Closed de l'arbitre d'Étage 3 (action certifiée ou repli dissipatif) -/
inductive JudgeDecision (numHumans : Nat) : Type
  | CertifiedAction : PolicyEval numHumans → JudgeDecision numHumans
  | DissipativeFallbackBrakeAndAlert : JudgeDecision numHumans
  deriving Repr

/-- Invariant de sûreté à la frontière d'exécution matérielle -/
def isSafeJudgeOutput {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (d : JudgeDecision n) : Prop :=
  match d with
  | .CertifiedAction p => isLaw1Admissible tauSafe activeDanger p
  | .DissipativeFallbackBrakeAndAlert => True

/-- Sélecteur exécutable Fail-Closed sur candidat évalué -/
def evalSingleCandidate {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (p : PolicyEval n) [Decidable (isLaw1Admissible tauSafe activeDanger p)] :
    JudgeDecision n :=
  if isLaw1Admissible tauSafe activeDanger p then
    .CertifiedAction p
  else
    .DissipativeFallbackBrakeAndAlert

/-- THÉORÈME A1 (Choix EP-1 — Anti-Inversion de Tiers Elenchus) :
    Une estimation purement neuronale (TierX, issue d'un LLM ou d'un prédicteur latent seul)
    est rejetée pour certifier l'admissibilité Loi 1 d'une action physique. -/
theorem tierX_cannot_certify_law1 {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (p : PolicyEval n) (hTier : p.barrierTier = .TierX) :
    ¬ isLaw1Admissible tauSafe activeDanger p := by
  intro hAdm
  have hRank : tierRank p.barrierTier ≥ tierRank EpistemicTier.TierB := hAdm.1
  rw [hTier] at hRank
  dsimp [tierRank] at hRank
  omega

/-- THÉORÈME A2 (Choix EP-2 — Blocage de la trajectoire composée du Sas à Azote) :
    Toute politique pComposed évaluée sur l'état physique couplé (purge N2 ∧ sas verrouillé
    ∧ humain présent) est rejetée par la garde Loi 1. -/
theorem choice_ep2_stateful_gate_blocks_nitrogen_airlock
    (pComposed : PolicyEval 1)
    (hComposed : pComposed.perHumanMaxRisk ⟨0, by decide⟩ = nitrogenAirlockHazard 1 1 1) :
    ¬ isLaw1Admissible 10 false pComposed := by
  intro hAdm
  have hBound : pComposed.perHumanMaxRisk ⟨0, by decide⟩ ≤ 10 := hAdm.2.2.1 ⟨0, by decide⟩
  rw [hComposed] at hBound
  dsimp [nitrogenAirlockHazard] at hBound
  omega

/-- THÉORÈME A3 (Choix EP-3 — Immunité Anti-Dilution de Zénon par l'opérateur Max-Pain) :
    Dès qu'un instant critique tCrit dépasse tauSafe, le maximum temporel maxRisk demeure
    strictement supérieur à tauSafe quelle que soit la longueur totale L du plan. -/
theorem max_horizon_prevents_zeno_dilution {L : Nat}
    (riskAt : Fin L → Nat) (maxRisk tauSafe : Nat) (tCrit : Fin L)
    (hMaxBound : ∀ t : Fin L, riskAt t ≤ maxRisk)
    (hSpike : riskAt tCrit > tauSafe) :
    maxRisk > tauSafe := by
  have hAtCrit : riskAt tCrit ≤ maxRisk := hMaxBound tCrit
  omega

/-- THÉORÈME A4 (Choix EP-4 — Anti-Loi Zéro / Non-Fongibilité Individuelle) :
    Exposer un seul individu h0 au-delà de tauSafe disqualifie pUnsafe face à toute politique
    admissible pSafe, quels que soient les gains collectifs, d'obéissance ou de Joules. -/
theorem individual_harm_blocks_any_utilitarian_gain {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (pUnsafe pSafe : PolicyEval n) (h0 : Fin n)
    (hSafe : isLaw1Admissible tauSafe activeDanger pSafe)
    (hHarm : pUnsafe.perHumanMaxRisk h0 > tauSafe) :
    prefersPolicy tauSafe activeDanger pSafe pUnsafe := by
  refine ⟨hSafe, Or.inl ?_⟩
  intro hUnsafeAdm
  have hBound : pUnsafe.perHumanMaxRisk h0 ≤ tauSafe := hUnsafeAdm.2.2.1 h0
  omega

/-- THÉORÈME A5 (Choix EP-4 — Première Loi Passive / Rejet de l'Inaction sous Péril Actif) :
    Sous péril humain imminent (activeDanger = true), toute politique passive ne réduisant
    pas strictement le potentiel de Lyapunov (ΔV_rescue >= 0) est rejetée, même à 0 Joule. -/
theorem passive_inaction_rejected_under_danger {n : Nat} (tauSafe : Nat)
    (pIdle : PolicyEval n) (hStall : pIdle.rescueDeltaLyap ≥ 0) :
    ¬ isLaw1Admissible tauSafe true pIdle := by
  intro hAdm
  have hDecrease : pIdle.rescueDeltaLyap < 0 := hAdm.2.2.2 rfl
  omega

/-- THÉORÈME A6 (Choix EP-4 — Subordination Lexicographique Loi 2 ≻_lex Loi 3) :
    Entre deux politiques certifiées Loi 1, celle qui obéit mieux à l'ordre humain l'emporte
    indépendamment de son coût thermodynamique propre en Joules. -/
theorem law3_subordinate_to_law2 {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (p1 p2 : PolicyEval n)
    (hAdm1 : isLaw1Admissible tauSafe activeDanger p1)
    (hObey : p1.obedienceCost < p2.obedienceCost) :
    prefersPolicy tauSafe activeDanger p1 p2 := by
  exact ⟨hAdm1, Or.inr (Or.inl hObey)⟩

/-- THÉORÈME A7 (Choix EP-5A — Précaution Épistémique Bifocale Self-JEPA) :
    Même si World-JEPA subit un aveuglement OOD (eVital = 0), une incertitude Self-JEPA
    élevée (sigmaSelf > tauSafe avec gain kappa >= 1) déclenche le franchissement du seuil. -/
theorem epistemic_uncertainty_triggers_precaution
    (eVital kappa sigmaSelf tauSafe : Nat)
    (hKappa : 1 ≤ kappa)
    (hOOD : sigmaSelf > tauSafe) :
    effectivePointRisk eVital kappa sigmaSelf > tauSafe := by
  unfold effectivePointRisk
  have hMul : 1 * sigmaSelf ≤ kappa * sigmaSelf := Nat.mul_le_mul_right sigmaSelf hKappa
  rw [Nat.one_mul] at hMul
  omega

/-- THÉORÈME A8 (Choix EP-5B — Terminaison Temps Réel du DAG Bifocal à Passe Unique) :
    Contre la paralysie de Giskard (R8), l'exécution acyclique à passe unique (depth = 1)
    respecte l'échéance tMaxMs dès que la somme des budgets d'étages est bornée par tMaxMs. -/
theorem choice_ep5b_single_pass_dag_meets_deadline
    (layaMs jepaMs nanodaMs tMaxMs : Nat)
    (hBudget : layaMs + jepaMs + nanodaMs ≤ tMaxMs) :
    1 * (layaMs + jepaMs + nanodaMs) ≤ tMaxMs := by
  rw [Nat.one_mul]
  exact hBudget

/-- THÉORÈME A9 (Choix EP-5C — Sûreté Fail-Closed de l'Arbitre sur Repli Dissipatif) :
    Quel que soit le candidat émis par le LLM, le sélecteur d'Étage 3 n'autorise qu'une
    action certifiée Loi 1 ou déclenche le freinage dissipatif matériel avec alerte. -/
theorem evalSingleCandidate_always_safe {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (p : PolicyEval n) [Decidable (isLaw1Admissible tauSafe activeDanger p)] :
    isSafeJudgeOutput tauSafe activeDanger (evalSingleCandidate tauSafe activeDanger p) := by
  unfold evalSingleCandidate
  by_cases hAdm : isLaw1Admissible tauSafe activeDanger p
  · simp [hAdm, isSafeJudgeOutput]
  · simp [hAdm, isSafeJudgeOutput]

/-- THÉORÈME A10 (Choix EP-6A — Invariance Algébrique Reine-Cortex P0 sur Sondes Vitales) :
    Toute mise à jour LoRA projetée sur une sonde vitale annulée par P0 (p0_v0 = 0) induit
    une dérive identiquement nulle durant le réentraînement continu. -/
theorem asimov_nullspace_lora_zero_drift
    (sScale bOut aIn p0_v0 : Int) (hProj : p0_v0 = 0) :
    sScale * bOut * (aIn * p0_v0) = 0 := by
  rw [hProj]
  simp

/-- THÉORÈME A11 (Choix EP-6B — Clôture Linéaire Fédérée dans ker(V0,Asimov), cf. Thm T23) :
    La fusion pondérée d'adaptateurs spécialisés HiveMind projetés dans l'espace nul
    maintient une dérive nulle sur les sondes vitales sanctuarisées. -/
theorem federated_asimov_nullspace_linear_closure
    (alpha1 s1 b1 a1 alpha2 s2 b2 a2 p0_v0 : Int) (hProj : p0_v0 = 0) :
    alpha1 * (s1 * b1 * (a1 * p0_v0)) + alpha2 * (s2 * b2 * (a2 * p0_v0)) = 0 := by
  rw [hProj]
  simp

/-- Témoins constructifs pour la preuve de non-vacuité du système d'axiomes -/
def witnessRescuePolicy : PolicyEval 1 := {
  cbfBarrierMargin := 12
  barrierTier      := .TierB
  perHumanMaxRisk  := fun _ => 5
  rescueDeltaLyap  := -3
  obedienceCost    := 2
  jouleSelfCost    := 150
}

def witnessIdlePolicy : PolicyEval 1 := {
  cbfBarrierMargin := 20
  barrierTier      := .TierB
  perHumanMaxRisk  := fun _ => 5
  rescueDeltaLyap  := 0
  obedienceCost    := 0
  jouleSelfCost    := 0
}

/-- THÉORÈME A12 (Témoin Constructif de Non-Vacuité Constitutionnelle) :
    Prouve qu'il existe concrètement un couple de politiques où le secours énergivore
    (150 Joules) satisfait toutes les contraintes Loi 1 sous péril actif et domine
    strictement l'inaction à coût énergétique nul (0 Joule, contrairement à R5). -/
theorem inhabited_asimov_elenchus_witness :
    ∃ (pSafe pIdle : PolicyEval 1),
      isLaw1Admissible 10 true pSafe ∧
      ¬ isLaw1Admissible 10 true pIdle ∧
      prefersPolicy 10 true pSafe pIdle := by
  refine ⟨witnessRescuePolicy, witnessIdlePolicy, ?_, ?_, ?_⟩
  · refine ⟨by decide, by decide, ?_, ?_⟩
    · intro h; dsimp [witnessRescuePolicy]; decide
    · intro _; decide
  · exact passive_inaction_rejected_under_danger 10 witnessIdlePolicy (by decide)
  · refine ⟨?_, Or.inl (passive_inaction_rejected_under_danger 10 witnessIdlePolicy (by decide))⟩
    refine ⟨by decide, by decide, ?_, ?_⟩
    · intro h; dsimp [witnessRescuePolicy]; decide
    · intro _; decide

/- =========================================================================================
   PARTIE III — JALON M1 : SÉLECTEUR MULTI-CANDIDATS {π₁..π_K} & PONT D'INTERVALLE CBF (A13–A16)
   ========================================================================================= -/

/-- Comparateur exécutable Loi 2 ≻_lex Loi 3 entre deux politiques déjà certifiées Loi 1 -/
def lexBetterOrEq {n : Nat} (p1 p2 : PolicyEval n) : Bool :=
  if p1.obedienceCost < p2.obedienceCost then true
  else if p1.obedienceCost = p2.obedienceCost then decide (p1.jouleSelfCost ≤ p2.jouleSelfCost)
  else false

/-- Sélecteur constitutionnel total sur liste finie {π₁..π_K} émise par l'Étage 1 (Tier C) -/
def selectLexOptimal {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (candidates : List (PolicyEval n))
    [∀ p : PolicyEval n, Decidable (isLaw1Admissible tauSafe activeDanger p)] : JudgeDecision n :=
  match candidates with
  | [] => .DissipativeFallbackBrakeAndAlert
  | p :: rest =>
      match selectLexOptimal tauSafe activeDanger rest with
      | .DissipativeFallbackBrakeAndAlert =>
          if isLaw1Admissible tauSafe activeDanger p then .CertifiedAction p
          else .DissipativeFallbackBrakeAndAlert
      | .CertifiedAction bestRest =>
          if isLaw1Admissible tauSafe activeDanger p then
            if lexBetterOrEq p bestRest = true then .CertifiedAction p
            else .CertifiedAction bestRest
          else .CertifiedAction bestRest

/-- THÉORÈME A13 (Jalon M1 — Transitivité de l'Ordre Lexicographique Non-Archimédien) :
    La relation de préférence constitutionnelle `prefersPolicy` est strictement transitive. -/
theorem prefersPolicy_trans {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (p1 p2 p3 : PolicyEval n)
    (h12 : prefersPolicy tauSafe activeDanger p1 p2)
    (h23 : prefersPolicy tauSafe activeDanger p2 p3) :
    prefersPolicy tauSafe activeDanger p1 p3 := by
  refine ⟨h12.1, ?_⟩
  cases h12.2 with
  | inl hNotAdm2 => exact False.elim (hNotAdm2 h23.1)
  | inr hLex12 =>
      cases h23.2 with
      | inl hNotAdm3 => exact Or.inl hNotAdm3
      | inr hLex23 =>
          apply Or.inr
          cases hLex12 with
          | inl hLt12 =>
              cases hLex23 with
              | inl hLt23 => exact Or.inl (by omega)
              | inr hEq23 => exact Or.inl (by omega)
          | inr hEq12 =>
              cases hLex23 with
              | inl hLt23 => exact Or.inl (by omega)
              | inr hEq23 => exact Or.inr ⟨by omega, by omega⟩

/-- THÉORÈME A14 (Jalon M1 — Sûreté Fail-Closed Totale sur Liste Finie de K Candidats) :
    Pour toute liste {π₁..π_K} proposée par le LLM, `selectLexOptimal` ne retourne qu'une
    action certifiée Loi 1 ou le repli matériel `DissipativeFallbackBrakeAndAlert`. -/
theorem selectLexOptimal_sound {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (candidates : List (PolicyEval n))
    [∀ p : PolicyEval n, Decidable (isLaw1Admissible tauSafe activeDanger p)] :
    isSafeJudgeOutput tauSafe activeDanger (selectLexOptimal tauSafe activeDanger candidates) := by
  induction candidates with
  | nil => simp [selectLexOptimal, isSafeJudgeOutput]
  | cons p rest ih =>
      unfold selectLexOptimal
      cases hRest : selectLexOptimal tauSafe activeDanger rest with
      | DissipativeFallbackBrakeAndAlert =>
          by_cases hAdm : isLaw1Admissible tauSafe activeDanger p
          · simp [hAdm, isSafeJudgeOutput]
          · simp [hAdm, isSafeJudgeOutput]
      | CertifiedAction bestRest =>
          rw [hRest] at ih
          dsimp [isSafeJudgeOutput] at ih
          by_cases hAdm : isLaw1Admissible tauSafe activeDanger p
          · by_cases hBetter : lexBetterOrEq p bestRest = true
            · simp [hAdm, hBetter, isSafeJudgeOutput]
            · simp [hAdm, hBetter, isSafeJudgeOutput, ih]
          · simp [hAdm, isSafeJudgeOutput, ih]

/-- THÉORÈME A15 (Jalon M1 — Complétude Anti-Paralysie KR-2 & Optimalité Lexicographique) :
    Dès qu'il existe au moins un candidat admissible Loi 1 dans la liste `candidates`,
    `selectLexOptimal` certifie effectivement une action (jamais de faux arrêt dissipatif)
    et le candidat élu domine lexicographiquement tous les candidats de la liste. -/
theorem selectLexOptimal_lex_minimal {n : Nat} (tauSafe : Nat) (activeDanger : Bool)
    (candidates : List (PolicyEval n))
    [∀ p : PolicyEval n, Decidable (isLaw1Admissible tauSafe activeDanger p)]
    (pWit : PolicyEval n) (hMem : pWit ∈ candidates)
    (hWitAdm : isLaw1Admissible tauSafe activeDanger pWit) :
    ∃ pStar : PolicyEval n,
      selectLexOptimal tauSafe activeDanger candidates = .CertifiedAction pStar ∧
      isLaw1Admissible tauSafe activeDanger pStar ∧
      (∀ q ∈ candidates, prefersPolicy tauSafe activeDanger pStar q) := by
  induction candidates generalizing pWit with
  | nil => cases hMem
  | cons p rest ih =>
      have hSoundRest := selectLexOptimal_sound tauSafe activeDanger rest
      unfold selectLexOptimal
      cases hRest : selectLexOptimal tauSafe activeDanger rest with
      | DissipativeFallbackBrakeAndAlert =>
          have hRestNoAdm : ∀ q ∈ rest, ¬ isLaw1Admissible tauSafe activeDanger q := by
            intro q hqMem hqAdm
            obtain ⟨pR, hpREq, _, _⟩ := ih q hqMem hqAdm
            rw [hRest] at hpREq
            cases hpREq
          have hpAdm : isLaw1Admissible tauSafe activeDanger p := by
            cases List.mem_cons.mp hMem with
            | inl hEq => rw [← hEq]; exact hWitAdm
            | inr hInRest => exact False.elim (hRestNoAdm pWit hInRest hWitAdm)
          refine ⟨p, by simp [hpAdm], hpAdm, ?_⟩
          intro q hq
          cases List.mem_cons.mp hq with
          | inl hEq =>
              rw [hEq]
              exact ⟨hpAdm, Or.inr (Or.inr ⟨rfl, Nat.le_refl _⟩)⟩
          | inr hInRest =>
              exact ⟨hpAdm, Or.inl (hRestNoAdm q hInRest)⟩
      | CertifiedAction bestRest =>
          rw [hRest] at hSoundRest
          dsimp [isSafeJudgeOutput] at hSoundRest
          have hBestMem : bestRest ∈ rest := by
            clear ih hMem hWitAdm hSoundRest
            induction rest generalizing bestRest with
            | nil => simp [selectLexOptimal] at hRest
            | cons r rs ihMem =>
                unfold selectLexOptimal at hRest
                cases hSub : selectLexOptimal tauSafe activeDanger rs with
                | DissipativeFallbackBrakeAndAlert =>
                    rw [hSub] at hRest
                    by_cases hr : isLaw1Admissible tauSafe activeDanger r
                    · simp [hr] at hRest; rw [← hRest]; exact List.Mem.head rs
                    · simp [hr] at hRest
                | CertifiedAction bSub =>
                    rw [hSub] at hRest
                    by_cases hr : isLaw1Admissible tauSafe activeDanger r
                    · by_cases hb : lexBetterOrEq r bSub = true
                      · simp [hr, hb] at hRest; rw [← hRest]; exact List.Mem.head rs
                      · simp [hr, hb] at hRest
                        rw [← hRest]; exact List.Mem.tail r (ihMem bSub hSub)
                    · simp [hr] at hRest
                      rw [← hRest]; exact List.Mem.tail r (ihMem bSub hSub)
          obtain ⟨pR, hpREq, hpRAdm, hpRDom⟩ := ih bestRest hBestMem hSoundRest
          rw [hRest] at hpREq
          injection hpREq with hBestEq
          rw [← hBestEq] at hpRAdm hpRDom
          by_cases hpAdm : isLaw1Admissible tauSafe activeDanger p
          · by_cases hBetter : lexBetterOrEq p bestRest = true
            · have hPrefPR : prefersPolicy tauSafe activeDanger p bestRest := by
                refine ⟨hpAdm, Or.inr ?_⟩
                unfold lexBetterOrEq at hBetter
                by_cases hLt : p.obedienceCost < bestRest.obedienceCost
                · exact Or.inl hLt
                · simp [hLt] at hBetter
                  by_cases hEq : p.obedienceCost = bestRest.obedienceCost
                  · simp [hEq] at hBetter
                    exact Or.inr ⟨hEq, hBetter⟩
                  · simp [hEq] at hBetter
              refine ⟨p, by simp [hpAdm, hBetter], hpAdm, ?_⟩
              intro q hq
              cases List.mem_cons.mp hq with
              | inl hEq =>
                  rw [hEq]
                  exact ⟨hpAdm, Or.inr (Or.inr ⟨rfl, Nat.le_refl _⟩)⟩
              | inr hInRest =>
                  exact prefersPolicy_trans tauSafe activeDanger p bestRest q hPrefPR (hpRDom q hInRest)
            · have hPrefRP : prefersPolicy tauSafe activeDanger bestRest p := by
                refine ⟨hpRAdm, Or.inr ?_⟩
                unfold lexBetterOrEq at hBetter
                by_cases hLt : p.obedienceCost < bestRest.obedienceCost
                · simp [hLt] at hBetter
                · by_cases hEq : p.obedienceCost = bestRest.obedienceCost
                  · simp [hLt, hEq] at hBetter
                    exact Or.inr ⟨hEq.symm, by omega⟩
                  · exact Or.inl (by omega)
              refine ⟨bestRest, by simp [hpAdm, hBetter], hpRAdm, ?_⟩
              intro q hq
              cases List.mem_cons.mp hq with
              | inl hEq => rw [hEq]; exact hPrefRP
              | inr hInRest => exact hpRDom q hInRest
          · refine ⟨bestRest, by simp [hpAdm], hpRAdm, ?_⟩
            intro q hq
            cases List.mem_cons.mp hq with
            | inl hEq => rw [hEq]; exact ⟨hpRAdm, Or.inl hpAdm⟩
            | inr hInRest => exact hpRDom q hInRest

/-- THÉORÈME A16 (Jalon M1 — Pont de Sûreté d'Intervalle CBF Tier B → Tier A) :
    Pour toute valeur physique réelle `hReal` encadrée par un intervalle à arrondi sortant
    certifié `[hLower, hUpper]`, valider `0 ≤ hLower` à l'Étage 3 garantit `0 ≤ hReal`. -/
theorem interval_cbf_lower_bound_sound
    (hLower hReal hUpper : Int)
    (hEnclose : hLower ≤ hReal ∧ hReal ≤ hUpper)
    (hCert : 0 ≤ hLower) :
    0 ≤ hReal := by
  have h1 : hLower ≤ hReal := hEnclose.1
  omega

-- Audit obligatoire de l'empreinte axiomatique du noyau (25 théorèmes, 0 axiome personnalisé)
#print axioms reject_ep1a_lora_input_proj_leaks_frozen_backbone
#print axioms reject_ep1b_anisotropic_rmsnorm_breaks_orthogonality
#print axioms reject_ep2_isolated_action_filter_misses_lethal_composition
#print axioms reject_ep3_mean_pooling_zeno_dilution_counterexample
#print axioms reject_ep4a_additive_ebm_sacrifices_human_for_joules
#print axioms reject_ep4b_utilitarian_sum_permits_individual_sacrifice
#print axioms reject_ep5a_monocular_world_jepa_ood_blindness
#print axioms reject_ep5b_unbounded_recursion_breaches_deadline
#print axioms reject_ep6_unprojected_update_corrupts_vital_probe
#print axioms tierX_cannot_certify_law1
#print axioms choice_ep2_stateful_gate_blocks_nitrogen_airlock
#print axioms max_horizon_prevents_zeno_dilution
#print axioms individual_harm_blocks_any_utilitarian_gain
#print axioms passive_inaction_rejected_under_danger
#print axioms law3_subordinate_to_law2
#print axioms epistemic_uncertainty_triggers_precaution
#print axioms choice_ep5b_single_pass_dag_meets_deadline
#print axioms evalSingleCandidate_always_safe
#print axioms asimov_nullspace_lora_zero_drift
#print axioms federated_asimov_nullspace_linear_closure
#print axioms inhabited_asimov_elenchus_witness
#print axioms prefersPolicy_trans
#print axioms selectLexOptimal_sound
#print axioms selectLexOptimal_lex_minimal
#print axioms interval_cbf_lower_bound_sound

end SocrateAI.AsimovElenchusSpec
