# Pont d'Extension avec Project HiveMind (`HIVEMIND_EXTENSION_BRIDGE.md`)

`AEGIS-JEPA-X` est conçu comme une **extension modulaire de [Project HiveMind](https://github.com/xaviercallens/HiveMind)** fonctionnant dans deux modes complémentaires :

1. **Mode Couplé HiveMind (`project-hivemind` présent dans l'environnement ou via `HIVEMIND_ROOT`)** :
   `aegis_jepa_x.hivemind_bridge` se connecte dynamiquement aux briques existantes de `hivemind` sans dupliquer les poids ni casser l'isolation Producteur / Vérificateur :
   - `hivemind.jepa.nullspace_e8_codec` (`compress_p0_lora_in_nullspace`, `nearest_e8`) pour la compression isométrique d'adaptateurs LoRA dans $\ker(V_{0,\text{Asimov}})$ sur le réseau de Gosset $E_8 = D_8 \cup (D_8 + \frac{1}{2}\mathbf{1})$.
   - `hivemind.jepa.lean4_kernel_cache_optimizer` (`audit_comparator_and_nanoda_safety`) pour l'audit Tri-Axial et la compatibilité avec le vérificateur Rust `nanoda_lib` sur overlays `.ltar`.
   - `hivemind.swarm.s35_03_elenchus_leanlib_sundials_r64` pour l'audit Lean 4 à commentaires purgés (*comment-stripped sorry/admit/native_decide scan*) et la provenance déterministe R-64 SHA-256.
2. **Mode Souverain Autonome (Standalone CPU / ≤ 8 Go VRAM)** :
   Lorsque `project-hivemind` n'est pas installé localement, `AEGIS-JEPA-X` fournit ses implémentations de référence autonomes en Python/NumPy pur (décodage exact du réseau de Gosset $E_8$ de Conway-Sloane, factorisation Thin-$V_0$, solveur CBF d'intervalles à arrondi sortant `math.nextafter`, et invocateur direct du noyau Lean 4).

## Cartographie des interfaces `HiveMind` ↔ `AEGIS-JEPA-X`

| Étage AEGIS-JEPA-X | Module `aegis_jepa_x` | Brique `Project HiveMind` associée | Tier Elenchus |
| :--- | :--- | :--- | :--- |
| **Étage 0** (Portier Système 1) | `stage0_laya_reflex.py` | `GWAYA / Laya-LoRA` (`hivemind.security.hivemind_firewall`) | Tier X (CPU INT8, `< 35 ms`) |
| **Étage 1** (Proposeur destitué) | `stage1_proposer.py` | `GWAYA Agora 1.5B/3B` (`hivemind.jepa.gwaya_sandbox`) | Tier C (`0` accès actionneurs) |
| **Étage 2** (Cœur Bifocal JEPA-X) | `stage2_bifocal_jepa.py` | `JEPA-PhysLM / BioLM / SecLM` (`hivemind.jepa.jepa_x_specialist_router`, `stp.py`) | Tier X (`Max-Pain` + O3 + $J_{\text{stp}}$) |
| **Étage 3** (Juge Elenchus-Asimov) | `stage3_elenchus_gate.py` & `lean_verifier.py` | `lean4_kernel_cache_optimizer` + `s35_03_elenchus_leanlib_sundials_r64` | Tier A (Lean 4) + Tier B (CBF) |
| **Consolidation Nocturne** | `reine_cortex_p0.py` | `hivemind.jepa.nullspace_e8_codec` & `nullspace_jepa_rescuer` | Invariance algébrique $\ker(V_{0,\text{Asimov}})$ |

## Installation conjointe avec Project HiveMind

```bash
# Dans un environnement virtuel partagé avec Project HiveMind :
uv pip install -e /chemin/vers/HiveMind
uv pip install -e ".[dev]"

# Audit du pont d'extension HiveMind + Noyau Lean 4 :
aegis-jepa-x audit-hivemind-bridge
```
