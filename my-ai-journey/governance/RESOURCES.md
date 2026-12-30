# Resource-Aware Learning Matrix & Verified External Library

> **Last verified:** `2026-12-30` (re-verify free-tier quotas, CCUs & model rosters in `STATE G`).
>
> **Strategy:** **Colab-First (`colab-mcp`), Free-Resource-First, API-Assisted, Laptop-Light.**
> Paid credits (~\$10.00 OpenRouter) and paid Colab CCUs are never required for foundational mastery and are never spent without a pre-run estimate logged in `my-ai-journey/governance/PROGRESS_LEDGER.md`.

---

## 1. Four-Tier Compute Classification

| Tier | Description | Where Used |
|------|-------------|------------|
| **Category 1a — Instant Local-Tiny** | Pure Python stdlib / NumPy scripts (`<1 s`, `<500 MB RAM`, zero extra downloads) on Fedora. No local PyTorch venv (`0 GiB`!). | `S0.1`, `S1.1`–`S1.4`, tiny `S3.3`/`S5.1a` checks |
| **Category 1b — Colab-First CPU** | Google Colab CPU runtime via `colab-mcp` + portable git-tracked `my-ai-journey/notebooks/waveN/*.ipynb` (keeps laptop idle & cool). | `S2.1`, `S3.3`, `S3.5`, `S3.7`, `S4.2`, `S5.2`–`S5.4`, `S6.2` |
| **Category 2 — Free External APIs & Docs** | Free courses/books/docs, **OpenRouter `:free` (1,000 RPD w/ \$10 credit)**, **Google AI Studio free tier**. | Wave 2 LLM/RAG/MCP/agent/safety + Wave 3 multimodal APIs |
| **Category 3 — Free Cloud GPUs** | **Google Colab Free T4** (primary via `colab-mcp`) → Fallback: **Kaggle `T4 x2` (30 hr/wk)** → Upgrade optional: Pro / AI Pro / Ultra CCUs. | Wave 1 tiny GPT, Wave 2 `S6.1` serving lab, Wave 3 batched modalities, Wave 4 |
| **Category 4 — Resource-Intensive Experiments** | Multi-GPU, >16–24 GB VRAM, large corpora, or high-concurrency serving clusters. Mandatory 8-field cards + small Colab/sim equivalents below. | Large pretraining, DDP/FSDP/ZeRO, >3B full FT, TensorRT-LLM, video-LM |

---

## 2. Verified Platform & Quota Snapshot (`2026-12-30`)

| Platform | Verified Tier / Hardware | Quotas & Restrictions | Role in Strategy |
|----------|--------------------------|-----------------------|------------------|
| **Google Colab (`colab-mcp`)** — https://colab.research.google.com/ | **Free Tier *(ACTIVE)***: CPU, TPU v5e, or dynamic **T4 (~15–16 GB VRAM)** | Up to 12 h max; ~60–90 min idle timeout; **no background exec**; dynamic cooldowns (12–24+ h); **no multi-account free-tier evasion, proxies, or public hosting**. | **PRIMARY ML/DL/GPU runtime** (via [COLAB_MCP_RUNBOOK.md](COLAB_MCP_RUNBOOK.md)). |
| **Colab Upgrade Paths *(Optional)*** | **AI Plus** (~50 CCUs) · **PAYG** (\$9.99 / 100 CCUs) · **Pro / AI Pro** (200 CCUs/mo, L4/A100) · **Pro+ / AI Ultra** (600–2,000 CCUs/mo, 24 h background exec, H100/G4/A100) | Dynamic CCU burn rates; separate Colab + AI plan CCUs pool; unused monthly CCUs expire after **90 days**; no guaranteed GPU reservation. | Optional 1-line ledger flip if you ever subscribe; never required. |
| **Kaggle Notebooks** — https://www.kaggle.com/code | **Dual NVIDIA T4 (`GPU T4 x2`, 2×16 GB VRAM)** *(P100 retired)* | ~**30 hr/week**, resets Saturday **00:00 UTC**, max **12 h** session, **60 min** idle. Requires one-time **SMS verification** *(verify Nepal `+977`)*. | **TIER 2 compliant free GPU fallback** + real 2-GPU DDP/FSDP testbed! |
| **OpenRouter (`:free` & `openrouter/free`)** — https://openrouter.ai/ | Free-tier hosted models (`:free`) + auto-router | **20 RPM**, **1,000 RPD** unlocked by your **~\$10 lifetime credit** (vs 50 RPD for \$0). Failed requests count; roster fluctuates. Paid models require pre-run token + cost estimate. | **PRIMARY general-purpose API** (Wave 2 & Wave 4). |
| **Google AI Studio (Gemini API)** — https://aistudio.google.com/ | Free tier, no credit card | Flash/Flash-Lite class free; Pro-class usually paid. Live RPM/TPM/RPD per GCP project fluctuate—check AI Studio dashboard. | **PRIMARY multimodal/audio/video Gemini API** (Wave 3). |
| **Lightning AI Studios** — https://lightning.ai/ | 1 free CPU Studio (4 vCPU, 16 GB RAM) + one-time starter credits | CPU restarts every **4 h**; starter GPU credits (~5 no card; up to 30 w/ card) are **one-time**, NOT recurring monthly. | Emergency backup only. |
| **Local Fedora Laptop** | i9-14900HX, 31 GiB RAM, 136.6 GiB free, **RTX 5070 8 GB (`sm_120`, driver `620.70.06`)**, Python `3.14.10`, `uv 0.14.0` | **NO local PyTorch `cu128` venv** (saves ~12 GiB). **NO local Ollama weight pulls** by default. | Instant `<1s` stdlib/NumPy scripts + `colab-mcp` bridge; GPU = **last resort only**. |

