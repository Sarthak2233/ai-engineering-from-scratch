# Personal AI Learning Governance System Harness — Implementation Plan

## Goal Description

Design and install a durable, repo-native **Personal AI Learning Governance System Harness** inside `ai-engineering-from-scratch` (on the `python-only` branch) that governs a multidisciplinary journey across all 20 phases (542 lessons), 51 `practice/` drills, guided `projects/`, 8 `manuals/`, 4 `certifications/` tracks, `interviews/`, and 13 `learning-paths/` overlays—without conflicting with `upstream/main` when running `./sync-upstream.sh`.

The harness operationalizes all 15 sections of your master instructions: Role, Long-Term Objectives (15 capabilities), Learner Profile & Hardware/Financial Constraints, Curriculum Architecture & Dependencies, 4-Tier Resource Governance, Verified Accessible Resources, 10-Step Teaching Progression, 4-Tier Practical Work, 100-Point Assessment Gates & 5 Competency Levels, Persistent Learning Records & Spaced Revision, 12 Governing Rules, 7-State Interaction Protocol (A–G), and the 8-Step Initialization Procedure (starting with **Step 1: Diagnostic Baseline**, *not* lessons).

> [!IMPORTANT]
> **Key Real-World Findings From Inspecting This Machine & Repo**
> - **GPU:** `NVIDIA GeForce RTX 5070 Laptop GPU` — **8,151 MiB VRAM** (7,728 MiB free), Compute Capability **12.0 (`sm_120`, Blackwell)**, Driver **620.70.06**. Needs **CUDA 12.8+ (`cu128`)** and **PyTorch ≥ 2.7.0** wheels; older `cu124`/PyTorch builds fail with `sm_120` kernel errors.
> - **Python Version Risk:** System Python is **3.14.10** (missing `torch`, `transformers`, `datasets`, `h5py`, `safetensors`). Official stable `cu128` PyTorch wheels natively support **Python 3.12**; Python 3.14 often requires nightly/source builds. The harness will prescribe an isolated **Python 3.12** venv (e.g., via `uv` or `python3.12`) for ML/DL phases.
> - **Disk Reality (Stricter Than Total SSD):** Root & `/home` share a **249 GiB** Linux partition with **137 GiB free** (not the full 1 TB SSD). Disk hygiene caps are mandatory for PyTorch/CUDA wheels, HF caches, Docker images, datasets, and Ollama weights (currently only `kimi-k2.7-code:cloud` is listed, 0 local weight bytes used).
> - **RAM:** 31 GiB total (~17 GiB available).
> - **Repo Scale Discrepancy:** `phases/` actually contains **542 lesson directories** (536 with Python code; 6 Phase 0 setup lessons are git/shell/docker/linux/editor). `ROADMAP.md` headers sum to **~1,170 h** (~550 h Phases 0–18 + ~620 h Phase 19), while its stale bottom summary line says `523 lessons | ~1,081 hours`.
> - **Hardware Footprint in `phases/`:** Only **20** of 542 lesson codebases even reference `cuda`/`torch.cuda`/`bitsandbytes`/`vllm`/`deepspeed`/`flash_attn`/`triton`, and only **6** reference provider API keys (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, etc.). The vast majority execute locally in pure Python/NumPy/CPU or small local PyTorch!

---

## User Review Required

> [!IMPORTANT]
> **Approval Gate (Step 1–7 Before Step 8)**
> Per your instructions, **no lessons will begin** and **no repo files will be written** until you approve this plan (including any edits to the subphase structure, resource caps, or tracking file consolidation below).

> [!WARNING]
> **Conflict-Free Tracking File Strategy**
> All governance files will live under a brand-new `governance/` folder (plus updates to your personal `LEARNING.md`). Upstream files (`AGENTS.md`, `ROADMAP.md`, `phases/`, `sync-upstream.sh`) will **not** be edited, so `./sync-upstream.sh` continues to merge cleanly without conflicts.
> Notice also that `MY_PROGRESS.md` currently duplicates Phase 0 status with `LEARNING.md`. I propose retiring `MY_PROGRESS.md` into a pointer stub (or deleting it) so **`governance/PROGRESS_LEDGER.md`** is the single authoritative record for detailed state/assessments/competencies, while **`LEARNING.md`** stays a concise, skill-compatible index read by `.agents/skills/learn`.

