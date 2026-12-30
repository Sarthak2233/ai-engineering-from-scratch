# Personal AI Learning Progress Ledger (Single Source of Truth)

> Managed strictly under `my-ai-journey/governance/GOVERNANCE.md`, `my-ai-journey/governance/COLAB_MCP_RUNBOOK.md`, and `.agents/rules/learning-governance.md`.
> `LEARNING.md` mirrors high-level status for `.agents/skills/learn`.
> **Never inflate scores or competency levels.** Never claim unrecorded progress.
> **Blank-slate policy:** No existing personal/work projects are referenced.
> **Colab-First policy:** All ML/DL/GPU work runs on Colab via `colab-mcp` (portable notebooks under `my-ai-journey/notebooks/waveN/`, zero Drive lock-in; heavy files gitignored).

---

## 1. Current Cursor

- **Active State:** `STATE D — ASSESSMENT` *(ready to run Step 1 Diagnostic Baseline `D1`–`D6`)*
- **Current Wave:** `W1` (Pre-Entry Diagnostic)
- **Current Subphase:** Diagnostic Baseline (`D1`–`D6`)
- **Current Module:** `my-ai-journey/governance/DIAGNOSTIC_BASELINE.md` — Cluster `D1`
- **Pace Mode:** As fast as possible *(diagnostic-accelerated, zero fluff)*
- **Last Updated:** `2026-12-30`
- **Next Expected Activity:** Reload MCP Servers (if not done yet) to activate `colab-mcp`, run safe connection check, and complete Diagnostic Cluster `D1`.

---

## 2. Competency Matrix (`C01`–`C15`)

Allowed levels: `Unassessed` · `Exposure` · `Familiarity` · `Working Knowledge` · `Engineering Proficiency` · `Advanced Mastery`

| ID | Capability | Current Level | Evidence / Subphase Passed | Last Assessed |
|----|------------|---------------|----------------------------|---------------|
| `C01` | Mathematical & computational foundations | `Unassessed` | — | — |
| `C02` | Internal mechanics of classical ML algorithms | `Unassessed` | — | — |
| `C03` | Neural networks & deep learning architectures | `Unassessed` | — | — |
| `C04` | Transformers, LLMs & multimodal architectures | `Unassessed` | — | — |
| `C05` | Building & training ML/DL models | `Unassessed` | — | — |
| `C06` | Modern generative AI systems | `Unassessed` | — | — |
| `C07` | RAG & knowledge-intensive applications | `Unassessed` | — | — |
| `C08` | Autonomous & multi-agent systems | `Unassessed` | — | — |
| `C09` | AI-powered software & developer tools | `Unassessed` | — | — |
| `C10` | Model inference, optimization, quantization & deployment | `Unassessed` | — | — |
| `C11` | Computer vision, speech, audio & multimodal AI | `Unassessed` | — | — |
| `C12` | Reinforcement learning & advanced paradigms | `Unassessed` | — | — |
| `C13` | AI infrastructure, distributed computing & scaling | `Unassessed` | — | — |
| `C14` | AI eval, observability, security, safety & reliability | `Unassessed` | — | — |
| `C15` | Reading papers & translating research to code | `Unassessed` | — | — |

---

## 3. Subphase Status Table (4-Wave Execution Order — 25 Subphases)

Allowed Status: `Diagnostic Pending` · `Do` · `Review` · `Skip (Diagnostic)` · `In Progress` · `Remediation` · `Passed` · `Elective`