---

## 3. Verified Free External Learning Resources (Mapped to Waves `W1`–`W4`)

Every entry verified live on `2026-12-24`. No paid courses recommended where an equivalent free resource exists.

| Wave / Subphase | Resource & Direct URL | What It Teaches | Chapters / Units | Difficulty | Cost / Access | Why It Fits |
|-----------------|----------------------|-----------------|------------------|------------|---------------|-------------|
| `W1` (`S0.1`–`S2.1`) | **PyTorch Tutorials** — https://pytorch.org/tutorials/ | Tensors, autograd, `nn.Module`, data loaders, AMP, profiling | Beginner → Recipes → Intermediate | Beginner–Int | **Free**, open web | Official Colab PyTorch runtime reference |
| `W1` (`S1.1`–`S1.2`) | **MIT 18.06 Linear Algebra (Spring 2010)** — https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/ | Vector spaces, eigenvalues, SVD, positive definiteness, projections | Full syllabus / selected lectures | Undergrad | **Free**, open OCW | Geometric refresh for math-degree foundations |
| `W1` (`S1.1`–`S1.2`) | **MIT 18.06SC Linear Algebra (Self-Study)** — https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/ | Independent-study version with recitations & problem sets | Units I–III | Undergrad | **Free**, open OCW | Targeted remediation in `STATE E` |
| `W1` (`S1.3`–`S1.4`) | **Google Machine Learning Crash Course** — https://developers.google.com/machine-learning/crash-course | Practical ML intuition, loss, regularization, generalization, metrics | Core modules | Beginner–Int | **Free**, open web | Fast engineering framing alongside `phases/02-ml-fundamentals` |
| `W1` (`S1.3`–`S2.1`) | **Stanford CS229: Machine Learning** — https://cs229.stanford.edu/ · Handouts: https://cs229.stanford.edu/materials.html | GLMs, SVMs, kernels, learning theory, EM | Standalone PDF lecture notes | Grad | **Free**, open PDFs | Rigorous math companion matching your math degree |
| `W1`–`W3` (`S2.1`+) | **Dive into Deep Learning (`d2l.ai`)** — https://d2l.ai · Repo: https://github.com/d2l-ai/d2l-en | Interactive math + PyTorch deep learning book from scratch | Ch. 2–15 | Int–Adv | **Free**, open book | Best single textbook uniting equations + Colab PyTorch |
| `W1`–`W3` | **fast.ai Practical Deep Learning** — https://course.fast.ai/ | Top-down applied DL intuition, transfer learning, training debugging | Part 1 (selected) | Beginner–Int | **Free**, open web + YT | Practical counterweight to theory-first courses |
| `W1`–`W3` | **MIT 6.S191 Intro to Deep Learning** — https://introtodeeplearning.com · Repo: https://github.com/MITDeepLearning/introtodeeplearning | Fast overview of NNs, CV, sequences, generative models, RL, LLMs | Lectures + Colab labs | Beginner–Int | **Free**, open + GitHub | Ready-made Colab-friendly video overview |
| `W1` (`S3.3`, `S3.5`) | **Stanford CS224n: NLP with Deep Learning** — https://web.stanford.edu/class/cs224n/ | Word vectors, RNNs, attention, transformers, pretraining, alignment | Slides + PDF notes + YT | Int–Adv | **Free**, open web | Canonical NLP + transformer math/architecture companion |
| `W1` (`S3.7`) | **Sutton & Barto — RL: An Introduction (2nd ed.)** — http://incompleteideas.net/book/the-book-2nd.html | MDPs, DP, MC, TD, function approximation, policy gradients | Ch. 1–13 (selected) | Int–Adv | **Free** author draft PDF | Gold-standard RL theory matching math-grad background |
| `W1` (`S3.7`) | **OpenAI Spinning Up in Deep RL** — https://spinningup.openai.com/ · Repo: https://github.com/openai/spinningup | Practical deep RL derivations (VPG, TRPO, PPO, DDPG, TD3, SAC) | Key Papers + Algos + Essays | Int–Adv | **Free**, open web + GitHub | Crisp bridge to `phases/09-reinforcement-learning` |
| `W1`–`W2` (`S4.1`–`S4.2`) | **Hugging Face Learn Hub** — https://huggingface.co/learn · **LLM Course:** https://huggingface.co/huggingface-course | Tokenizers, transformers, fine-tuning, PEFT/LoRA, open-weight ecosystems | Core chapters | Beginner–Int | **Free**, open | Direct Colab companion to `phases/10-llms-from-scratch` and `phases/11-llm-engineering` |
| `W1`–`W2` (`S4.1`, `S6.1`) | **Stanford CS336: Language Modeling from Scratch** — https://cs336.stanford.edu/ · Lectures: https://github.com/stanford-cs336/lectures · A1: https://github.com/stanford-cs336/assignment1-basics | Tokenization, transformer impl, FLOP/memory accounting, systems, scaling | Lectures + `assignment1-basics` | Adv | **Free**, open GitHub + YT | Premier research-to-systems LLM course |
| `W2` (`S5.1a`–`S5.2`) | **Hugging Face AI Agents Course** — https://huggingface.co/learn/agents-course/unit0/welcome | Agent loops, tool calling, `smolagents`, LlamaIndex, LangGraph | Units 0–4 | Int | **Free**, open | Optional cross-check alongside `phases/13-tools-and-protocols` and `phases/14-agent-engineering` |
| `W2` (`S5.2`, `S6.2`) | **Hugging Face Training Agents Course** — https://huggingface.co/learn/training-agents-course/unit0/welcome | Post-training LLMs (SFT, alignment, RL) for reliable agent behavior | Units 0+ | Int–Adv | **Free**, open | Bridges `S4.1` post-training with `S5.2` agents |
| `W2` (`S6.1`) | **MIT 6.5940: EfficientML** — https://efficientml.ai · Portal: https://live.efficientml.ai | Quantization, pruning, NAS, KV/LLM acceleration, diffusion efficiency | Selected lectures (`@MITHANLab`) | Int–Adv | **Free**, open web + YT | Directly feeds `phases/17-infrastructure-and-production` |
| `W3` (`S3.1`–`S3.2`) | **Stanford CS231n: DL for Computer Vision** — https://cs231n.stanford.edu/ | Convolutions, CNN backprop, detection, segmentation, ViT, CLIP, diffusion | Module notes + Stanford Online YT | Int–Adv | **Free**, open web | Canonical vision reference matching `phases/04-computer-vision` |
| `W3` (`S3.6`) | **Hugging Face Diffusion Models Course** — https://huggingface.co/learn/diffusion-course/unit0/1 | DDPM theory, `diffusers` from scratch, fine-tuning, conditioning | Units 0–4 | Int | **Free**, open | Pairs with `phases/08-generative-ai` + Colab T4 fine-tuning |
| `W3` (`S3.4`) | **Hugging Face Audio Course** — https://huggingface.co/learn/audio-course/chapter0/introduction | Spectrograms, audio transformers, ASR/Whisper, TTS, speech-to-speech | Chapters 0–7 | Int | **Free**, open | Direct Colab companion to `phases/06-speech-and-audio` |