> [!NOTE]
> **How It Stays Actively Personalized (Not Just Generic Skills)**
> The repo's 20 skills in `.agents/skills/` (`learn`, `check-understanding`, `build-project`, `interview-prep`, `learn-mcp`, `learn-agent-skills`, `learn-reverse-engineering`, etc.) are generic content engines—they don't know about your RTX 5070, \$10 OpenRouter credit, 100-pt rubric, blank-slate rule, math grad baseline, or fast-track pace.
> To make **every future session actively personalized**, this plan installs a **local workspace rule** at `.agents/rules/learning-governance.md` (untracked locally, so zero conflict with `./sync-upstream.sh` and upstream `AGENTS.md` stays untouched). It overrides generic skill defaults by instructing the AI to read `governance/GOVERNANCE.md` + `governance/PROGRESS_LEDGER.md` first and enforce your exact State A–G loop, Hybrid Resource Strategy, API credit tracking, blank-slate policy, and 100-pt advancement gates.

---

## Locked Design Decisions (From Your Review)

All open questions are now resolved:

| # | Decision | Locked Setting |
|---|----------|----------------|
| 1 | **Single source of truth** | Consolidate `MY_PROGRESS.md` into a pointer stub → **`governance/PROGRESS_LEDGER.md`** (with `LEARNING.md` kept synced for `.agents/skills/learn`). |
| 2 | **Diagnostic-first (Step 1)** | Immediately launch the 6-area Diagnostic Baseline (`STATE D`, no answers leaked) once the harness files are built and verified. |
| 3 | **Blank-slate learning** | **No references to your existing personal/work projects.** Every exercise, lab, and capstone starts cleanly from a blank state in this repo. |
| 4 | **Fast-track pace & Phase 19 scope** | Pace = **As fast as possible** (no artificial 10 h/week cap; diagnostic-accelerated). Phase 19 is split into **Tier A** (all 9 build-from-scratch sequences, 68 lessons = **~102 h**), **Tier B** (pick **2** flagship capstones = **~55–65 h**), and **Tier C** (remaining 15 flagships = **~460–470 h**, marked `Elective / Backlog`). Total raw time drops from **~1,177 h → ~707–717 h** (and drops further once the Diagnostic Baseline marks mastered prerequisites `Skip` or `Review`). |
| 5 | **Hybrid AI Resource Strategy** | **Free-Resource-First, API-Assisted, Local-When-Practical** with **12 mandatory rules**, **\$10.00 OpenRouter credit balance** (tracked per phase; also unlocks **1,000 RPD** on `:free` models!), Google AI Studio free tier, Kaggle/Colab free GPUs, and local Ollama strictly as an educational lab (never forced when slow). |

---

## Proposed Changes

All new files go under `governance/` (untracked by upstream, zero merge conflicts on `./sync-upstream.sh`), plus an update to `LEARNING.md`. No upstream curriculum files are modified.

### Component 1: Core Governance Harness & Active Personalization Rule

#### [NEW] [learning-governance.md](file:///home/sarakb/projects/ai-engineering-from-scratch/.agents/rules/learning-governance.md)
Local (untracked, zero upstream conflict) workspace rule so every future conversation automatically enforces your personalized governance harness—overriding generic `.agents/skills/` defaults with your profile, blank-slate rule, Hybrid AI Resource Strategy, \$10 OpenRouter credit gate, State A–G protocol, 100-pt rubric, prerequisite veto, and fast-track pacing.