| Wave | Subphase | Exec Target | Status | Score (/100) | Prereq Pass | Competency | Date | Notes |
|------|----------|-------------|--------|--------------|-------------|------------|------|-------|
| `W1` | `S0.1` | `Local-Tiny` + `Colab-CPU` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D1` pending; `uv` + `colab-mcp` installed; no local PyTorch venv |
| `W1` | `S1.1` | `Local-Tiny` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D2` pending |
| `W1` | `S1.2` | `Local-Tiny` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D2` pending |
| `W1` | `S1.3` | `Local-Tiny` / `Colab-CPU` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D3` pending |
| `W1` | `S1.4` | `Local-Tiny` / `Colab-CPU` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D3` pending |
| `W1` | `S2.1` | `Colab-CPU` / `Colab-T4` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D4` pending |
| `W1` | `S3.3` | `Local-Tiny` / `Colab-CPU` | `Do` | — | — | `Unassessed` | — | NLP Core |
| `W1` | `S3.5` | `Colab-CPU` / `Colab-T4` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D5` pending |
| `W1` | `S3.7` | `Colab-CPU` | `Do` | — | — | `Unassessed` | — | RL Basics (PPO/GRPO) |
| `W1` | `S4.1` | `Colab-T4` (tiny) | `Diagnostic Pending` | — | — | `Unassessed` | — | `D5` pending |
| `W2` | `S4.2` | `OpenRouter-:free` + `Colab-CPU` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D5` pending |
| `W2` | `S5.1a` | `OpenRouter-:free` + `Local-Tiny` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D6` pending |
| `W2` | `S5.2` | `OpenRouter-:free` + `Colab-CPU` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D6` pending |
| `W2` | `S5.3` | `OpenRouter-:free` + `Colab-CPU` | `Do` | — | — | `Unassessed` | — | Autonomous Systems |
| `W2` | `S5.4` | `OpenRouter-:free` + `Colab-CPU` | `Do` | — | — | `Unassessed` | — | Multi-Agent & Swarms |
| `W2` | `S6.2` | `OpenRouter-:free` + `Colab-CPU` | `Do` | — | — | `Unassessed` | — | Ethics, Safety & Alignment |
| `W2` | `S6.1` | `Colab-T4` + Offline Manuals | `Diagnostic Pending` | — | — | `Unassessed` | — | `D6` pending |
| `W3` | `S3.1` | `Colab-T4` → `Kaggle-T4x2` | `Do` | — | — | `Unassessed` | — | Vision Foundations |
| `W3` | `S3.2` | `Colab-T4` → `Kaggle-T4x2` | `Do` | — | — | `Unassessed` | — | Vision Gen |
| `W3` | `S3.6` | `Colab-T4` → `Kaggle-T4x2` | `Do` | — | — | `Unassessed` | — | GenAI / Diffusion / Flows |
| `W3` | `S3.4` | `Colab-T4` + `AI-Studio` | `Diagnostic Pending` | — | — | `Unassessed` | — | `D6` pending |
| `W3` | `S4.3` | `Colab-T4` + `AI-Studio` | `Do` | — | — | `Unassessed` | — | Multimodal AI Synthesis |
| `W4` | `S7.1` | `Colab-T4` + `Kaggle-T4x2` + `:free` | `Do` | — | — | `Unassessed` | — | Tier A: 9 build-from-scratch sequences (~102 h) |
| `W4` | `S7.2` | `Colab-T4` / `Kaggle-T4x2` / `:free` | `Elective` | — | — | `Unassessed` | — | Tier B: pick 2 flagships (~55–65 h); Tier C: 15 backlog |
| `EL` | `S5.1b` | `Local-Tiny` / `Colab-CPU` | `Elective` | — | — | `Unassessed` | — | Reverse Engineering breadth sub-track |

---

## 4. Colab Tier & CCU Tracker (Compute Budget)

- **Active Tier:** **`Free Tier`** (`$0/mo`, `0 CCUs`, CPU / TPU v5e / dynamic T4, no background execution)
- **Monthly CCU Allotment:** `0` *(upgrade options: AI Plus ~50 · PAYG $9.99/100 · Pro/AI Pro 200 · Pro+/AI Ultra 600–2,000; unused monthly CCUs expire in **90 days**)*
- **CCUs Used to Date:** `0`
- **CCUs Remaining:** `0`
- **Notebook Root (Portable, Account-Agnostic):** `my-ai-journey/notebooks/{wave1,wave2,wave3,wave4}/` (GitHub `python-only`; heavy files gitignored)
- **Anti-Abuse Policy:** Never rotate multiple free Google accounts to evade Colab limits. Fallback → **Kaggle `T4 x2` (30 hr/wk)** → **Wave 1–2 CPU/API** → **Local RTX 5070 (last resort)**.

| Date | Wave / Subphase | Platform / Runtime | Notebook Path | Est. CCUs | Actual CCUs | Remaining CCUs | Notes |
|------|-----------------|--------------------|---------------|-----------|-------------|----------------|-------|
| 2026-12-30 | Init | Colab Free (`colab-mcp`) | `my-ai-journey/notebooks/TEMPLATE.ipynb` | 0 | 0 | 0 | Configured `uv 0.14.0` + `colab-mcp` |

---

## 5. API Credit & Spend Tracker (Hybrid Resource Strategy)