*Individual arXiv papers will be verified and appended per subphase during `STATE B` / `STATE C` Research assignments — never fabricated in advance.*

---

## 4. Category 4 — Resource-Intensive Experiment Cards (8 Mandatory Fields, Colab-First!)

Every heavy experiment defaults to **Colab Free T4** → **Kaggle `T4 x2`** → **theory/sim** (optional Pro/AI Ultra L4/A100 if ever subscribed). Paid pricing is marked *"verify live pricing before spending."*

### Card 4.1 — Large-Scale LLM Pretraining (`S4.1` / `phases/10-llms-from-scratch`, `S7.1` / `phases/19-capstone-projects/42-large-corpus-downloader`..`49-lm-eval-harness`)
- **Educational purpose:** Data pipelines, Chinchilla scaling, training dynamics, loss spikes, checkpointing, token throughput.
- **Why single free T4 fails:** 1B–7B full pretraining needs tens–hundreds of GB VRAM + multi-TB corpora.
- **Minimum hardware (full):** 4–8× A100/H100 80 GB + fast object storage.
- **Estimated VRAM:** ~16 bytes/param mixed-precision AdamW + activations (7B ≈ 112+ GB).
- **Alternative implementation:** Train **5M–30M param** mini-GPT on TinyShakespeare / small Wiki slice on **Colab Free T4**.
- **Free route:** Colab Free T4 (or **Kaggle `T4 x2`** for 50M–124M run); study published open-weight training logs.
- **Paid cost estimate:** Unverified — verify live CCU / cloud rates; **not required**.
- **Smaller Colab experiment:** `phases/10-llms-from-scratch/04-pre-training-mini-gpt` + `phases/19-capstone-projects/30-bpe-tokenizer-from-scratch`..`36-training-loop-eval` on Colab T4; compute FLOP/VRAM analytically via CS336 formulas.