#### [NEW] [GOVERNANCE.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/GOVERNANCE.md)
Master operating constitution encoding:
- **Learner Profile & Constraints** (exact verified specs: RTX 5070 8 GB `sm_120`, 31 GiB RAM, 137 GiB free disk, Fedora, Python 3.14.10 → isolated Python 3.12 ML venv, Ollama, **~\$10 OpenRouter credits**, Nepal free-first constraints, **blank-slate rule — no existing projects referenced**, **fast-track pace — as fast as possible**).
- **12 Hybrid AI Resource Strategy Rules** (verbatim): Free-Resource-First, API-Assisted, Local-When-Practical — never force slow local inference; OpenRouter primary general-purpose API; prefer verified free models/tiers; Google AI Studio for Gemini/multimodal; Kaggle/Colab for GPU training; Ollama strictly for local-inference/quantization/VRAM/serving labs; reserve paid credits for high-value experiments; **estimate tokens & cost before every paid API call (never silently spend)**; small datasets/models first; theory-first low-cost alternative before GPU experiments; track API spend per phase; paid resources never block foundational progress.
- **15 Long-Term Capability Targets** (IDs `C01`–`C15`) mapped to phases/subphases so every lesson connects to a durable capability.
- **12 Mandatory Governing Rules** (`R01`–`R12`), including exact enforcement checks (e.g., `R01` prerequisite veto, `R04` cost/VRAM gate, `R06` no advancement below 75/100 or failed prerequisite, `R08` diagnostic-driven skip/review).
- **7-State Interaction Protocol (States A–G)** with explicit entry criteria, allowed actions, forbidden actions (e.g., no answers revealed in State D; no silent phase jumps in State B; out-of-curriculum Q&A preserves position), and a Mermaid state diagram:

![Interaction Protocol State Machine (States A–G)](../governance/figures/state-machine.svg)

- **10-Step Teaching Progression** checklist (Intuition → Formal Definition → Internal Mechanics → Mathematics → Architecture → Implementation → Experimentation → Engineering Relevance → Limitations → Independent Reasoning).
- **4-Tier Practical Work Taxonomy** (`Guided`, `Independent`, `Engineering`, `Research`) with strict anti-spoiling rules (progressive hints only for Independent/Engineering/Research tasks).
- **100-Point Assessment Rubric & Advancement Gates**:
  - Conceptual mastery: `25`
  - Mathematical & theoretical understanding: `15`
  - Practical implementation: `25`
  - Independent problem-solving: `20`
  - Technical explanation & reasoning: `15`
  - Gates: `<60` revisit foundations · `60–74` targeted remediation · `75–84` advance after addressing critical gaps · `85–100` strong mastery. **Prerequisite Veto:** high score cannot bypass a failed essential prerequisite.
  - 5 Competency Levels: `Exposure`, `Familiarity`, `Working Knowledge`, `Engineering Proficiency`, `Advanced Mastery`.
- **Disk & Compute Hygiene Policy** (137 GiB free disk budget):
  - Suggested soft budget: Python 3.12 ML venv (`cu128`) ≤ 12 GiB · HF/dataset cache (`HF_HOME`, pruned per stage) ≤ 25 GiB · Docker images (1 active stack at a time, prune unused) ≤ 15 GiB · Local Ollama quantized models (e.g., 3B–8B Q4 only, max 1–2 pulled at a time) ≤ 12 GiB · Checkpoints/artifacts ≤ 10 GiB · OS/headroom reserve ≥ 60 GiB.
- **Session Protocol** (how to invoke each state cleanly in chat, plus how to sync upstream safely with `./sync-upstream.sh` and re-run `governance/audit_harness.py`).

---

### Component 2: Curriculum Architecture, Dependencies & Subphases

#### [NEW] [CURRICULUM_ARCHITECTURE.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/CURRICULUM_ARCHITECTURE.md)
Maps **all 20 phases (542 lessons)** into **7 Stages / 23 Subphases** with exact repo paths, prerequisites, `practice/` drills (all 51 drills mapped), `projects/` labs, `manuals/`, `certifications/`, `interviews/` cards, and `learning-paths/` overlays—plus a clear **dependency analysis** explaining *why* every phase sits in its exact position:

