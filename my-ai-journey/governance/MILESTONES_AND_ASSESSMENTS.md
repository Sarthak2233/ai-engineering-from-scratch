# Subphase Milestones, Practical Work & 100-Point Assessment Gates (4-Wave Order)

> **Blank-Slate Policy:** Every drill, assignment, and project starts cleanly from a blank state inside this repository — no external or prior personal/work projects are referenced.
> **Colab-First & Portable Persistence:** Save reusable notebooks under `my-ai-journey/notebooks/{wave1,wave2,wave3,wave4}/` (GitHub `python-only`; heavy datasets/checkpoints excluded via `my-ai-journey/notebooks/.gitignore`). Zero Drive lock-in; zero 12 GiB local PyTorch venv.
>
> **Universal 100-Point Gate (every subphase):** Conceptual **25** · Math & Theory **15** · Practical Implementation **25** · Independent Problem-Solving **20** · Technical Explanation **15**.
> `<60` revisit foundations (`STATE E`) · `60–74` remediate (`STATE E`) · `75–84` advance after critical gaps · `85–100` strong mastery · **Prerequisite Veto** always applies.

---

## Wave `W1` — Core Spine (`Local-Tiny` + `Colab-CPU` / Tiny `Colab-T4`, ~175 h raw)

### `S0.1` — Dev Environment, `colab-mcp`, Portable Notebooks, Linux & Docker
- **Exec Target:** `Local-Tiny` + `Colab-CPU` · **Notebooks:** `my-ai-journey/notebooks/wave1/` · **Prerequisites:** None.
- **Must know / demonstrate:** Working `uv` + `colab-mcp` browser handshake; portable `my-ai-journey/notebooks/TEMPLATE.ipynb` check (detecting Colab/Kaggle/local, printing Python/PyTorch/GPU/VRAM); Docker layer caching & Linux basics; zero local PyTorch bloat.
- **Practical work:** *Guided:* `phases/00-setup-and-tooling/01-dev-environment`..`13-python-for-ai-engineering` + `quiz.json`. *Independent:* Run `my-ai-journey/notebooks/TEMPLATE.ipynb` on Colab via `colab-mcp` and run `python3 my-ai-journey/governance/audit_harness.py`.
- **Spaced revision:** `+30 d` disk/notebook cleanliness check.

### `S1.1` — Linear Algebra, Calculus, Autodiff, SVD, Norms & Linear Systems
- **Exec Target:** `Local-Tiny` · **Prerequisites:** `S0.1`.
- **Practical work:** *Guided:* `phases/01-math-foundations` (`01`–`05`, `10`–`12`, `14`, `17`). *Independent:* `practice/power-iteration`, `practice/pairwise-distances`. *Research:* Short derivation note linking rank-$k$ SVD to PCA and LoRA.
- **Spaced revision:** `+30 d` SVD/Jacobian recall before `S2.1` & `S4.1`.

### `S1.2` — Probability, Bayes, Stats, Sampling, Info Theory, Optimization, Spectral & Graphs
- **Exec Target:** `Local-Tiny` · **Prerequisites:** `S1.1`.
- **Practical work:** *Guided:* `phases/01-math-foundations` (`06`–`09`, `13`, `15`–`16`, `18`–`22`). *Independent:* Log-sum-exp trick + KL vs cross-entropy + Bayes posterior update from scratch in NumPy.
- **Spaced revision:** `+30 d` KL divergence & log-sum-exp check before `S3.7`, `S4.1`, `S3.6`.

### `S1.3` — Classical ML Algorithms & Evaluation
- **Exec Target:** `Local-Tiny` / `Colab-CPU` · **Notebooks:** `my-ai-journey/notebooks/wave1/` · **Prerequisites:** `S1.1`, `S1.2`.
- **Practical work:** *Guided:* `phases/02-ml-fundamentals` (`01`–`18`). *Independent:* `practice/gradient-descent-linear-regression`, `practice/logistic-regression`, `practice/gini-best-split`, `practice/kmeans-step`, `practice/lab-bias-variance`. *Engineering:* `projects/dataset-split-auditor`.
- **Spaced revision:** `+30 d` bias–variance & imbalance recall before `S4.2`.