### Card 4.2 — Distributed Training: DDP, FSDP, ZeRO & Pipeline Parallel (`S7.1` / `phases/19-capstone-projects/48-distributed-fsdp-ddp`, `phases/19-capstone-projects/76-collective-ops-from-scratch`..`81-end-to-end-distributed-train`)
- **Educational purpose:** Collective ops (`all-reduce`, `reduce-scatter`, `all-gather`), ZeRO-1/2/3 sharding, pipeline bubble math.
- **Why single Colab T4 fails:** One GPU cannot measure real inter-GPU NCCL communication overlap.
- **Minimum hardware (full):** 2–8 NVLink/PCIe GPUs (multi-node for IB).
- **Estimated VRAM:** ≥2×16 GB for meaningful sharded 3B–7B demo.
- **Alternative implementation:** Pure-Python collective/ZeRO simulators + `torch.distributed` `gloo` CPU multi-process on Colab CPU.
- **Free route:** **Kaggle `T4 x2`** (2 real GPUs!) for a genuine 2-rank NCCL DDP/FSDP run.
- **Paid cost estimate:** Unverified — not required.
- **Smaller Colab experiment:** Complete `76–81` simulators on Colab CPU, then 1 short 2-GPU smoke test on Kaggle `T4 x2`.

### Card 4.3 — Full Fine-Tuning >3B Models & Scale RLHF/GRPO (`S4.1` / `phases/10-llms-from-scratch`, `S7.2` / `phases/19-capstone-projects/07-end-to-end-fine-tuning-pipeline`)
- **Educational purpose:** Contrast full FT vs LoRA/QLoRA, DPO vs PPO/GRPO memory footprints, KL penalties, reward hacking.
- **Why single free T4 fails:** 7B full FT >112 GB; multi-model RLHF exceeds 16 GB VRAM.
- **Minimum hardware (full):** 1–4× 24–80 GB GPUs.
- **Estimated VRAM:** 7B QLoRA (4-bit) ≈ 6–10 GB; 7B LoRA bf16 ≈ 18–24 GB; 7B full FT ≈ 112+ GB.
- **Alternative implementation:** **4-bit QLoRA on 1B–3B/7B models on Colab Free T4 (16 GB)** + pure-PyTorch DPO/GRPO on tiny 10M–50M GPT.
- **Free route:** Colab Free T4 / Kaggle `T4 x2`. (Optional upgrade: Colab Pro L4 24 GB / A100 40 GB.)
- **Paid cost estimate:** Unverified — not required.
- **Smaller Colab experiment:** `practice/lora-forward`, `practice/dpo-loss`, `practice/grpo-advantages` + 1B–3B QLoRA notebook saved to `my-ai-journey/notebooks/wave1/` or `wave4/`.