| Stage | Subphase | Repo Phase(s) & Lesson Range | Est. Hrs | Resource Tier | Core Capabilities |
|-------|----------|-------------------------------|----------|---------------|-------------------|
| **S0: Environment & Foundations** | `S0.1` Dev, Linux, Docker, Python 3.12 (`cu128`), Debugging | Phase 00 (`01`–`13`, 13 lessons) | ~16 h | Cat 1 (Cat 2 API key intro) | `C09`, `C10`, `C13` |
| **S1: Math & Classical ML** | `S1.1` Linear Algebra, Calculus, Autodiff, Norms, Linear Systems, SVD | Phase 01 (`01`–`05`, `10`–`12`, `14`, `17`) | ~11 h | Cat 1 | `C01` |
| | `S1.2` Probability, Bayes, Stats, Sampling, Info Theory, Optimization, Spectral & Graphs | Phase 01 (`06`–`09`, `13`, `15`–`16`, `18`–`22`) | ~12 h | Cat 1 | `C01`, `C12` |
| | `S1.3` Classical ML Algorithms & Evaluation | Phase 02 (`01`–`18`, classical) | ~20 h | Cat 1 | `C02`, `C05`, `C14` |
| | `S1.4` ML System Design, Monitoring, Drift & Feature Stores | Phase 02 (`19`–`21`, prod ML) | ~6 h | Cat 1 | `C13`, `C14` |
| **S2: Deep Learning Core** | `S2.1` Neurons, Backprop, Losses, Optimizers, Regularization & PyTorch (`sm_120`) | Phase 03 (`01`–`13`, 13 lessons) | ~15 h | Cat 1 (CPU + 8GB GPU) | `C03`, `C05` |
| **S3: Modalities & Core Architectures** | `S3.1` Computer Vision Foundations → Detection/Segmentation | Phase 04 (CNNs → ViT/edge) | ~18 h | Cat 1 / Cat 3 | `C03`, `C11` |
| | `S3.2` Vision Generation & Capstone | Phase 04 (GANs/Diffusion/SD/capstone) | ~9 h | Cat 1 (tiny) / Cat 3 (SD) | `C06`, `C11` |
| | `S3.3` Classical → Neural NLP & Seq2Seq/Attention | Phase 05 (`01`–`29`) | ~30 h | Cat 1 | `C03`, `C04`, `C11` |
| | `S3.4` Speech, Audio & ASR/TTS Pipelines | Phase 06 (`01`–`17`) | ~18 h | Cat 1 / Cat 3 (Whisper FT) | `C11` |
| | `S3.5` Transformers Deep Dive (from scratch) | Phase 07 (`01`–`16`) | ~14 h | Cat 1 | `C04`, `C15` |
| | `S3.6` Generative AI (VAEs, Flows, Diffusion, AR) | Phase 08 (`01`–`15`) | ~14 h | Cat 1 / Cat 3 | `C06`, `C15` |
| | `S3.7` Reinforcement Learning (MDPs → PPO/GRPO) | Phase 09 (`01`–`12`) | ~13 h | Cat 1 (small envs) | `C12`, `C15` |
| **S4: LLMs & Multimodal** | `S4.1` LLMs from Scratch (Tokenizers → Mini-GPT → Alignment → Inference) | Phase 10 (`01`–`24`) | ~26 h | Cat 1 (tiny) / Cat 3–4 (scale) | `C04`, `C05`, `C10`, `C15` |
| | `S4.2` Applied LLM Engineering (Prompting, Structured Out, RAG, Evals, Guardrails) | Phase 11 (`01`–`17`) | ~19 h | Cat 1–2 (Ollama / free API) | `C07`, `C09`, `C14` |
| | `S4.3` Multimodal AI (ViT, CLIP, Q-Former, LLaVA, Unified & Video) | Phase 12 (`01`–`25`) | ~65 h | Cat 1 (theory/tiny) / Cat 3–4 | `C04`, `C11`, `C15` |
| **S5: Protocols, Agents & Multi-Agent** | `S5.1` Tool Contracts, MCP, A2A & Protocols (+ `learn-mcp` / `learn-agent-skills` alignment) | Phase 13 (`01`–`45`) | ~76 h | Cat 1–2 | `C08`, `C09` |
| | `S5.2` Agent Engineering (Loops, Memory, Planning, Harnesses, Failure Analysis) | Phase 14 (`01`–`54`) | ~55 h | Cat 1–2 | `C08`, `C09`, `C14` |
| | `S5.3` Autonomous Systems | Phase 15 (`01`–`22`) | ~20 h | Cat 1–2 | `C08`, `C12`, `C14` |
| | `S5.4` Multi-Agent Systems & Swarms | Phase 16 (`01`–`25`) | ~28 h | Cat 1–2 | `C08`, `C13` |
| **S6: Production, Serving & Safety** | `S6.1` Inference, Serving (vLLM/SGLang/TensorRT), Quantization, Caching, SRE & FinOps | Phase 17 (`01`–`29`) + `vllm-101` / `sglang-101` | ~34 h | Cat 1 (theory/sim) / Cat 3–4 (Blackwell/vLLM) | `C10`, `C13`, `C14` |
| | `S6.2` Ethics, Safety, Alignment, Red-Teaming & Governance | Phase 18 (`01`–`30`) | ~31 h | Cat 1–2 | `C14`, `C15` |
| **S7: Capstones & Research** | `S7.1` **Tier A — All 9 Build-From-Scratch Sequences** (`20–29` Harness 15 h, `30–41` GPT/SFT/DPO 18 h, `42–49` Pretrain/FSDP sim 12 h, `50–57` Research Agent 12 h, `58–63` VLM 9 h, `64–69` RAG 9 h, `70–75` Evals 9 h, `76–81` Distributed sim 9 h, `82–87` Safety 9 h) | Phase 19 (`20`–`87`, 68 lessons) | **~102 h** *(verified from `ROADMAP.md`)* | Cat 1 (small/sim) / Cat 3–4 (full scale) | `C04`–`C15` |
| | `S7.2` **Tier B — Pick 2 Flagship Systems Capstones** (e.g. `14` Speculative Decoding 30 h + `11` Observability/Eval 25 h, or `01` Coding Agent 35 h / `07` Fine-Tuning 35 h) · **Tier C — Remaining 15 Flagships** (`Elective / Backlog`, ~460–470 h) | Phase 19 (`01`–`17`, 17 projects) | **~55–65 h** *(Tier B; 525 h full catalog)* | Cat 1–4 | `C07`–`C15` |