### `S1.4` — ML System Design, Monitoring, Drift & Feature Stores
- **Exec Target:** `Local-Tiny` / `Colab-CPU` · **Prerequisites:** `S1.3`.
- **Practical work:** *Guided:* `phases/02-ml-fundamentals` (`19`–`21`). *Engineering:* `projects/dataset-contract-gate`.
- **Spaced revision:** `+60 d` connect during `S6.1`.

### `S2.1` — Deep Learning Core: Backprop, Losses, Optimizers, PyTorch & JAX
- **Exec Target:** `Colab-CPU` / `Colab-T4` · **Notebooks:** `my-ai-journey/notebooks/wave1/` · **Prerequisites:** `S1.1`, `S1.2`, `S1.3`.
- **Practical work:** *Guided:* `phases/03-deep-learning-core`. *Independent:* `practice/mlp-backprop`, `practice/softmax-cross-entropy`, `practice/focal-loss`, `practice/batch-norm`, `practice/layer-norm-rms-norm`, `practice/inverted-dropout`, `practice/sgd-momentum`, `practice/adam-step`, `practice/lab-learning-rate-sweep`, `practice/train-xor-mlp`, `practice/train-sine-regression`, `practice/train-softmax-blobs`, `practice/train-spirals-mlp`. *Engineering:* Debug a broken PyTorch training script live on Colab.
- **Spaced revision:** `+7 d`, `+30 d` AdamW & RMSNorm check inside `S3.5`.

### `S3.3` — NLP Foundations to Advanced
- **Exec Target:** `Local-Tiny` / `Colab-CPU` · **Notebooks:** `my-ai-journey/notebooks/wave1/` · **Prerequisites:** `S2.1`.
- **Practical work:** *Guided:* `phases/05-nlp-foundations-to-advanced`. *Independent:* `practice/bpe-merge-step`, `practice/bm25`, `practice/cosine-top-k`, `practice/reciprocal-rank-fusion`, `practice/train-char-bigram`.
- **Spaced revision:** `+30 d` BM25 + RRF check inside `S4.2`.

### `S3.5` — Transformers Deep Dive (From Scratch)
- **Exec Target:** `Colab-CPU` / `Colab-T4` · **Notebooks:** `my-ai-journey/notebooks/wave1/` · **Prerequisites:** `S2.1`, `S3.3`.
- **Practical work:** *Guided:* `phases/07-transformers-deep-dive`. *Independent:* `practice/scaled-dot-product-attention`, `practice/multi-head-split-merge`, `practice/grouped-query-attention`, `practice/sinusoidal-positional-encoding`, `practice/rope`, `practice/kv-cache-append`, `practice/flash-attention-online-softmax`, `practice/mixture-of-experts-gating`, `practice/speculative-decoding-acceptance`. *Research:* Transformer paper memo (verified in `STATE B`).
- **Spaced revision:** `+7 d`, `+30 d`, `+90 d` attention/KV/RoPE check.

### `S3.7` — Reinforcement Learning (MDPs → PPO/GRPO/RLHF)
- **Exec Target:** `Colab-CPU` · **Notebooks:** `my-ai-journey/notebooks/wave1/` · **Prerequisites:** `S1.2`, `S2.1`.
- **Practical work:** *Guided:* `phases/09-reinforcement-learning`. *Independent:* `practice/discounted-returns`, `practice/q-learning-update`, `practice/generalized-advantage-estimation`, `practice/ppo-clip-loss`, `practice/grpo-advantages`.
- **Spaced revision:** `+30 d` PPO/GRPO check before `S4.1`.

### `S4.1` — LLMs from Scratch (Tokenizers → Mini-GPT → Alignment → Quantization)
- **Exec Target:** `Colab-T4` (tiny; Cards 4.1 & 4.3 for scale) · **Notebooks:** `my-ai-journey/notebooks/wave1/` · **Prerequisites:** `S3.5`, `S3.7`.
- **Practical work:** *Guided:* `phases/10-llms-from-scratch`. *Independent:* `practice/beam-search`, `practice/top-k-top-p-sampling`, `practice/lora-forward`, `practice/dpo-loss`, `practice/int8-quantization`, `practice/lab-sampling-temperature`, `practice/lab-quantization-bits`. *Research:* Modern architecture walkthrough memo (e.g. DeepSeek-V3 or Jamba).
- **Spaced revision:** `+30 d` VRAM math & DPO/GRPO recall inside `S6.1`/`S6.2`.

---

