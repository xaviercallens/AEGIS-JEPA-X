# Lessons Learned Ledger (`LL.md`) — AEGIS-JEPA-X

Registre méthodologique cumulatif (SocrateAI Lab / Project HiveMind / Programme ANSE).

- **LL-01 (2026-12-27 — Synthèse d'instance `Repr` sous Lean 4.15 pour structures à champs fonctionnels)** : Dans `lean4/AsimovElenchusSpec.lean`, `PolicyEval numHumans` contient le champ `perHumanMaxRisk : Fin numHumans → Nat`. Dériver automatiquement `Repr` sur `JudgeDecision` échoue tant qu'une instance explicite `Repr (PolicyEval n)` n'est pas fournie. L'ajout d'une instance explicite formatant les champs scalaires certifiés permet la compilation Core Lean 4 pure en code retour `0` sans dépendre de `Classical.choice` (`10` théorèmes sans aucun axiome, `11` théorèmes reposant uniquement sur `{propext, Quot.sound}`).
- **LL-02 (2026-12-27 — Complétude de l'alignement dialectique EP-1..EP-6 ↔ CN-1..CN-6)** : Chaque expérience de pensée contradictoire (`EP-1` à `EP-6`) doit posséder à la fois son couple de théorèmes à double polarité (`R*` rejet constructif ↔ `A*` garantie du choix retenu) et son contrôle négatif exécutable pré-enregistré (`CN-1` à `CN-6`) muni de distributions d'entrée explicites et de critères d'abandon (`KR-1` à `KR-3`).