*(Exact per-lesson assignments will be computed from `phases/` and `ROADMAP.md` when generating `CURRICULUM_ARCHITECTURE.md` so every single one of the 542 lesson folders is placed in exactly one subphase.)*

Includes a **Mermaid Dependency DAG** showing the prerequisite spine:

![Curriculum Dependency Architecture (S0 to S7)](../governance/figures/curriculum-dag.svg)

---

### Component 3: Resource-Aware Governance & Verified External Library

#### [NEW] [RESOURCES.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/RESOURCES.md)
1. **Verified 2026 Compute Tier Table** (verified via web search on `2026-12-24`):
   - **Cat 1 — Local:** Fedora + i9-14900HX + 31 GiB RAM + RTX 5070 8 GB (`sm_120`, driver `620.70.06`, PyTorch ≥ 2.7 `cu128` in Python 3.12 venv) + Ollama (`kimi-k2.7-code:cloud` currently; small local Q4 models optional within 12 GiB budget).
   - **Cat 2 — Free External APIs & Platforms (Hybrid Strategy Primary):**
     - **OpenRouter (`:free` models & `openrouter/free`) — PRIMARY general-purpose API:** https://openrouter.ai/ — 20 RPM, **1,000 RPD unlocked with your ~\$10 lifetime credit** (vs 50 RPD for \$0 accounts)! Failed requests count; free roster fluctuates—verify live model list before each experiment. Paid OpenRouter models are reserved strictly for experiments needing stronger reasoning, reliable tool calling, longer context, multimodal, or speed—**always estimate tokens & cost before calling**.
     - **Google AI Studio (Gemini API free tier) — PRIMARY multimodal/Gemini API:** https://aistudio.google.com/ — Flash/Flash-Lite class models free without credit card; RPM/TPM/RPD enforced per GCP project (live limits fluctuate; check AI Studio Rate Limit dashboard). Pro-class generally requires billing.
     - **Official repo Python code & offline mocks** (zero API cost for 536/542 lessons!).
   - **Cat 3 — Limited Free Cloud GPUs:**
     - **Kaggle Notebooks:** 30 hr/week **Dual NVIDIA T4 (`T4 x2`, 2×16 GB VRAM)**; P100 retired; resets Saturday 00:00 UTC; max 12 h session / 60 min idle; **requires SMS phone verification** (check Nepal `+977` delivery).
     - **Google Colab Free:** Dynamic **NVIDIA T4 (~15–16 GB VRAM)**; no fixed published weekly quota; max up to 12 h; cooldowns after heavy continuous use; no background execution; anti-abuse rules apply.
     - **Lightning AI Studios:** 1 free CPU Studio (4 vCPU, 16 GB RAM, restart every 4 h) + **one-time** starter GPU credits (5 without card; up to 30 with card), *not* recurring monthly GPU hours.
   - **Cat 4 — Resource-Intensive Experiments (Mandatory 8-Field Cards):**
     Full structured cards covering: *educational purpose, why local 8 GB fails, minimum hardware, estimated VRAM, alternative implementation, free route, paid cost note (marked "verify live pricing before spending — never assumed"), and smaller local experiment preserving the learning objective* for:
     1. Large-scale LLM pretraining (`Phase 10`, `Phase 19/42–49`)
     2. Distributed training DDP/FSDP/ZeRO/Pipeline Parallel (`Phase 19/48`, `76–81`)
     3. Full fine-tuning >3B models & RLHF/GRPO at scale (`Phase 10`, `Phase 19/07`, `40`)
     4. Production serving engines (`vLLM`, `SGLang`, `TensorRT-LLM` multi-GPU/LMCache in `Phase 17/04, 07, 18` + `manuals/vllm-101`, `sglang-101`)
     5. Large Diffusion / Stable Diffusion XL / video-language million-token training (`Phase 04/11`, `Phase 12/17–18`, `Phase 19/12`)
     6. Whisper / Speech-to-Speech fine-tuning at scale (`Phase 06`, `Phase 19/03`)