## Wave `W2` — Free-API Systems, Safety & Serving (`OpenRouter :free` + `Colab`, ~243 h raw)

### `S4.2` — Applied LLM Engineering
- **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Notebooks:** `my-ai-journey/notebooks/wave2/` · **Prerequisites:** `S4.1`.
- **Practical work:** *Guided:* `phases/11-llm-engineering`. *Engineering:* Pick 2 of `projects/doc-qa-with-citations`, `projects/json-schema-output-guard`, `projects/retrieval-evaluation-lab`, `projects/prompt-regression-tester` (check `learning-paths/applied-ai-engineer.json` proof).
- **Spaced revision:** `+30 d` retrieval vs generation eval separation check.

### `S5.1a` — Tool Interfaces, MCP, A2A, Agent Skills & OpenTelemetry
- **Exec Target:** `OpenRouter-:free` + `Local-Tiny` · **Notebooks:** `my-ai-journey/notebooks/wave2/` · **Prerequisites:** `S4.2`.
- **Practical work:** *Guided:* `phases/13-tools-and-protocols` (`01`–`31`). *Independent:* `practice/tool-call-parser`. *Engineering:* `projects/tool-call-firewall` (reference `manuals/a2a-101`).
- **Spaced revision:** `+30 d` MCP security / tool-poisoning check inside `S6.2`.

### `S5.2` — Agent Engineering
- **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Notebooks:** `my-ai-journey/notebooks/wave2/` · **Prerequisites:** `S5.1a`.
- **Practical work:** *Guided:* `phases/14-agent-engineering`. *Engineering:* `projects/tiny-coding-agent` and `projects/agent-trace-debugger` (reference `manuals/agent-substrate-101`, `manuals/docker-sandboxes-101`).
- **Spaced revision:** `+30 d` failure-mode taxonomy recall.

### `S5.3` — Autonomous Systems
- **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Prerequisites:** `S5.2`.
- **Practical work:** *Guided:* `phases/15-autonomous-systems`. *Engineering:* `projects/durable-agent-jobs` *or* `projects/sandbox-ladder`.
- **Spaced revision:** `+30 d` carry into `S6.2`.

### `S5.4` — Multi-Agent Systems & Swarms
- **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Prerequisites:** `S5.2`, `S3.7`.
- **Practical work:** *Guided:* `phases/16-multi-agent-and-swarms` (Python ports included!). *Engineering:* `projects/multi-agent-code-review-panel`.
- **Spaced revision:** `+30 d` failure-mode comparison vs single-agent baseline.

### `S6.2` — Ethics, Safety, Alignment, Red-Teaming & Governance
- **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Prerequisites:** `S4.1`, `S5.3`.
- **Practical work:** *Guided:* `phases/18-ethics-safety-alignment`. *Engineering:* `projects/sensitive-text-redaction-gate`. *Research:* Alignment/safety paper memo (verified in `STATE B`).
- **Spaced revision:** `+30 d` oral defense via `interview-prep` safety cards.

### `S6.1` — Inference, Serving, Quantization, Caching, SRE & FinOps
- **Exec Target:** `Colab-T4` + Offline Manuals (Card 4.4; **no local Ollama pull required**) · **Notebooks:** `my-ai-journey/notebooks/wave2/` · **Prerequisites:** `S4.1`, `S4.2`, `S1.4`.
- **Practical work:** *Guided:* `phases/17-infrastructure-and-production` + `manuals/vllm-101`, `manuals/sglang-101`. *Independent:* `practice/lab-sglang-l4-serving` + **Colab T4 Q4 vs FP16 TTFT/TPOT/VRAM benchmark notebook**. *Engineering:* `projects/llm-gateway-with-fallbacks` + `projects/token-counter-and-cost-meter` (or `projects/local-model-eval-harness`).
- **Spaced revision:** `+30 d` goodput & VRAM sizing oral check (`interview-prep`).

---

## Wave `W3` — Batched GPU Modalities & Multimodal (`Colab-T4` → `Kaggle-T4x2`, ~124 h raw)

### `S3.1` — Computer Vision Foundations → Detection, Segmentation, 3D & ViT
- **Exec Target:** `Colab-T4` → `Kaggle-T4x2` · **Notebooks:** `my-ai-journey/notebooks/wave3/` · **Prerequisites:** `S2.1`.
- **Practical work:** *Guided:* `S3.1` lessons in `phases/04-computer-vision`. *Independent:* 2D conv + stride/padding shape check + IoU/NMS in NumPy. *Research:* ResNet or ViT paper memo.
- **Spaced revision:** `+30 d` patch tokens & IoU recall before `S4.3`.