- **OpenRouter Starting Balance:** **`$10.00`** *(unlocks **1,000 RPD** on `:free` models vs 50 RPD!)*
- **OpenRouter Spent to Date:** **`$0.00`**
- **OpenRouter Remaining Estimate:** **`$10.00`**
- **Google AI Studio Free Tier:** Qualitative tracking (no credit burn).
- **Mandatory Rule:** Log estimated tokens & USD cost *before* approving any paid API call.

| Date | Wave / Subphase | Platform | Model | Est. Tokens (In/Out) | Est. Cost ($) | Actual Cost ($) | Remaining ($) | Educational Justification |
|------|-----------------|----------|-------|----------------------|---------------|-----------------|---------------|---------------------------|
| 2026-12-24 | Init | OpenRouter | — | — | 0.00 | 0.00 | 10.00 | Initial verified credit balance |

---

## 6. Assessment Log (100-Point Rubric)

| Date | Gate / Cluster | Concept (/25) | Math (/15) | Impl (/25) | Problem-Solving (/20) | Explain (/15) | Total (/100) | Prereq Pass | Outcome | Weak Areas |
|------|----------------|---------------|------------|------------|-----------------------|---------------|--------------|-------------|---------|------------|

---

## 7. Knowledge Dependency & Failure Trace Log

| Date | Struggling Subphase / Topic | Root Prerequisite Subphase | Gap Identified | Remediation Action | Retest Result |
|------|-----------------------------|----------------------------|----------------|--------------------|---------------|

---

## 8. Practical Assignments, Notebooks, Drills & Research Memos (Blank-Slate Only)

| Date | Wave / Subphase | Type (Guided / Indep / Eng / Research) | Repo Path / Notebook | Runtime | Status | Notes |
|------|-----------------|----------------------------------------|----------------------|---------|--------|-------|

---

## 9. Spaced Revision Queue

| Topic | Source Subphase | Due Date | Recall Prompt / Drill | Result |
|-------|-----------------|----------|-----------------------|--------|

---

## 10. Environment & Disk Hygiene Log

| Date | Free Disk (/home) | Compute Primary | Local Python / `uv` | Local PyTorch Venv | Ollama Local Weights | Notes |
|------|-------------------|-----------------|---------------------|--------------------|----------------------|-------|
| 2026-12-24 | 136.6 GiB / 248.0 GiB | Local RTX 5070 planned | Python `3.14.10`, `uv` missing | Pending (12 GiB) | 0 GiB (`kimi-k2.7-code:cloud`) | Initial baseline |
| 2026-12-30 | ~136.5 GiB / 248.0 GiB | **Colab-First (`colab-mcp`)** | Python `3.14.10`, **`uv 0.14.0`** | **0 GiB (skipped by design)** | 0 GiB (cloud-only) | Switched to Colab-First; RTX 5070 = last resort |

---

## 11. Curriculum Change Log (Rule 11 — No Silent Changes)

| Date | (1) What Changed | (2) Why | (3) Affected Prerequisites | (4) Milestone Impact |
|------|------------------|---------|----------------------------|----------------------|
| 2026-12-24 | Initialized 7-stage / 25-subphase governance harness on `python-only` branch; Phase 19 split into Tier A (`20–87`, ~102 h) + Tier B (2 flagships, ~55–65 h) + Tier C (15 backlog) | Fast-track multidisciplinary breadth ("as fast as possible"), blank-slate rule, Hybrid Resource Strategy ($10 OpenRouter), consolidated ledger | None (initial baseline) | Drops raw estimate from ~1,177 h to ~707–717 h before diagnostic skip/review acceleration |
| 2026-12-30 | Switched to **Colab-First (`colab-mcp` + `uv 0.14.0`)**, skipped 12 GiB local PyTorch `cu128` venv, created portable GitHub-tracked `my-ai-journey/notebooks/{wave1..wave4}/` (heavy files gitignored; zero Drive lock-in), reordered Phases 00–18 into **Resource-Aware 4-Wave Sequence**, added Colab Tier/CCU Tracker & compliant fallback ladder | Keep Fedora laptop free/cool for other work, avoid local disk bloat, support portable account-agnostic notebooks across legitimate accounts/platforms, eliminate GPU blockers across Waves 1–2, batch GPU modalities cleanly in Wave 3 | `S0.1` drops local `cu128` venv; `S4.3` Multimodal now follows batched Wave 3 modalities (`S3.1`, `S3.2`, `S3.6`, `S3.4`) | Raw fast-track hours unchanged (~707–717 h); saves ~12 GiB local disk; Waves 1–2 (~418 h) need zero heavy GPU |
