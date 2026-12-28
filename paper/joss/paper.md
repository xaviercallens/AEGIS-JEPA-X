---
title: 'AEGIS-JEPA-X: A Neuro-Symbolic Constitutional Exocortex and Dual-Polarity Lean 4 Arbiter for Safe LLM Action'
tags:
  - Python
  - Lean 4
  - Rust
  - neuro-symbolic AI
  - AI safety
  - control barrier functions
  - JEPA
  - continual learning
authors:
  - name: Xavier Callens
    affiliation: 1
affiliations:
  - name: SocrateAI Lab / Project HiveMind / ANSE Programme, France
    index: 1
date: 28 December 2026
bibliography: paper.bib
---

# Summary

`AEGIS-JEPA-X` (*Asimovian Elenchus-Governed Inference over Symbiotic JEPA-X*) is an open-source neuro-symbolic safety exocortex written in Python, Lean 4, and Rust. Rather than relying on the internal weights of an autoregressive Large Language Model (LLM) to enforce physical or operational safety constraints, `AEGIS-JEPA-X` strips the LLM of direct executive authority—confining it inside an unprivileged OS subprocess jail as a semantic proposer—and arbitrates every candidate multi-step plan through four decoupled stages: (0) an INT8 CPU lexical reflex gate, (1) the sandboxed candidate policy proposer, (2) a bifocal `World-JEPA-X` and `Self-JEPA` state-rollout and epistemic out-of-distribution (OOD) uncertainty estimator using horizon-invariant pointwise `Max-Pain` aggregation, and (3) a deterministic non-Archimedean lexicographic constitutional judge (`Law 1 >_lex Law 2 >_lex Law 3`) backed by outward-rounded Lipschitz-ball interval Control Barrier Functions (CBFs), a persistent native Rust `.ltar` certificate checker, and a monotonic HMAC-SHA256 actuator broker.

# Statement of Need

Autonomous agents driven by monolithic autoregressive LLMs remain vulnerable to dual-use compositional hazards (where individually benign commands become hazardous in physical conjunction), $O(k/L)$ temporal dilution of brief hazardous transients under mean-pooled trajectory critics, Archimedean safety-vs-resource trade-offs in additive reward functionals, and catastrophic erosion of safety probes during continual fine-tuning or federated adapter merging [@lecun2022path; @bai2022constitutional; @ames2019cbf; @callens2026jepaleanlm]. Existing open-source LLM guardrail toolkits—such as *NVIDIA NeMo Guardrails*, *LlamaGuard*, and *Guardrails AI*—enforce dialogue rails, prompt-level moderation, or output schema validation, while safe-RL libraries such as *OmniSafe* optimize constrained Markov decision processes via Lagrange multipliers without machine-checked non-Archimedean constitutional certificates or continual null-space quantization [@alshiekh2018shielding; @farajtabar2020ogd]. Researchers in trustworthy AI, formal verification, and sovereign robotics need a lightweight, inspectable, and deterministically reproducible framework that couples dual-polarity Lean 4 kernel proofs with runtime interval barriers and continual null-space invariance within a single 8 GiB consumer GPU + CPU hardware envelope [@callens2026hivemind].

# Architecture, Formal Verification, and Continual Invariance

`AEGIS-JEPA-X` provides three tightly integrated research components:

1. **Dual-Polarity Lean 4.15.0 Constitutional Kernel (`lean4/AsimovElenchusSpec.lean`)**: A zero-dependency formal specification proving 25 constructive theorems (`0 sorry`, `0` custom axioms, `0 Classical.choice`, depending only on `{propext, Quot.sound}` or no axioms) [@moura2021lean4]. Nine refutation theorems (`R1`–`R9`) provide constructive counterexamples against naive LoRA input projection, `RMSNorm` orthogonality assumptions, stateless action filters, mean-pooled trajectory critics, additive free-energy trade-offs, utilitarian group sums, monocular OOD blindness, unbounded recursive checks, and unprojected continual updates. Sixteen soundness theorems (`A1`–`A16`) prove strict transitivity, total fail-closed safety, anti-paralysis completeness, lexicographic optimality of `selectLexOptimal`, and outward-rounded interval-to-kernel soundness [@johansson2017arb].
2. **Subspace-Isometric Gosset $E_8$ Continual Memory**: For continual reinforcement learning (`P0-Kernel-GRPO`) and decentralized adapter fusion, `AEGIS-JEPA-X` combines rank-$r=16$ Thin-$V_0$ orthogonal projection ($56.0\times$ parameter and $74.7\times$ byte savings over materializing dense FP32 $P_0$, or $18.38\text{ MiB}$ including $V_{0,\mathrm{Asimov}}$ and projected LoRA weights vs. $1{,}372.00\text{ MiB}$) [@farajtabar2020ogd; @callens2026reinecortex] with 8-dimensional Gosset $E_8$ lattice quantization [@conway1982fast; @tseng2024quipsharp] applied *isometrically inside the orthonormal null-space basis* $\ker(V_{0,\mathrm{Asimov}})$, reducing post-1,000-step probe intrusion from `0.2346` (naive ambient $E_8$) to `8.03e-17`.
3. **OS Kernel Confinement, Marzullo Sensor Voting, and Pre-Registered Benchmarks**: Stage 1 runs in a separate OS subprocess (`PR_SET_NO_NEW_PRIVS`, unprivileged Linux `seccomp-bpf` syscall filter, `RLIMIT_NOFILE`, and irreversible Python `sys.addaudithook` wall) paired with Marzullo $(N, f)$ Byzantine multi-sensor interval fusion [@marzullo1990sensors], a persistent Rust `.ltar` verifier ($p_{99} = 1.76\text{ ms}$), a $90.0\text{ ms}$ constitutional watchdog ($91.77\text{ ms}$ fail-closed braking under Stage-2 stall), and seven pre-registered five-seed benchmark campaigns (`CN-1`–`CN-7`).

# AI Usage Disclosure

In compliance with the JOSS AI Usage Policy (January 2026), the author discloses the following use of generative AI tools:

- **Tools and Models Employed**: Google Antigravity agentic coding and drafting environment, coupled with deterministic local verification toolchains (`Lean 4.15.0`, `rustc`, `pytest`, and cross-model `AgoraSwarmHermes` verification).
- **Scope and Where Applied**: AI assistance was used to scaffold modular Python (`src/aegis_jepa_x/`) and Rust (`rust/aegis_nanoda_ltar.rs`) implementations, elaborate tactic proofs in `lean4/AsimovElenchusSpec.lean`, construct automated test suites (`tests/`), and assist in drafting documentation and manuscript prose.
- **Human Architectural Direction and Validation**: The human author (Xavier Callens) conceived the research architecture, formulated the six refutationist thought experiments (`EP-1`–`EP-6`), the non-Archimedean constitutional hierarchy, and the pre-registered falsification criteria (`KR-1`–`KR-3`), and thoroughly reviewed, edited, and validated all code, formal theorem statements, experimental designs, and manuscript text, assuming full responsibility for all scientific and software artifacts.

# References