### `S3.2` — Vision Generation & CV Capstone
- **Exec Target:** `Colab-T4` → `Kaggle-T4x2` (Card 4.5) · **Notebooks:** `my-ai-journey/notebooks/wave3/` · **Prerequisites:** `S3.1`.
- **Practical work:** *Guided:* `phases/04-computer-vision` (`09`, `10`, `11`, `16`, `23`, `28`). *Independent:* Tiny 28×28/32×32 denoiser on Colab T4.

### `S3.6` — Generative AI (VAEs, GANs, Diffusion, Flows, AR)
- **Exec Target:** `Colab-T4` → `Kaggle-T4x2` (Card 4.5) · **Notebooks:** `my-ai-journey/notebooks/wave3/` · **Prerequisites:** `S2.1`, `S3.1`.
- **Practical work:** *Guided:* `phases/08-generative-ai`. *Independent:* `practice/ddpm-forward-noising`, `practice/rectified-flow-loss`. *Research:* DDPM vs Rectified Flow vs AR comparison memo.

### `S3.4` — Speech, Audio, Codecs, VAD & Streaming Speech-to-Speech
- **Exec Target:** `Colab-T4` + `AI-Studio` (Card 4.6) · **Notebooks:** `my-ai-journey/notebooks/wave3/` · **Prerequisites:** `S2.1`, `S1.2` (Fourier).
- **Practical work:** *Guided:* `phases/06-speech-and-audio` (short audio clips; do not commit audio files!). *Engineering:* `projects/voice-note-transcriber-pipeline`.

### `S4.3` — Multimodal AI (Synthesis of Vision + Audio + Transformers + LLMs)
- **Exec Target:** `Colab-T4` + `AI-Studio` → `Kaggle-T4x2` (Card 4.5) · **Notebooks:** `my-ai-journey/notebooks/wave3/` · **Prerequisites:** `S3.1`, `S3.4`, `S3.5`, `S4.1`.
- **Practical work:** *Guided:* `phases/12-multimodal-ai`. *Independent:* `practice/clip-contrastive-loss`. *Research:* Connector VLMs (LLaVA) vs early-fusion token models (Chameleon/Janus-Pro) memo.

---

## Wave `W4` — Fast-Track Capstones & Research Synthesis (`~157–167 h raw`)

### `S7.1` — Tier A: All 9 Build-From-Scratch Sequences (`20–87`, 68 lessons, ~102 h)
- **Exec Target:** `Colab-T4` + `Kaggle-T4x2` (`76–81` real 2-GPU DDP test!) + `OpenRouter-:free` · **Notebooks:** `my-ai-journey/notebooks/wave4/`.
- **Required sequences:** `20–29` Harness (15 h) · `30–41` GPT/SFT/DPO (18 h) · `42–49` Pretrain sim (12 h, Card 4.1) · `50–57` Research Agent (12 h) · `58–63` VLM (9 h) · `64–69` Hybrid RAG (9 h) · `70–75` Eval Runner (9 h) · `76–81` Distributed sim (9 h, Card 4.2) · `82–87` Safety Gate (9 h).
- **Final Gate:** Cross-cutting architecture review + `interview-prep` oral mock across `C01`–`C15`.

### `S7.2` — Tier B: Pick 2 Flagship Capstones (~55–65 h) · Tier C: 15 Backlog
- **Prerequisites:** `S7.1` · **Notebooks:** `my-ai-journey/notebooks/wave4/`.
- **Suggested pairs:** `14-speculative-decoding-server` (30 h) + `11-llm-observability-dashboard` (25 h), *or* `01-terminal-native-coding-agent` (35 h) + `07-end-to-end-fine-tuning-pipeline` (35 h).

---

## Elective Breadth Sub-Track (`EL`)

### `S5.1b` — Reverse Engineering & Program Analysis
- **Exec Target:** `Local-Tiny` / `Colab-CPU` · **Prerequisites:** `S0.1` *(never blocks Wave 1–4)*.
- **Scope:** `phases/13-tools-and-protocols` (`32`–`45`) + `manuals/reverse-engineering-101` + `learn-reverse-engineering`.