2. **Verified Free External Resource Catalog (Mapped to Stages S0–S7)** — every entry includes: *Direct URL, What it teaches, Chapters/Units, Difficulty, Cost (Free/Paid), Access Restrictions, Why it fits*:
   - `MIT 18.06` / `18.06SC` Linear Algebra (Gilbert Strang) — https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/ & https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/
   - `Stanford CS229` Machine Learning — https://cs229.stanford.edu/ & https://cs229.stanford.edu/materials.html
   - `Google ML Crash Course` — https://developers.google.com/machine-learning/crash-course
   - `Dive into Deep Learning` (`d2l.ai`) — https://d2l.ai & https://github.com/d2l-ai/d2l-en
   - `fast.ai` Practical Deep Learning — https://course.fast.ai/
   - `PyTorch Tutorials` — https://pytorch.org/tutorials/
   - `MIT 6.S191` Intro to Deep Learning — https://introtodeeplearning.com & https://github.com/MITDeepLearning/introtodeeplearning
   - `Stanford CS231n` Computer Vision — https://cs231n.stanford.edu/
   - `Stanford CS224n` NLP with Deep Learning — https://web.stanford.edu/class/cs224n/
   - `Hugging Face Learn Hub` — https://huggingface.co/learn
     - LLM Course: https://huggingface.co/huggingface-course
     - AI Agents Course: https://huggingface.co/learn/agents-course/unit0/welcome
     - Training Agents Course: https://huggingface.co/learn/training-agents-course/unit0/welcome
     - Deep RL Course: https://huggingface.co/learn/deep-rl-course/unit0/introduction
     - Audio Course: https://huggingface.co/learn/audio-course/chapter0/introduction
     - Diffusion Models Course: https://huggingface.co/learn/diffusion-course/unit0/1
   - `Sutton & Barto` *RL: An Introduction* (2nd ed. draft) — http://incompleteideas.net/book/the-book-2nd.html
   - `OpenAI Spinning Up in Deep RL` — https://spinningup.openai.com/ & https://github.com/openai/spinningup
   - `Stanford CS336` Language Modeling from Scratch — https://cs336.stanford.edu/ & https://github.com/stanford-cs336/lectures & https://github.com/stanford-cs336/assignment1-basics
   - `MIT 6.5940` EfficientML — https://efficientml.ai & https://live.efficientml.ai
   - *(Note: Direct paper links like arXiv will be verified and appended per module when entering State B, never fabricated in advance.)*

---

### Component 4: Milestones, Assessment Gates & Diagnostic Baseline

