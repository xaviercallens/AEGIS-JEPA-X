# Changelog — AEGIS-JEPA-X

Toutes les évolutions notables de ce projet sont consignées dans ce fichier conformément à la discipline de pré-enregistrement ANSE / Elenchus.

## [1.0.2] — 2026-12-27

### Added
- **Manifeste AEGIS-Asimov bilingue Français / Anglais** ([`MANIFESTO.md`](MANIFESTO.md)) : charte constitutionnelle en sept articles (`Article 0` à `Article VI`) pour des robots et intelligences artificielles respectueux et subordonnés à l'humain, illustrée article par article par les 25 théorèmes Lean 4 constructifs et les résultats scellés `CN-1`..`CN-7` du PoC.
- **Emblème architectural `E8 · SYSTEMA · COGNITIO`** ([`docs/assets/aegis_asimov_manifesto_emblem.jpg`](docs/assets/aegis_asimov_manifesto_emblem.jpg)) illustrant la séparation structurelle entre le proposeur linguistique, le bouclier formel $E_8$ / Lean 4 protégeant l'humain et les actionneurs robotiques.

## [1.0.1] — 2026-12-27

### Added
- **Rapport complet de validation du concept PoC** ([`docs/POC_VALIDATION_REPORT.md`](docs/POC_VALIDATION_REPORT.md)) consolidant l'empreinte axiomatique exacte des 25 théorèmes Lean 4, les intervalles de confiance de Wilson à 95 % sur les 7 contrôles négatifs (`CN-1` à `CN-7`), l'évaluation des *Kill Rules* (`KR-1` à `KR-3`), le budget souverain `≤ 5,8 Go / 8 Go VRAM` et les traces d'arbitrage live multi-processus.
- Fichier `CHANGELOG.md` traçant les jalons `prereg/AEGIS-CN-01`, `prereg/AEGIS-CN-02`, `v1.0.0` et `v1.0.1`.

## [1.0.0] — 2026-12-27

### Added
- **Phase 0 (`prereg/AEGIS-CN-02`)** : Pré-enregistrement strict M1–M4 scellé avant implémentation.
- **Jalon M1** : Théorèmes Lean 4 `A13`–`A16` (`selectLexOptimal`, 25 théorèmes constructifs sans `Classical.choice`) et démon Rust natif `rust/aegis_nanoda_ltar.rs` + `NanodaLtarDaemon` (`p99 = 1.76 ms < 20 ms`).
- **Jalon M2** : `LayaOnnxInt8Backend` (CPU INT8 normalisé $L_2$), `GwayaProposerClient` (JSON `Tier C`), `StiffMultiCompartmentAirlock6DoFSim` (conservation R-64 $|\Delta m| = 2.22 \times 10^{-16}$, Peukert, 6-DoF), `SpectralBifocalJepaModel` (`SIGReg`, `JEPA-BFS`) et `LipschitzBallIntervalCbfSolver`.
- **Jalon M3** : Codec $E_8$ isométrique en espace nul, `CertifiedE8TrapHead`, audit VRAM `4 969.91 Mio / 8 192 Mio` (Thin-$V_0$ `28.0x`), `HippocampalReplayEngine` et `NightlyDreamP0GrpoTrainer` (`KR-3 = 8.03 × 10⁻¹⁷`).
- **Jalon M4** : `IsolatedProposerSubprocessJail` (`PR_SET_NO_NEW_PRIVS`, audit-hook), `IsolatedArbiterDaemon` (Watchdog `100 ms`, `p99 = 6.72 ms`) et `FastMcpActuatorBroker` (HMAC-SHA256 à nonce monotone).

## [0.1.0] — 2026-12-27

### Added
- Spécification fondatrice `AEGIS-JEPA-X`, noyau formel Lean 4 initial (21 théorèmes `R1`–`R9` et `A1`–`A12`), pré-enregistrement `prereg/AEGIS-CN-01`, pipeline PoC en 4 étages et pont d'extension `Project HiveMind`.