### Card 4.4 — Production Serving Engines (`vLLM`, `SGLang`, `TensorRT-LLM`, `LMCache`) (`S6.1` / `phases/17-infrastructure-and-production/04-vllm-serving-internals`, `06-sglang-radixattention`, `07-tensorrt-llm-blackwell`, `18-vllm-production-stack-lmcache` + `manuals/vllm-101`, `manuals/sglang-101`)
- **Educational purpose:** PagedAttention, continuous batching, RadixAttention, disaggregated prefill/decode, KV locality, TTFT/TPOT/goodput.
- **Why single free T4 fails:** `TensorRT-LLM` Blackwell clusters and high-concurrency saturation tests need ≥24–80 GB VRAM.
- **Minimum hardware (full):** 1× L4 (24 GB) or A100/H100 (80 GB).
- **Estimated VRAM:** 7B–8B FP16 ≈ 16 GB weights + KV cache (24+ GB); 4-bit 3B–7B ≈ 4–6 GB.
- **Alternative implementation:** Offline capture kits inside `manuals/vllm-101` & `manuals/sglang-101` (zero GPU!) + `practice/kv-cache-append`, `practice/speculative-decoding-acceptance`, `practice/lab-sglang-l4-serving`.
- **Free route:** **Colab Free T4 (16 GB)** for a tiny 1B–3B quantized serving/VRAM/TTFT benchmark (zero local Ollama disk hit!).
- **Paid cost estimate:** Unverified — optional Colab Pro L4 if you ever want real L4 throughput curves.
- **Smaller Colab experiment:** Benchmark Q4 vs FP16 TTFT/TPOT/VRAM on a 1B–3B open model inside `my-ai-journey/notebooks/wave2/s6-1-serving-quant-lab.ipynb` on Colab T4.

### Card 4.5 — Large Diffusion / SDXL / Million-Token Video-Language (`S3.2` / `phases/04-computer-vision/11-stable-diffusion`, `S4.3` / `phases/12-multimodal-ai/17-video-language-temporal-grounding`, `phases/12-multimodal-ai/18-long-video-million-token`, `S7.2` / `phases/19-capstone-projects/12-video-understanding-pipeline`)
- **Educational purpose:** Latent diffusion conditioning, DiT/rectified flow, dynamic-FPS video tokenization, long-context temporal grounding.
- **Why single free T4 fails:** SDXL/video training & million-token video encoding exceed 16 GB VRAM & session limits.
- **Minimum hardware (full):** 24–80 GB VRAM + fast SSD.
- **Estimated VRAM:** Tiny DDPM < 1 GB; SD 1.5 fp16 inference ~4–6 GB; SDXL/video training 24–80+ GB.
- **Alternative implementation:** Train tiny **28×28 / 32×32 DDPM or Rectified Flow** on **Colab Free T4** (<5 min!) + `practice/ddpm-forward-noising`, `practice/rectified-flow-loss`.
- **Free route:** Colab Free T4 / Kaggle `T4 x2` for tiny SD 1.5 inference or LoRA demo; **Google AI Studio free tier** (Gemini Flash) for video/multimodal understanding API labs.
- **Paid cost estimate:** Unverified — not required.
- **Smaller Colab experiment:** Tiny patch + cross-attention VLM (`phases/19-capstone-projects/58-vision-encoder-patches`..`63-multimodal-eval`) on Colab T4.

### Card 4.6 — Large-Scale Speech/Audio & Streaming Speech-to-Speech (`S3.4` / `phases/06-speech-and-audio/05-whisper-architecture-finetuning`, `phases/06-speech-and-audio/15-streaming-speech-to-speech-moshi-hibiki`, `S7.2` / `phases/19-capstone-projects/03-realtime-voice-assistant`)
- **Educational purpose:** Mel-spectrograms, Whisper encoder-decoder ASR, neural audio codecs, VAD/turn-taking, streaming latency budgets.
- **Why single free T4 fails:** Fine-tuning Whisper Large or training Moshi-class speech-to-speech needs multi-GPU VRAM + hundreds of GB of audio corpora.
- **Minimum hardware (full):** 1–8× A100/H100.
- **Estimated VRAM:** Whisper `tiny`/`base`/`small` fit easily on **Colab Free T4 (16 GB)**; `large` FT needs 24–80 GB.
- **Alternative implementation:** Run Whisper `tiny`/`base`/`small` + pure-Python spectrogram/VAD/turn-taking labs on **Colab Free T4** + **Google AI Studio free tier** for multimodal audio comparisons.
- **Free route:** Colab Free T4 / Kaggle `T4 x2` for Whisper `small` LoRA FT on a tiny sample subset.
- **Paid cost estimate:** Unverified — not required.
- **Smaller Colab experiment:** Complete `phases/06-speech-and-audio` Python demos in `my-ai-journey/notebooks/wave3/` with short sample waveforms (do not commit audio files!).