#### [NEW] [MILESTONES_AND_ASSESSMENTS.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/MILESTONES_AND_ASSESSMENTS.md)
Defines for **every subphase (`S0.1`–`S7.2`)**:
- **Entry Prerequisites** (traceable to earlier subphase IDs; enforces Prerequisite Veto).
- **Required Conceptual + Mathematical Mastery** checklist.
- **Required Practical Work** broken down by type:
  - *Guided:* lesson `code/` runs + repo `quiz.json` (6 Qs).
  - *Independent:* specific `practice/` drills (all 51 mapped across subphases, e.g., `mlp-backprop`, `adam-step`, `scaled-dot-product-attention`, `rope`, `kv-cache-append`, `flash-attention-online-softmax`, `lora-forward`, `dpo-loss`, `grpo-advantages`, `bm25`, `reciprocal-rank-fusion`, `tool-call-parser`, etc.) completed without viewing solutions first.
  - *Engineering:* 1 targeted `projects/` build or Phase 19 sequence per stage (e.g., `doc-qa-with-citations`, `tiny-coding-agent`, `llm-gateway-with-fallbacks`, `rag-freshness-pipeline`, `retrieval-evaluation-lab`, `prompt-regression-tester`), mapped to `learning-paths/` `portfolioProof` checklists.
  - *Research:* paper reading + small-scale reproduction memo (tied to `practice/` `papers-to-code` collection + arXiv papers verified at State B).
- **Formal 100-Point Gate** (exact 25/15/25/20/15 breakdown for that subphase).
- **Spaced Revision Trigger** (cumulative recall prompts scheduled at +7 days, +30 days, and +90 days / next dependent stage!).

#### [NEW] [DIAGNOSTIC_BASELINE.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/DIAGNOSTIC_BASELINE.md)
Step 1 **question-only** diagnostic protocol (zero answers stored anywhere in the file, enforcing Section 13!):
- Covers 6 prerequisite clusters matched to your stated background:
  1. `D1` Dev Tooling, Linux, Git, Docker & Python (`S0.1`)
  2. `D2` Math Foundations — Linear Algebra, Calculus, Probability, Optimization (`S1.1`–`S1.2`)
  3. `D3` Classical ML & Statistics (`S1.3`–`S1.4`)
  4. `D4` Deep Learning & PyTorch Mechanics (`S2.1`)
  5. `D5` Transformers, LLMs, RAG & Evaluation (`S3.5`, `S4.1`–`S4.2`)
  6. `D6` Agents, Voice/Audio, Protocols & Backend Production (`S3.4`, `S5.1`–`S5.4`, `S6.1`)
- Defines scoring rule for assigning each subphase `Skip (diagnostic passed ≥85%)` / `Review (60–84%)` / `Do (<60% or never implemented from scratch)`. Note: `Skip` only applies to subphases where conceptual + math + implementation evidence are all demonstrated—framework familiarity alone never skips underlying math/internals (Rule 9)!

---

### Component 5: Persistent Learning Record & Skill Integration

#### [NEW] [PROGRESS_LEDGER.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/PROGRESS_LEDGER.md)
Structured, append-only-friendly tracking ledger containing:
- **Current Cursor:** State (`A — CURRICULUM DESIGN`), Stage, Subphase, Module, Next Expected Activity.
- **15-Capability Competency Matrix (`C01`–`C15`)**: initialized to `Unassessed` (never inflated from self-report!).
- **Subphase Status Table (`S0.1`–`S7.2`)**: `Diagnostic / Do / Review / Skip / In Progress / Passed`, Score (`/100`), Competency Level, Date.
- **Knowledge Dependency & Failure Trace Log** (maps any future struggle back to the root prerequisite subphase).
- **Assessment Log** (25/15/25/20/15 score breakdowns, prerequisite pass/fail, weak areas).
- **Practical Assignments & Projects Log** (blank-slate only — *no* external/existing project references).
- **API Credit & Spend Tracker** (starts at **\$10.00 OpenRouter remaining**; columns: `Date | Phase/Subphase | Platform | Model | Est. Tokens | Est. Cost ($) | Actual Cost ($) | Remaining ($) | Educational Justification`). Always logs an estimate *before* any paid call.
- **Spaced Revision Queue** (`Topic | Source Subphase | Due Date | Recall Prompt | Result`).
- **Environment & Disk Hygiene Log** (baseline captured `2026-12-24`: 137 GiB free, Python 3.14.10 system, Python 3.12 `cu128` pending in `S0.1`, Ollama cloud-only, ~\$10.00 OpenRouter credits).
- **Curriculum Change Log** (Rule 11 4-part template: *What / Why / Affected Prerequisites / Milestone Impact*).

#### [MODIFY] [LEARNING.md](file:///home/sarakb/projects/ai-engineering-from-scratch/LEARNING.md)
Keep exact sections required by `.agents/skills/start-learning` and `learn` (`## Mission`, `## Placement`, `## Path`, `## Progress log`, `## Review queue`), update Pace to **`As fast as possible (diagnostic-accelerated)`**, Placement to **`Diagnostic pending (State A -> D)`**, add Hybrid Resource Strategy summary + links to `governance/` (`GOVERNANCE.md`, `CURRICULUM_ARCHITECTURE.md`, `RESOURCES.md`, `MILESTONES_AND_ASSESSMENTS.md`, `PROGRESS_LEDGER.md`, `DIAGNOSTIC_BASELINE.md`), and note the fast-track Phase 19 Tier A/B/C split (`~707–717 h` raw before diagnostic skip/review savings).

#### [MODIFY] [MY_PROGRESS.md](file:///home/sarakb/projects/ai-engineering-from-scratch/MY_PROGRESS.md)
Consolidated into a short redirect stub pointing to `governance/PROGRESS_LEDGER.md` (single source of truth) and `LEARNING.md` (skill index).

---

### Component 6: Automated Harness Validator

#### [NEW] [audit_harness.py](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/audit_harness.py)
Stdlib-only Python verifier (`python3 governance/audit_harness.py`) that checks:
1. Every repo path referenced inside `governance/*.md` (`phases/...`, `practice/...`, `projects/...`, `manuals/...`, `certifications/...`, `learning-paths/...`) actually exists on disk.
2. Every single one of the **542** lesson folders under `phases/` is mapped in `governance/CURRICULUM_ARCHITECTURE.md` (zero orphan lessons!).
3. Zero `.ts`, `.jl`, or `.rs` files exist under `phases/` (`python-only` invariant!).
4. Every external URL in `governance/RESOURCES.md` includes *Difficulty*, *Cost*, and *Access* metadata, and `RESOURCES.md` carries a `Last verified:` date.
5. `governance/DIAGNOSTIC_BASELINE.md` contains no leaked answer keys.
6. `LEARNING.md` preserves the exact headings required by `learn` (`## Mission`, `## Placement`, `## Path`, `## Progress log`, `## Review queue`), `.agents/rules/learning-governance.md` exists, and `governance/PROGRESS_LEDGER.md` includes the OpenRouter API Credit & Spend Tracker.
7. Prints live **Environment Snapshot** (free disk GiB on `/home`, RTX 5070 VRAM/driver, active Python version, whether Python 3.12 `cu128` venv exists yet).

---

## Verification Plan

### Automated Tests
After creating the `governance/` harness files and updating `LEARNING.md`, run:
```bash
python3 governance/audit_harness.py
```
Expected result: `0` broken paths, `542/542` lessons mapped, `0` non-Python files in `phases/`, valid `LEARNING.md` headings, valid `RESOURCES.md` metadata, clean live hardware snapshot.

Also verify upstream sync safety (read-only check):
```bash
git status --short && grep -n "git add" sync-upstream.sh
```
Confirm `sync-upstream.sh` only stages `phases/` and never touches `governance/` or `LEARNING.md`, and zero upstream files (`AGENTS.md`, `ROADMAP.md`, `phases/`) were modified.

### Manual Verification
1. Review each generated file in `governance/` to confirm tone, honesty (no inflated competencies), and Nepal/RTX 5070/137 GiB disk realism.
2. Confirm **no lesson has started** and the ledger sits cleanly in `STATE A -> ready for STATE D (DIAGNOSTIC_BASELINE)`.
3. Answer the 6-area diagnostic in the next session to lock in `Skip / Review / Do` statuses before Step 8 (first lesson).
