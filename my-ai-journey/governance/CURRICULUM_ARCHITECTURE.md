# Curriculum Architecture — Resource-Aware 4-Wave Sequence (542/542 Lessons)

> **Complete, zero-orphan map** of every lesson in `phases/` on the `python-only` branch, reordered for **Colab-First (`colab-mcp`) + Free-API efficiency** while keeping every prerequisite strict.
> **Note on `ROADMAP.md` count mismatch:** `phases/` contains **542 lesson directories** (536 with Python code; 6 Phase 0 setup lessons have shell/Docker/git/editor configs). `ROADMAP.md` phase headers sum to **~1,170 h** (Phase 19 table rows sum to 627 h), whereas its stale bottom summary says `523 lessons | ~1,081 hours`.

---

## 1. Why the 4-Wave Sequence?

1. **Zero GPU blockers in Waves 1–2 (~418 h raw):** Complete Math → ML → DL → NLP → Transformers → RL → LLMs → RAG → Protocols/MCP → Agents → Autonomous/Swarms → Safety → Serving using `Local-Tiny`, `Colab-CPU`, `OpenRouter :free` (1,000 RPD w/ $10 credit), and lightweight Colab T4 checks.
2. **Batched GPU modalities in Wave 3 (~124 h raw):** Vision, Diffusion/Flows, Speech/Audio, and Multimodal AI execute together on **Colab Free T4** (fallback: **Kaggle `T4 x2`**, 30 hr/wk) — avoiding constant quota cooldown thrashing and putting **Multimodal (`S4.3`)** cleanly *after* Vision + Audio + LLMs.
3. **Fast-track synthesis in Wave 4 (~157–167 h raw):** All **9** build-from-scratch sequences (`20–87`, **~102 h**) + **2** chosen flagship capstones (**~55–65 h**). The other 15 flagships (`Tier C`, ~460–470 h) remain cataloged as `Elective / Backlog`.
4. **Portable notebooks:** Every notebook saves to `my-ai-journey/notebooks/{wave1,wave2,wave3,wave4}/` (tracked on GitHub `python-only`, heavy files gitignored; zero Drive lock-in).
5. **Total raw fast-track estimate:** **~707–717 h** *(down from ~1,177 h)* before Diagnostic `D1`–`D6` skip/review acceleration.

---

## 2. Visual 4-Wave Dependency Roadmap

![Resource-Aware 4-Wave Curriculum Architecture](figures/curriculum-dag.svg)

---

## 3. Master Execution Order (4 Waves + Elective = 25 Subphases)

| Wave | ID | Subphase | Lessons | Est. Hrs (Parsed) | Prereqs | Exec Target | Capabilities | Default Mode |
|------|----|----------|---------|-------------------|---------|-------------|--------------|--------------|
| `W1` | `S0.1` | Dev Environment, `colab-mcp`, Portable Notebooks, Linux & Docker | 13 | see `ROADMAP.md` | None | `Local-Tiny` + `Colab-CPU` | `C09`, `C10`, `C13` | Do (Diagnostic `D1`; NO local PyTorch venv) |
| `W1` | `S1.1` | Linear Algebra, Calculus, Autodiff, SVD, Norms & Linear Systems | 10 | see `ROADMAP.md` | `S0.1` | `Local-Tiny` | `C01` | Do (Diagnostic `D2`) |
| `W1` | `S1.2` | Probability, Bayes, Stats, Sampling, Info Theory, Optimization, Spectral & Graphs | 12 | see `ROADMAP.md` | `S1.1` | `Local-Tiny` | `C01`, `C12` | Do (Diagnostic `D2`) |
| `W1` | `S1.3` | Classical ML Algorithms & Evaluation | 18 | see `ROADMAP.md` | `S1.1`, `S1.2` | `Local-Tiny` / `Colab-CPU` | `C02`, `C05`, `C14` | Do (Diagnostic `D3`) |
| `W1` | `S1.4` | ML System Design, Monitoring, Drift & Feature Stores | 3 | see `ROADMAP.md` | `S1.3` | `Local-Tiny` / `Colab-CPU` | `C13`, `C14` | Do (Diagnostic `D3`) |
| `W1` | `S2.1` | Deep Learning Core: Backprop, Losses, Optimizers, PyTorch & JAX | 13 | see `ROADMAP.md` | `S1.1`, `S1.2`, `S1.3` | `Colab-CPU` / `Colab-T4` | `C03`, `C05` | Do (Diagnostic `D4`) |
| `W1` | `S3.3` | NLP Foundations to Advanced (Embeddings, Seq2Seq, Attention, RAG, Evals) | 29 | ~30 h | `S2.1` | `Local-Tiny` / `Colab-CPU` | `C03`, `C04`, `C11` | Do |
| `W1` | `S3.5` | Transformers Deep Dive (From Scratch, MoE, KV/Flash, Scaling Laws) | 16 | ~16 h | `S2.1`, `S3.3` | `Colab-CPU` / `Colab-T4` | `C04`, `C15` | Do (Diagnostic `D5`) |
| `W1` | `S3.7` | Reinforcement Learning (MDP, DP, MC, Q-Learning, DQN, PPO, RLHF, MARL) | 12 | see `ROADMAP.md` | `S1.2`, `S2.1` | `Colab-CPU` | `C12`, `C15` | Do |
| `W1` | `S4.1` | LLMs from Scratch (Tokenizers, Mini-GPT, SFT, DPO, Quantization, Modern Archs) | 24 | ~28 h | `S3.5`, `S3.7` | `Colab-T4` (tiny; Cat 4 deferred) | `C04`, `C05`, `C10`, `C15` | Do (Diagnostic `D5`) |
| `W2` | `S4.2` | Applied LLM Engineering (Prompting, Structured Out, RAG, LoRA, Evals, Guardrails) | 17 | ~19 h | `S4.1` | `OpenRouter-:free` + `Colab-CPU` | `C07`, `C09`, `C14` | Do (Diagnostic `D5`) |
| `W2` | `S5.1a` | Tool Interfaces, MCP, A2A, Agent Skills & OpenTelemetry | 31 | ~43 h | `S4.2` | `OpenRouter-:free` + `Local-Tiny` | `C08`, `C09`, `C14` | Do (Diagnostic `D6`) |
| `W2` | `S5.2` | Agent Engineering (Loops, Memory, Planning, Frameworks, Harnesses & Failure Modes) | 54 | see `ROADMAP.md` | `S5.1a` | `OpenRouter-:free` + `Colab-CPU` | `C08`, `C09`, `C14` | Do (Diagnostic `D6`) |
| `W2` | `S5.3` | Autonomous Systems (Long-Horizon, Self-Improvement, Durable Exec, Governance) | 22 | see `ROADMAP.md` | `S5.2` | `OpenRouter-:free` + `Colab-CPU` | `C08`, `C12`, `C14` | Do |
| `W2` | `S5.4` | Multi-Agent Systems & Swarms (Protocols, Consensus, Debate, MARL, Scaling) | 25 | ~29 h | `S5.2`, `S3.7` | `OpenRouter-:free` + `Colab-CPU` | `C08`, `C13` | Do |
| `W2` | `S6.2` | Ethics, Safety, Alignment, Red-Teaming, Privacy & Governance | 30 | ~31 h | `S4.1`, `S5.3` | `OpenRouter-:free` + `Colab-CPU` | `C14`, `C15` | Do |
| `W2` | `S6.1` | Inference, Serving (vLLM/SGLang/TRT), Quantization, Caching, SRE & FinOps | 29 | see `ROADMAP.md` | `S4.1`, `S4.2`, `S1.4` | `Colab-T4` + Offline Manuals | `C10`, `C13`, `C14` | Do (Diagnostic `D6`) |
| `W3` | `S3.1` | Computer Vision Foundations, Detection, Segmentation, 3D & ViT | 22 | see `ROADMAP.md` | `S2.1` | `Colab-T4` → `Kaggle-T4x2` | `C03`, `C11` | Do |
| `W3` | `S3.2` | Vision Generation (GANs, Diffusion, SD, DiT, World Models) & CV Capstone | 6 | see `ROADMAP.md` | `S3.1` | `Colab-T4` → `Kaggle-T4x2` | `C06`, `C11` | Do |
| `W3` | `S3.6` | Generative AI (VAE, GAN, Diffusion, Flow Matching, VAR, Eval) | 15 | ~16 h | `S2.1`, `S3.1` | `Colab-T4` → `Kaggle-T4x2` | `C06`, `C15` | Do |
| `W3` | `S3.4` | Speech, Audio, Codecs, VAD & Streaming Speech-to-Speech | 17 | ~18 h | `S2.1`, `S1.2` (Fourier) | `Colab-T4` + `AI-Studio` | `C11` | Do (Diagnostic `D6`) |
| `W3` | `S4.3` | Multimodal AI (ViT, CLIP, Q-Former, LLaVA, Unified, Video, Audio-LM, VLA, ColPali) | 25 | ~67 h | `S3.1`, `S3.4`, `S3.5`, `S4.1` | `Colab-T4` + `AI-Studio` → `Kaggle-T4x2` | `C04`, `C11`, `C15` | Do |
| `W4` | `S7.1` | Tier A — All 9 Build-From-Scratch Sequences (`20–87`, ~102 h) | 68 | ~102 h | `S4.1`, `S4.2`, `S4.3`, `S5.2`, `S6.1`, `S6.2` | `Colab-T4` + `Kaggle-T4x2` (`76–81`) + `:free` | `C04`–`C15` | Do (Mandatory Fast-Track Core) |
| `W4` | `S7.2` | Tier B — Pick 2 Flagships (~55–65 h) · Tier C — Other 15 Flagships (Elective/Backlog) | 17 | ~525 h | `S7.1` | `Colab-T4` / `Kaggle-T4x2` / `:free` | `C07`–`C15` | Pick 2 (`Tier B`); rest `Elective` (`Tier C`) |
| `EL` | `S5.1b` | Reverse Engineering & Program Analysis Track (Elective Breadth) | 14 | ~32 h | `S0.1` | `Local-Tiny` / `Colab-CPU` | `C09`, `C14` | Elective (`learn-reverse-engineering`) |

---

## 4. Exact Lesson Mapping (542 / 542 Lessons)

### `W1` · `S0.1` — Dev Environment, `colab-mcp`, Portable Notebooks, Linux & Docker (13 lessons)
- **Prerequisites:** None · **Exec Target:** `Local-Tiny` + `Colab-CPU` · **Capabilities:** `C09`, `C10`, `C13` · **Mode:** Do (Diagnostic `D1`; NO local PyTorch venv)

- `phases/00-setup-and-tooling/01-dev-environment`
- `phases/00-setup-and-tooling/02-git-and-collaboration`
- `phases/00-setup-and-tooling/03-gpu-setup-and-cloud`
- `phases/00-setup-and-tooling/04-apis-and-keys`
- `phases/00-setup-and-tooling/05-jupyter-notebooks`
- `phases/00-setup-and-tooling/06-python-environments`
- `phases/00-setup-and-tooling/07-docker-for-ai`
- `phases/00-setup-and-tooling/08-editor-setup`
- `phases/00-setup-and-tooling/09-data-management`
- `phases/00-setup-and-tooling/10-terminal-and-shell`
- `phases/00-setup-and-tooling/11-linux-for-ai`
- `phases/00-setup-and-tooling/12-debugging-and-profiling`
- `phases/00-setup-and-tooling/13-python-for-ai-engineering`

### `W1` · `S1.1` — Linear Algebra, Calculus, Autodiff, SVD, Norms & Linear Systems (10 lessons)
- **Prerequisites:** `S0.1` · **Exec Target:** `Local-Tiny` · **Capabilities:** `C01` · **Mode:** Do (Diagnostic `D2`)

- `phases/01-math-foundations/01-linear-algebra-intuition`
- `phases/01-math-foundations/02-vectors-matrices-operations`
- `phases/01-math-foundations/03-matrix-transformations`
- `phases/01-math-foundations/04-calculus-for-ml`
- `phases/01-math-foundations/05-chain-rule-and-autodiff`
- `phases/01-math-foundations/10-dimensionality-reduction`
- `phases/01-math-foundations/11-singular-value-decomposition`
- `phases/01-math-foundations/12-tensor-operations`
- `phases/01-math-foundations/14-norms-and-distances`
- `phases/01-math-foundations/17-linear-systems`

### `W1` · `S1.2` — Probability, Bayes, Stats, Sampling, Info Theory, Optimization, Spectral & Graphs (12 lessons)
- **Prerequisites:** `S1.1` · **Exec Target:** `Local-Tiny` · **Capabilities:** `C01`, `C12` · **Mode:** Do (Diagnostic `D2`)

- `phases/01-math-foundations/06-probability-and-distributions`
- `phases/01-math-foundations/07-bayes-theorem`
- `phases/01-math-foundations/08-optimization`
- `phases/01-math-foundations/09-information-theory`
- `phases/01-math-foundations/13-numerical-stability`
- `phases/01-math-foundations/15-statistics-for-ml`
- `phases/01-math-foundations/16-sampling-methods`
- `phases/01-math-foundations/18-convex-optimization`
- `phases/01-math-foundations/19-complex-numbers`
- `phases/01-math-foundations/20-fourier-transform`
- `phases/01-math-foundations/21-graph-theory`
- `phases/01-math-foundations/22-stochastic-processes`

### `W1` · `S1.3` — Classical ML Algorithms & Evaluation (18 lessons)
- **Prerequisites:** `S1.1`, `S1.2` · **Exec Target:** `Local-Tiny` / `Colab-CPU` · **Capabilities:** `C02`, `C05`, `C14` · **Mode:** Do (Diagnostic `D3`)

- `phases/02-ml-fundamentals/01-what-is-machine-learning`
- `phases/02-ml-fundamentals/02-linear-regression`
- `phases/02-ml-fundamentals/03-logistic-regression`
- `phases/02-ml-fundamentals/04-decision-trees`
- `phases/02-ml-fundamentals/05-support-vector-machines`
- `phases/02-ml-fundamentals/06-knn-and-distances`
- `phases/02-ml-fundamentals/07-unsupervised-learning`
- `phases/02-ml-fundamentals/08-feature-engineering`
- `phases/02-ml-fundamentals/09-model-evaluation`
- `phases/02-ml-fundamentals/10-bias-variance`
- `phases/02-ml-fundamentals/11-ensemble-methods`
- `phases/02-ml-fundamentals/12-hyperparameter-tuning`
- `phases/02-ml-fundamentals/13-ml-pipelines`
- `phases/02-ml-fundamentals/14-naive-bayes`
- `phases/02-ml-fundamentals/15-time-series`
- `phases/02-ml-fundamentals/16-anomaly-detection`
- `phases/02-ml-fundamentals/17-imbalanced-data`
- `phases/02-ml-fundamentals/18-feature-selection`

### `W1` · `S1.4` — ML System Design, Monitoring, Drift & Feature Stores (3 lessons)
- **Prerequisites:** `S1.3` · **Exec Target:** `Local-Tiny` / `Colab-CPU` · **Capabilities:** `C13`, `C14` · **Mode:** Do (Diagnostic `D3`)

- `phases/02-ml-fundamentals/19-ml-system-design`
- `phases/02-ml-fundamentals/20-model-monitoring-and-drift`
- `phases/02-ml-fundamentals/21-feature-stores-and-training-serving-skew`

### `W1` · `S2.1` — Deep Learning Core: Backprop, Losses, Optimizers, PyTorch & JAX (13 lessons)
- **Prerequisites:** `S1.1`, `S1.2`, `S1.3` · **Exec Target:** `Colab-CPU` / `Colab-T4` · **Capabilities:** `C03`, `C05` · **Mode:** Do (Diagnostic `D4`)

- `phases/03-deep-learning-core/01-the-perceptron`
- `phases/03-deep-learning-core/02-multi-layer-networks`
- `phases/03-deep-learning-core/03-backpropagation`
- `phases/03-deep-learning-core/04-activation-functions`
- `phases/03-deep-learning-core/05-loss-functions`
- `phases/03-deep-learning-core/06-optimizers`
- `phases/03-deep-learning-core/07-regularization`
- `phases/03-deep-learning-core/08-weight-initialization`
- `phases/03-deep-learning-core/09-learning-rate-schedules`
- `phases/03-deep-learning-core/10-mini-framework`
- `phases/03-deep-learning-core/11-intro-to-pytorch`
- `phases/03-deep-learning-core/12-intro-to-jax`
- `phases/03-deep-learning-core/13-debugging-neural-networks`

### `W1` · `S3.3` — NLP Foundations to Advanced (Embeddings, Seq2Seq, Attention, RAG, Evals) (29 lessons)
- **Prerequisites:** `S2.1` · **Exec Target:** `Local-Tiny` / `Colab-CPU` · **Capabilities:** `C03`, `C04`, `C11` · **Mode:** Do

- `phases/05-nlp-foundations-to-advanced/01-text-processing`
- `phases/05-nlp-foundations-to-advanced/02-bag-of-words-tfidf`
- `phases/05-nlp-foundations-to-advanced/03-word-embeddings-word2vec`
- `phases/05-nlp-foundations-to-advanced/04-glove-fasttext-subword`
- `phases/05-nlp-foundations-to-advanced/05-sentiment-analysis`
- `phases/05-nlp-foundations-to-advanced/06-named-entity-recognition`
- `phases/05-nlp-foundations-to-advanced/07-pos-tagging-parsing`
- `phases/05-nlp-foundations-to-advanced/08-cnns-rnns-for-text`
- `phases/05-nlp-foundations-to-advanced/09-sequence-to-sequence`
- `phases/05-nlp-foundations-to-advanced/10-attention-mechanism`
- `phases/05-nlp-foundations-to-advanced/11-machine-translation`
- `phases/05-nlp-foundations-to-advanced/12-text-summarization`
- `phases/05-nlp-foundations-to-advanced/13-question-answering`
- `phases/05-nlp-foundations-to-advanced/14-information-retrieval-search`
- `phases/05-nlp-foundations-to-advanced/15-topic-modeling`
- `phases/05-nlp-foundations-to-advanced/16-text-generation-pre-transformer`
- `phases/05-nlp-foundations-to-advanced/17-chatbots-rule-to-neural`
- `phases/05-nlp-foundations-to-advanced/18-multilingual-nlp`
- `phases/05-nlp-foundations-to-advanced/19-subword-tokenization`
- `phases/05-nlp-foundations-to-advanced/20-structured-outputs-constrained-decoding`
- `phases/05-nlp-foundations-to-advanced/21-nli-textual-entailment`
- `phases/05-nlp-foundations-to-advanced/22-embedding-models-deep-dive`
- `phases/05-nlp-foundations-to-advanced/23-chunking-strategies-rag`
- `phases/05-nlp-foundations-to-advanced/24-coreference-resolution`
- `phases/05-nlp-foundations-to-advanced/25-entity-linking`
- `phases/05-nlp-foundations-to-advanced/26-relation-extraction-kg`
- `phases/05-nlp-foundations-to-advanced/27-llm-evaluation-frameworks`
- `phases/05-nlp-foundations-to-advanced/28-long-context-evaluation`
- `phases/05-nlp-foundations-to-advanced/29-dialogue-state-tracking`

### `W1` · `S3.5` — Transformers Deep Dive (From Scratch, MoE, KV/Flash, Scaling Laws) (16 lessons)
- **Prerequisites:** `S2.1`, `S3.3` · **Exec Target:** `Colab-CPU` / `Colab-T4` · **Capabilities:** `C04`, `C15` · **Mode:** Do (Diagnostic `D5`)

- `phases/07-transformers-deep-dive/01-why-transformers`
- `phases/07-transformers-deep-dive/02-self-attention-from-scratch`
- `phases/07-transformers-deep-dive/03-multi-head-attention`
- `phases/07-transformers-deep-dive/04-positional-encoding`
- `phases/07-transformers-deep-dive/05-full-transformer`
- `phases/07-transformers-deep-dive/06-bert-masked-language-modeling`
- `phases/07-transformers-deep-dive/07-gpt-causal-language-modeling`
- `phases/07-transformers-deep-dive/08-t5-bart-encoder-decoder`
- `phases/07-transformers-deep-dive/09-vision-transformers`
- `phases/07-transformers-deep-dive/10-audio-transformers-whisper`
- `phases/07-transformers-deep-dive/11-mixture-of-experts`
- `phases/07-transformers-deep-dive/12-kv-cache-flash-attention`
- `phases/07-transformers-deep-dive/13-scaling-laws`
- `phases/07-transformers-deep-dive/14-build-a-transformer-capstone`
- `phases/07-transformers-deep-dive/15-attention-variants`
- `phases/07-transformers-deep-dive/16-speculative-decoding`

### `W1` · `S3.7` — Reinforcement Learning (MDP, DP, MC, Q-Learning, DQN, PPO, RLHF, MARL) (12 lessons)
- **Prerequisites:** `S1.2`, `S2.1` · **Exec Target:** `Colab-CPU` · **Capabilities:** `C12`, `C15` · **Mode:** Do

- `phases/09-reinforcement-learning/01-mdps-states-actions-rewards`
- `phases/09-reinforcement-learning/02-dynamic-programming`
- `phases/09-reinforcement-learning/03-monte-carlo-methods`
- `phases/09-reinforcement-learning/04-q-learning-sarsa`
- `phases/09-reinforcement-learning/05-dqn`
- `phases/09-reinforcement-learning/06-policy-gradients-reinforce`
- `phases/09-reinforcement-learning/07-actor-critic-a2c-a3c`
- `phases/09-reinforcement-learning/08-ppo`
- `phases/09-reinforcement-learning/09-reward-modeling-rlhf`
- `phases/09-reinforcement-learning/10-multi-agent-rl`
- `phases/09-reinforcement-learning/11-sim-to-real-transfer`
- `phases/09-reinforcement-learning/12-rl-for-games`

### `W1` · `S4.1` — LLMs from Scratch (Tokenizers, Mini-GPT, SFT, DPO, Quantization, Modern Archs) (24 lessons)
- **Prerequisites:** `S3.5`, `S3.7` · **Exec Target:** `Colab-T4` (tiny; Cat 4 deferred) · **Capabilities:** `C04`, `C05`, `C10`, `C15` · **Mode:** Do (Diagnostic `D5`)

- `phases/10-llms-from-scratch/01-tokenizers`
- `phases/10-llms-from-scratch/02-building-a-tokenizer`
- `phases/10-llms-from-scratch/03-data-pipelines`
- `phases/10-llms-from-scratch/04-pre-training-mini-gpt`
- `phases/10-llms-from-scratch/05-scaling-distributed`
- `phases/10-llms-from-scratch/06-instruction-tuning-sft`
- `phases/10-llms-from-scratch/07-rlhf`
- `phases/10-llms-from-scratch/08-dpo`
- `phases/10-llms-from-scratch/09-constitutional-ai-self-improvement`
- `phases/10-llms-from-scratch/10-evaluation`
- `phases/10-llms-from-scratch/11-quantization`
- `phases/10-llms-from-scratch/12-inference-optimization`
- `phases/10-llms-from-scratch/13-building-complete-llm-pipeline`
- `phases/10-llms-from-scratch/14-open-models-architecture-walkthroughs`
- `phases/10-llms-from-scratch/15-speculative-decoding-eagle3`
- `phases/10-llms-from-scratch/16-differential-attention-v2`
- `phases/10-llms-from-scratch/17-native-sparse-attention`
- `phases/10-llms-from-scratch/18-multi-token-prediction`
- `phases/10-llms-from-scratch/19-dualpipe-parallelism`
- `phases/10-llms-from-scratch/20-deepseek-v3-walkthrough`
- `phases/10-llms-from-scratch/21-jamba-hybrid-ssm-transformer`
- `phases/10-llms-from-scratch/22-async-hogwild-inference`
- `phases/10-llms-from-scratch/25-speculative-decoding`
- `phases/10-llms-from-scratch/34-gradient-checkpointing`

### `W2` · `S4.2` — Applied LLM Engineering (Prompting, Structured Out, RAG, LoRA, Evals, Guardrails) (17 lessons)
- **Prerequisites:** `S4.1` · **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Capabilities:** `C07`, `C09`, `C14` · **Mode:** Do (Diagnostic `D5`)

- `phases/11-llm-engineering/01-prompt-engineering`
- `phases/11-llm-engineering/02-few-shot-cot`
- `phases/11-llm-engineering/03-structured-outputs`
- `phases/11-llm-engineering/04-embeddings`
- `phases/11-llm-engineering/05-context-engineering`
- `phases/11-llm-engineering/06-rag`
- `phases/11-llm-engineering/07-advanced-rag`
- `phases/11-llm-engineering/08-fine-tuning-lora`
- `phases/11-llm-engineering/09-function-calling`
- `phases/11-llm-engineering/10-evaluation`
- `phases/11-llm-engineering/11-caching-cost`
- `phases/11-llm-engineering/12-guardrails`
- `phases/11-llm-engineering/13-production-app`
- `phases/11-llm-engineering/14-model-context-protocol`
- `phases/11-llm-engineering/15-prompt-caching`
- `phases/11-llm-engineering/16-langgraph-state-machines`
- `phases/11-llm-engineering/17-agent-framework-tradeoffs`

### `W2` · `S5.1a` — Tool Interfaces, MCP, A2A, Agent Skills & OpenTelemetry (31 lessons)
- **Prerequisites:** `S4.2` · **Exec Target:** `OpenRouter-:free` + `Local-Tiny` · **Capabilities:** `C08`, `C09`, `C14` · **Mode:** Do (Diagnostic `D6`)

- `phases/13-tools-and-protocols/01-the-tool-interface`
- `phases/13-tools-and-protocols/02-function-calling-deep-dive`
- `phases/13-tools-and-protocols/03-parallel-and-streaming-tool-calls`
- `phases/13-tools-and-protocols/04-structured-output`
- `phases/13-tools-and-protocols/05-tool-schema-design`
- `phases/13-tools-and-protocols/06-mcp-fundamentals`
- `phases/13-tools-and-protocols/07-building-an-mcp-server`
- `phases/13-tools-and-protocols/08-building-an-mcp-client`
- `phases/13-tools-and-protocols/09-mcp-transports`
- `phases/13-tools-and-protocols/10-mcp-resources-and-prompts`
- `phases/13-tools-and-protocols/11-mcp-sampling`
- `phases/13-tools-and-protocols/12-mcp-roots-and-elicitation`
- `phases/13-tools-and-protocols/13-mcp-async-tasks`
- `phases/13-tools-and-protocols/14-mcp-apps`
- `phases/13-tools-and-protocols/15-mcp-security-tool-poisoning`
- `phases/13-tools-and-protocols/16-mcp-security-oauth-2-1`
- `phases/13-tools-and-protocols/17-mcp-gateways-and-registries`
- `phases/13-tools-and-protocols/18-mcp-auth-production`
- `phases/13-tools-and-protocols/19-a2a-protocol`
- `phases/13-tools-and-protocols/20-opentelemetry-genai`
- `phases/13-tools-and-protocols/21-llm-routing-layer`
- `phases/13-tools-and-protocols/22-skills-and-agent-sdks`
- `phases/13-tools-and-protocols/23-capstone-tool-ecosystem`
- `phases/13-tools-and-protocols/24-skill-discovery-and-progressive-disclosure`
- `phases/13-tools-and-protocols/25-skill-invocation-and-routing`
- `phases/13-tools-and-protocols/26-skill-permissions-sandboxes-and-trust`
- `phases/13-tools-and-protocols/27-skill-evals-packaging-and-portability`
- `phases/13-tools-and-protocols/28-mcp-tool-contracts-and-content`
- `phases/13-tools-and-protocols/29-mcp-reliability-cancellation-and-flow-control`
- `phases/13-tools-and-protocols/30-mcp-registry-supply-chain-and-drift`
- `phases/13-tools-and-protocols/31-mcp-conformance-versioning-and-operations`

### `W2` · `S5.2` — Agent Engineering (Loops, Memory, Planning, Frameworks, Harnesses & Failure Modes) (54 lessons)
- **Prerequisites:** `S5.1a` · **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Capabilities:** `C08`, `C09`, `C14` · **Mode:** Do (Diagnostic `D6`)

- `phases/14-agent-engineering/01-the-agent-loop`
- `phases/14-agent-engineering/02-rewoo-plan-and-execute`
- `phases/14-agent-engineering/03-reflexion-verbal-rl`
- `phases/14-agent-engineering/04-tree-of-thoughts-lats`
- `phases/14-agent-engineering/05-self-refine-and-critic`
- `phases/14-agent-engineering/06-tool-use-and-function-calling`
- `phases/14-agent-engineering/07-memory-virtual-context-memgpt`
- `phases/14-agent-engineering/08-memory-blocks-sleep-time-compute`
- `phases/14-agent-engineering/09-hybrid-memory-mem0`
- `phases/14-agent-engineering/10-skill-libraries-voyager`
- `phases/14-agent-engineering/11-planning-htn-and-evolutionary`
- `phases/14-agent-engineering/12-anthropic-workflow-patterns`
- `phases/14-agent-engineering/13-langgraph-stateful-graphs`
- `phases/14-agent-engineering/14-autogen-actor-model`
- `phases/14-agent-engineering/15-crewai-role-based-crews`
- `phases/14-agent-engineering/16-openai-agents-sdk`
- `phases/14-agent-engineering/17-claude-agent-sdk`
- `phases/14-agent-engineering/18-agno-and-mastra-runtimes`
- `phases/14-agent-engineering/19-benchmarks-swebench-gaia`
- `phases/14-agent-engineering/20-benchmarks-webarena-osworld`
- `phases/14-agent-engineering/21-computer-use-agents`
- `phases/14-agent-engineering/22-voice-agents-pipecat-livekit`
- `phases/14-agent-engineering/23-otel-genai-conventions`
- `phases/14-agent-engineering/24-agent-observability-platforms`
- `phases/14-agent-engineering/25-multi-agent-debate`
- `phases/14-agent-engineering/26-failure-modes-agentic`
- `phases/14-agent-engineering/27-prompt-injection-defense`
- `phases/14-agent-engineering/28-orchestration-patterns`
- `phases/14-agent-engineering/29-production-runtimes`
- `phases/14-agent-engineering/30-eval-driven-agent-development`
- `phases/14-agent-engineering/31-agent-workbench-why-models-fail`
- `phases/14-agent-engineering/32-minimal-agent-workbench`
- `phases/14-agent-engineering/33-instructions-as-executable-constraints`
- `phases/14-agent-engineering/34-repo-memory-and-state`
- `phases/14-agent-engineering/35-initialization-scripts`
- `phases/14-agent-engineering/36-scope-contracts`
- `phases/14-agent-engineering/37-runtime-feedback-loops`
- `phases/14-agent-engineering/38-verification-gates`
- `phases/14-agent-engineering/39-reviewer-agent`
- `phases/14-agent-engineering/40-multi-session-handoff`
- `phases/14-agent-engineering/41-workbench-for-real-repos`
- `phases/14-agent-engineering/42-agent-workbench-capstone`
- `phases/14-agent-engineering/43-frame-the-task-before-code`
- `phases/14-agent-engineering/44-plan-from-evidence`
- `phases/14-agent-engineering/45-delegate-with-isolation`
- `phases/14-agent-engineering/46-turn-feedback-into-system`
- `phases/14-agent-engineering/47-outcomes-before-output`
- `phases/14-agent-engineering/48-discover-the-real-workflow`
- `phases/14-agent-engineering/49-map-assumptions-and-risk`
- `phases/14-agent-engineering/50-choose-the-smallest-testable-slice`
- `phases/14-agent-engineering/51-write-specifications-that-preserve-judgment`
- `phases/14-agent-engineering/52-design-success-metrics`
- `phases/14-agent-engineering/53-prototype-pilot-or-production`
- `phases/14-agent-engineering/54-build-the-feedback-ratchet`

### `W2` · `S5.3` — Autonomous Systems (Long-Horizon, Self-Improvement, Durable Exec, Governance) (22 lessons)
- **Prerequisites:** `S5.2` · **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Capabilities:** `C08`, `C12`, `C14` · **Mode:** Do

- `phases/15-autonomous-systems/01-long-horizon-agents`
- `phases/15-autonomous-systems/02-star-family-reasoning`
- `phases/15-autonomous-systems/03-alphaevolve-evolutionary-coding`
- `phases/15-autonomous-systems/04-darwin-godel-machine`
- `phases/15-autonomous-systems/05-ai-scientist-v2`
- `phases/15-autonomous-systems/06-automated-alignment-research`
- `phases/15-autonomous-systems/07-recursive-self-improvement`
- `phases/15-autonomous-systems/08-bounded-self-improvement`
- `phases/15-autonomous-systems/09-coding-agent-landscape`
- `phases/15-autonomous-systems/10-claude-code-permission-modes`
- `phases/15-autonomous-systems/11-browser-agents`
- `phases/15-autonomous-systems/12-durable-execution`
- `phases/15-autonomous-systems/13-cost-governors`
- `phases/15-autonomous-systems/14-kill-switches-canaries`
- `phases/15-autonomous-systems/15-propose-then-commit`
- `phases/15-autonomous-systems/16-checkpoints-rollback`
- `phases/15-autonomous-systems/17-constitutional-ai`
- `phases/15-autonomous-systems/18-llama-guard`
- `phases/15-autonomous-systems/19-anthropic-rsp`
- `phases/15-autonomous-systems/20-openai-preparedness-deepmind-fsf`
- `phases/15-autonomous-systems/21-metr-external-evaluation`
- `phases/15-autonomous-systems/22-cais-caisi-societal-risk`

### `W2` · `S5.4` — Multi-Agent Systems & Swarms (Protocols, Consensus, Debate, MARL, Scaling) (25 lessons)
- **Prerequisites:** `S5.2`, `S3.7` · **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Capabilities:** `C08`, `C13` · **Mode:** Do

- `phases/16-multi-agent-and-swarms/01-why-multi-agent`
- `phases/16-multi-agent-and-swarms/02-fipa-acl-heritage`
- `phases/16-multi-agent-and-swarms/03-communication-protocols`
- `phases/16-multi-agent-and-swarms/04-primitive-model`
- `phases/16-multi-agent-and-swarms/05-supervisor-orchestrator-pattern`
- `phases/16-multi-agent-and-swarms/06-hierarchical-architecture`
- `phases/16-multi-agent-and-swarms/07-society-of-mind-debate`
- `phases/16-multi-agent-and-swarms/08-role-specialization`
- `phases/16-multi-agent-and-swarms/09-parallel-swarm-networks`
- `phases/16-multi-agent-and-swarms/10-group-chat-speaker-selection`
- `phases/16-multi-agent-and-swarms/11-handoffs-and-routines`
- `phases/16-multi-agent-and-swarms/12-a2a-protocol`
- `phases/16-multi-agent-and-swarms/13-shared-memory-blackboard`
- `phases/16-multi-agent-and-swarms/14-consensus-and-bft`
- `phases/16-multi-agent-and-swarms/15-voting-debate-topology`
- `phases/16-multi-agent-and-swarms/16-negotiation-bargaining`
- `phases/16-multi-agent-and-swarms/17-generative-agents-simulation`
- `phases/16-multi-agent-and-swarms/18-theory-of-mind-coordination`
- `phases/16-multi-agent-and-swarms/19-swarm-optimization-pso-aco`
- `phases/16-multi-agent-and-swarms/20-marl-maddpg-qmix-mappo`
- `phases/16-multi-agent-and-swarms/21-agent-economies`
- `phases/16-multi-agent-and-swarms/22-production-scaling-queues-checkpoints`
- `phases/16-multi-agent-and-swarms/23-failure-modes-mast-groupthink`
- `phases/16-multi-agent-and-swarms/24-evaluation-coordination-benchmarks`
- `phases/16-multi-agent-and-swarms/25-case-studies-2026-sota`

### `W2` · `S6.2` — Ethics, Safety, Alignment, Red-Teaming, Privacy & Governance (30 lessons)
- **Prerequisites:** `S4.1`, `S5.3` · **Exec Target:** `OpenRouter-:free` + `Colab-CPU` · **Capabilities:** `C14`, `C15` · **Mode:** Do

- `phases/18-ethics-safety-alignment/01-instruction-following-alignment-signal`
- `phases/18-ethics-safety-alignment/02-reward-hacking-goodhart`
- `phases/18-ethics-safety-alignment/03-direct-preference-optimization-family`
- `phases/18-ethics-safety-alignment/04-sycophancy-rlhf-amplification`
- `phases/18-ethics-safety-alignment/05-constitutional-ai-rlaif`
- `phases/18-ethics-safety-alignment/06-mesa-optimization-deceptive-alignment`
- `phases/18-ethics-safety-alignment/07-sleeper-agents-persistent-deception`
- `phases/18-ethics-safety-alignment/08-in-context-scheming-frontier-models`
- `phases/18-ethics-safety-alignment/09-alignment-faking`
- `phases/18-ethics-safety-alignment/10-ai-control-subversion`
- `phases/18-ethics-safety-alignment/11-scalable-oversight-weak-to-strong`
- `phases/18-ethics-safety-alignment/12-red-teaming-pair-automated-attacks`
- `phases/18-ethics-safety-alignment/13-many-shot-jailbreaking`
- `phases/18-ethics-safety-alignment/14-ascii-art-visual-jailbreaks`
- `phases/18-ethics-safety-alignment/15-indirect-prompt-injection`
- `phases/18-ethics-safety-alignment/16-red-team-tooling-garak-llamaguard-pyrit`
- `phases/18-ethics-safety-alignment/17-wmdp-dual-use-evaluation`
- `phases/18-ethics-safety-alignment/18-frontier-safety-frameworks-rsp-pf-fsf`
- `phases/18-ethics-safety-alignment/19-model-welfare-research`
- `phases/18-ethics-safety-alignment/20-bias-representational-harm`
- `phases/18-ethics-safety-alignment/21-fairness-criteria-group-individual-counterfactual`
- `phases/18-ethics-safety-alignment/22-differential-privacy-for-llms`
- `phases/18-ethics-safety-alignment/23-watermarking-synthid-stable-signature-c2pa`
- `phases/18-ethics-safety-alignment/24-regulatory-frameworks-eu-us-uk-korea`
- `phases/18-ethics-safety-alignment/25-echoleak-cves-for-ai`
- `phases/18-ethics-safety-alignment/26-model-system-dataset-cards`
- `phases/18-ethics-safety-alignment/27-data-provenance-training-governance`
- `phases/18-ethics-safety-alignment/28-alignment-research-ecosystem`
- `phases/18-ethics-safety-alignment/29-moderation-systems-openai-perspective-llamaguard`
- `phases/18-ethics-safety-alignment/30-dual-use-risk-cyber-bio-chem-nuclear`

### `W2` · `S6.1` — Inference, Serving (vLLM/SGLang/TRT), Quantization, Caching, SRE & FinOps (29 lessons)
- **Prerequisites:** `S4.1`, `S4.2`, `S1.4` · **Exec Target:** `Colab-T4` + Offline Manuals · **Capabilities:** `C10`, `C13`, `C14` · **Mode:** Do (Diagnostic `D6`)

- `phases/17-infrastructure-and-production/01-managed-llm-platforms`
- `phases/17-infrastructure-and-production/02-inference-platform-economics`
- `phases/17-infrastructure-and-production/03-gpu-autoscaling-kubernetes`
- `phases/17-infrastructure-and-production/04-vllm-serving-internals`
- `phases/17-infrastructure-and-production/05-eagle3-speculative-decoding`
- `phases/17-infrastructure-and-production/06-sglang-radixattention`
- `phases/17-infrastructure-and-production/07-tensorrt-llm-blackwell`
- `phases/17-infrastructure-and-production/08-inference-metrics-goodput`
- `phases/17-infrastructure-and-production/09-production-quantization`
- `phases/17-infrastructure-and-production/10-cold-start-mitigation`
- `phases/17-infrastructure-and-production/11-multi-region-kv-locality`
- `phases/17-infrastructure-and-production/12-edge-inference`
- `phases/17-infrastructure-and-production/13-llm-observability`
- `phases/17-infrastructure-and-production/14-prompt-semantic-caching`
- `phases/17-infrastructure-and-production/15-batch-apis`
- `phases/17-infrastructure-and-production/16-model-routing`
- `phases/17-infrastructure-and-production/17-disaggregated-prefill-decode`
- `phases/17-infrastructure-and-production/18-vllm-production-stack-lmcache`
- `phases/17-infrastructure-and-production/19-ai-gateways`
- `phases/17-infrastructure-and-production/20-shadow-canary-progressive`
- `phases/17-infrastructure-and-production/21-ab-testing-llm-features`
- `phases/17-infrastructure-and-production/22-load-testing-llm-apis`
- `phases/17-infrastructure-and-production/23-sre-for-ai`
- `phases/17-infrastructure-and-production/24-chaos-engineering-llm`
- `phases/17-infrastructure-and-production/25-security-secrets-audit`
- `phases/17-infrastructure-and-production/26-compliance-frameworks`
- `phases/17-infrastructure-and-production/27-finops-llms`
- `phases/17-infrastructure-and-production/28-self-hosted-serving-selection`
- `phases/17-infrastructure-and-production/29-model-demo-interfaces`

### `W3` · `S3.1` — Computer Vision Foundations, Detection, Segmentation, 3D & ViT (22 lessons)
- **Prerequisites:** `S2.1` · **Exec Target:** `Colab-T4` → `Kaggle-T4x2` · **Capabilities:** `C03`, `C11` · **Mode:** Do

- `phases/04-computer-vision/01-image-fundamentals`
- `phases/04-computer-vision/02-convolutions-from-scratch`
- `phases/04-computer-vision/03-cnns-lenet-to-resnet`
- `phases/04-computer-vision/04-image-classification`
- `phases/04-computer-vision/05-transfer-learning`
- `phases/04-computer-vision/06-object-detection-yolo`
- `phases/04-computer-vision/07-semantic-segmentation-unet`
- `phases/04-computer-vision/08-instance-segmentation-mask-rcnn`
- `phases/04-computer-vision/12-video-understanding`
- `phases/04-computer-vision/13-3d-vision-nerf`
- `phases/04-computer-vision/14-vision-transformers`
- `phases/04-computer-vision/15-real-time-edge`
- `phases/04-computer-vision/17-self-supervised-vision`
- `phases/04-computer-vision/18-open-vocab-clip`
- `phases/04-computer-vision/19-ocr-document-understanding`
- `phases/04-computer-vision/20-image-retrieval-metric`
- `phases/04-computer-vision/21-keypoint-pose`
- `phases/04-computer-vision/22-3d-gaussian-splatting`
- `phases/04-computer-vision/24-sam3-open-vocab-segmentation`
- `phases/04-computer-vision/25-vision-language-models`
- `phases/04-computer-vision/26-monocular-depth`
- `phases/04-computer-vision/27-multi-object-tracking`

### `W3` · `S3.2` — Vision Generation (GANs, Diffusion, SD, DiT, World Models) & CV Capstone (6 lessons)
- **Prerequisites:** `S3.1` · **Exec Target:** `Colab-T4` → `Kaggle-T4x2` · **Capabilities:** `C06`, `C11` · **Mode:** Do

- `phases/04-computer-vision/09-image-generation-gans`
- `phases/04-computer-vision/10-image-generation-diffusion`
- `phases/04-computer-vision/11-stable-diffusion`
- `phases/04-computer-vision/16-vision-pipeline-capstone`
- `phases/04-computer-vision/23-diffusion-transformers-rectified-flow`
- `phases/04-computer-vision/28-world-models-video-diffusion`

### `W3` · `S3.6` — Generative AI (VAE, GAN, Diffusion, Flow Matching, VAR, Eval) (15 lessons)
- **Prerequisites:** `S2.1`, `S3.1` · **Exec Target:** `Colab-T4` → `Kaggle-T4x2` · **Capabilities:** `C06`, `C15` · **Mode:** Do

- `phases/08-generative-ai/01-generative-models-taxonomy-history`
- `phases/08-generative-ai/02-autoencoders-vae`
- `phases/08-generative-ai/03-gans-generator-discriminator`
- `phases/08-generative-ai/04-conditional-gans-pix2pix`
- `phases/08-generative-ai/05-stylegan`
- `phases/08-generative-ai/06-diffusion-ddpm-from-scratch`
- `phases/08-generative-ai/07-latent-diffusion-stable-diffusion`
- `phases/08-generative-ai/08-controlnet-lora-conditioning`
- `phases/08-generative-ai/09-inpainting-outpainting-editing`
- `phases/08-generative-ai/10-video-generation`
- `phases/08-generative-ai/11-audio-generation`
- `phases/08-generative-ai/12-3d-generation`
- `phases/08-generative-ai/13-flow-matching-rectified-flows`
- `phases/08-generative-ai/14-evaluation-fid-clip-score`
- `phases/08-generative-ai/19-visual-autoregressive-var`

### `W3` · `S3.4` — Speech, Audio, Codecs, VAD & Streaming Speech-to-Speech (17 lessons)
- **Prerequisites:** `S2.1`, `S1.2` (Fourier) · **Exec Target:** `Colab-T4` + `AI-Studio` · **Capabilities:** `C11` · **Mode:** Do (Diagnostic `D6`)

- `phases/06-speech-and-audio/01-audio-fundamentals`
- `phases/06-speech-and-audio/02-spectrograms-mel-features`
- `phases/06-speech-and-audio/03-audio-classification`
- `phases/06-speech-and-audio/04-speech-recognition-asr`
- `phases/06-speech-and-audio/05-whisper-architecture-finetuning`
- `phases/06-speech-and-audio/06-speaker-recognition-verification`
- `phases/06-speech-and-audio/07-text-to-speech`
- `phases/06-speech-and-audio/08-voice-cloning-conversion`
- `phases/06-speech-and-audio/09-music-generation`
- `phases/06-speech-and-audio/10-audio-language-models`
- `phases/06-speech-and-audio/11-real-time-audio-processing`
- `phases/06-speech-and-audio/12-voice-assistant-pipeline`
- `phases/06-speech-and-audio/13-neural-audio-codecs`
- `phases/06-speech-and-audio/14-voice-activity-detection-turn-taking`
- `phases/06-speech-and-audio/15-streaming-speech-to-speech-moshi-hibiki`
- `phases/06-speech-and-audio/16-anti-spoofing-audio-watermarking`
- `phases/06-speech-and-audio/17-audio-evaluation-metrics`

### `W3` · `S4.3` — Multimodal AI (ViT, CLIP, Q-Former, LLaVA, Unified, Video, Audio-LM, VLA, ColPali) (25 lessons)
- **Prerequisites:** `S3.1`, `S3.4`, `S3.5`, `S4.1` · **Exec Target:** `Colab-T4` + `AI-Studio` → `Kaggle-T4x2` · **Capabilities:** `C04`, `C11`, `C15` · **Mode:** Do

- `phases/12-multimodal-ai/01-vision-transformer-patch-tokens`
- `phases/12-multimodal-ai/02-clip-contrastive-pretraining`
- `phases/12-multimodal-ai/03-blip2-qformer-bridge`
- `phases/12-multimodal-ai/04-flamingo-gated-cross-attention`
- `phases/12-multimodal-ai/05-llava-visual-instruction-tuning`
- `phases/12-multimodal-ai/06-any-resolution-patch-n-pack`
- `phases/12-multimodal-ai/07-open-weight-vlm-recipes`
- `phases/12-multimodal-ai/08-llava-onevision-single-multi-video`
- `phases/12-multimodal-ai/09-qwen-vl-family-dynamic-fps`
- `phases/12-multimodal-ai/10-internvl3-native-multimodal`
- `phases/12-multimodal-ai/11-chameleon-early-fusion-tokens`
- `phases/12-multimodal-ai/12-emu3-next-token-for-generation`
- `phases/12-multimodal-ai/13-transfusion-autoregressive-diffusion`
- `phases/12-multimodal-ai/14-show-o-discrete-diffusion-unified`
- `phases/12-multimodal-ai/15-janus-pro-decoupled-encoders`
- `phases/12-multimodal-ai/16-mio-any-to-any-streaming`
- `phases/12-multimodal-ai/17-video-language-temporal-grounding`
- `phases/12-multimodal-ai/18-long-video-million-token`
- `phases/12-multimodal-ai/19-audio-language-whisper-to-af3`
- `phases/12-multimodal-ai/20-omni-models-thinker-talker`
- `phases/12-multimodal-ai/21-embodied-vlas-openvla-pi0-groot`
- `phases/12-multimodal-ai/22-document-diagram-understanding`
- `phases/12-multimodal-ai/23-colpali-vision-native-rag`
- `phases/12-multimodal-ai/24-multimodal-rag-cross-modal`
- `phases/12-multimodal-ai/25-multimodal-agents-computer-use`

### `W4` · `S7.1` — Tier A — All 9 Build-From-Scratch Sequences (`20–87`, ~102 h) (68 lessons)
- **Prerequisites:** `S4.1`, `S4.2`, `S4.3`, `S5.2`, `S6.1`, `S6.2` · **Exec Target:** `Colab-T4` + `Kaggle-T4x2` (`76–81`) + `:free` · **Capabilities:** `C04`–`C15` · **Mode:** Do (Mandatory Fast-Track Core)

- `phases/19-capstone-projects/20-agent-harness-loop-contract`
- `phases/19-capstone-projects/21-tool-registry-schema-validation`
- `phases/19-capstone-projects/22-jsonrpc-stdio-transport`
- `phases/19-capstone-projects/23-function-call-dispatcher`
- `phases/19-capstone-projects/24-plan-execute-control-flow`
- `phases/19-capstone-projects/25-verification-gates-observation-budget`
- `phases/19-capstone-projects/26-sandbox-runner-denylist`
- `phases/19-capstone-projects/27-eval-harness-fixture-tasks`
- `phases/19-capstone-projects/28-observability-otel-traces`
- `phases/19-capstone-projects/29-end-to-end-coding-task-demo`
- `phases/19-capstone-projects/30-bpe-tokenizer-from-scratch`
- `phases/19-capstone-projects/31-tokenized-dataset-sliding-window`
- `phases/19-capstone-projects/32-token-positional-embeddings`
- `phases/19-capstone-projects/33-multihead-self-attention`
- `phases/19-capstone-projects/34-transformer-block`
- `phases/19-capstone-projects/35-gpt-model-assembly`
- `phases/19-capstone-projects/36-training-loop-eval`
- `phases/19-capstone-projects/37-loading-pretrained-weights`
- `phases/19-capstone-projects/38-classifier-finetuning`
- `phases/19-capstone-projects/39-instruction-tuning-sft`
- `phases/19-capstone-projects/40-dpo-from-scratch`
- `phases/19-capstone-projects/41-eval-pipeline`
- `phases/19-capstone-projects/42-large-corpus-downloader`
- `phases/19-capstone-projects/43-hdf5-tokenized-corpus`
- `phases/19-capstone-projects/44-cosine-lr-warmup`
- `phases/19-capstone-projects/45-gradient-clipping-amp`
- `phases/19-capstone-projects/46-gradient-accumulation`
- `phases/19-capstone-projects/47-checkpoint-save-resume`
- `phases/19-capstone-projects/48-distributed-fsdp-ddp`
- `phases/19-capstone-projects/49-lm-eval-harness`
- `phases/19-capstone-projects/50-hypothesis-generator`
- `phases/19-capstone-projects/51-literature-retrieval`
- `phases/19-capstone-projects/52-experiment-runner`
- `phases/19-capstone-projects/53-result-evaluator`
- `phases/19-capstone-projects/54-paper-writer`
- `phases/19-capstone-projects/55-critic-loop`
- `phases/19-capstone-projects/56-iteration-scheduler`
- `phases/19-capstone-projects/57-end-to-end-research-demo`
- `phases/19-capstone-projects/58-vision-encoder-patches`
- `phases/19-capstone-projects/59-vit-transformer`
- `phases/19-capstone-projects/60-projection-layer-modality-align`
- `phases/19-capstone-projects/61-cross-attention-fusion`
- `phases/19-capstone-projects/62-vision-language-pretraining`
- `phases/19-capstone-projects/63-multimodal-eval`
- `phases/19-capstone-projects/64-chunking-strategies-advanced`
- `phases/19-capstone-projects/65-hybrid-retrieval-bm25-dense`
- `phases/19-capstone-projects/66-reranker-cross-encoder`
- `phases/19-capstone-projects/67-query-rewriting-hyde`
- `phases/19-capstone-projects/68-rag-eval-precision-recall`
- `phases/19-capstone-projects/69-end-to-end-rag-system`
- `phases/19-capstone-projects/70-task-spec-format`
- `phases/19-capstone-projects/71-classical-metrics`
- `phases/19-capstone-projects/72-code-exec-metric`
- `phases/19-capstone-projects/73-perplexity-calibration`
- `phases/19-capstone-projects/74-leaderboard-aggregation`
- `phases/19-capstone-projects/75-end-to-end-eval-runner`
- `phases/19-capstone-projects/76-collective-ops-from-scratch`
- `phases/19-capstone-projects/77-data-parallel-ddp`
- `phases/19-capstone-projects/78-zero-parameter-sharding`
- `phases/19-capstone-projects/79-pipeline-parallel`
- `phases/19-capstone-projects/80-checkpoint-sharded-resume`
- `phases/19-capstone-projects/81-end-to-end-distributed-train`
- `phases/19-capstone-projects/82-jailbreak-taxonomy`
- `phases/19-capstone-projects/83-prompt-injection-detector`
- `phases/19-capstone-projects/84-refusal-evaluation`
- `phases/19-capstone-projects/85-content-classifier-integration`
- `phases/19-capstone-projects/86-constitutional-rules-engine`
- `phases/19-capstone-projects/87-end-to-end-safety-gate`

### `W4` · `S7.2` — Tier B — Pick 2 Flagships (~55–65 h) · Tier C — Other 15 Flagships (Elective/Backlog) (17 lessons)
- **Prerequisites:** `S7.1` · **Exec Target:** `Colab-T4` / `Kaggle-T4x2` / `:free` · **Capabilities:** `C07`–`C15` · **Mode:** Pick 2 (`Tier B`); rest `Elective` (`Tier C`)

- `phases/19-capstone-projects/01-terminal-native-coding-agent`
- `phases/19-capstone-projects/02-rag-over-codebase`
- `phases/19-capstone-projects/03-realtime-voice-assistant`
- `phases/19-capstone-projects/04-multimodal-document-qa`
- `phases/19-capstone-projects/05-autonomous-research-agent`
- `phases/19-capstone-projects/06-devops-troubleshooting-agent`
- `phases/19-capstone-projects/07-end-to-end-fine-tuning-pipeline`
- `phases/19-capstone-projects/08-production-rag-chatbot`
- `phases/19-capstone-projects/09-code-migration-agent`
- `phases/19-capstone-projects/10-multi-agent-software-team`
- `phases/19-capstone-projects/11-llm-observability-dashboard`
- `phases/19-capstone-projects/12-video-understanding-pipeline`
- `phases/19-capstone-projects/13-mcp-server-with-registry`
- `phases/19-capstone-projects/14-speculative-decoding-server`
- `phases/19-capstone-projects/15-constitutional-safety-harness`
- `phases/19-capstone-projects/16-github-issue-to-pr-agent`
- `phases/19-capstone-projects/17-personal-ai-tutor`

### `EL` · `S5.1b` — Reverse Engineering & Program Analysis Track (Elective Breadth) (14 lessons)
- **Prerequisites:** `S0.1` · **Exec Target:** `Local-Tiny` / `Colab-CPU` · **Capabilities:** `C09`, `C14` · **Mode:** Elective (`learn-reverse-engineering`)

- `phases/13-tools-and-protocols/32-program-anatomy-elf-from-scratch`
- `phases/13-tools-and-protocols/33-disassembly-and-control-flow`
- `phases/13-tools-and-protocols/34-lifting-to-pseudocode`
- `phases/13-tools-and-protocols/35-evidence-confidence-and-unknowns`
- `phases/13-tools-and-protocols/36-rebuild-and-prove-equal`
- `phases/13-tools-and-protocols/37-the-reverse-engineering-landscape`
- `phases/13-tools-and-protocols/38-calling-conventions-and-stack-frames`
- `phases/13-tools-and-protocols/39-compiler-idioms-and-optimization`
- `phases/13-tools-and-protocols/40-linking-loading-and-stripped-binaries`
- `phases/13-tools-and-protocols/41-recovering-data-and-types`
- `phases/13-tools-and-protocols/42-dynamic-analysis-of-your-own-program`
- `phases/13-tools-and-protocols/43-bytecode-and-managed-formats`
- `phases/13-tools-and-protocols/44-binary-diffing-and-symbolic-execution`
- `phases/13-tools-and-protocols/45-ai-assisted-reverse-engineering`

---

## 5. Companion Repo Track Alignments

### Manuals (`manuals/` — 8 Pinned Offline Manuals)
- `manuals/langchain-101` → `S4.2` / `S5.2` (Wave 2)
- `manuals/a2a-101` → `S5.1a` / `S5.4` (Wave 2)
- `manuals/docker-sandboxes-101` → `S0.1` / `S5.2` / `S7.1` (`26-sandbox-runner-denylist`)
- `manuals/agent-substrate-101` → `S5.2` / `S5.3` (Wave 2)
- `manuals/vllm-101` → `S6.1` (`04-vllm-serving-internals`, Wave 2)
- `manuals/sglang-101` → `S6.1` (`06-sglang-radixattention`, Wave 2)
- `manuals/miles-101` → `S4.1` / `S6.1`
- `manuals/reverse-engineering-101` → `S5.1b` *(Elective)*

### Learning Paths (`learning-paths/` — 13 Overlays)
- **Career Routes (6):** `learning-paths/applied-ai-engineer.json`, `learning-paths/agentic-ai-engineer.json`, `learning-paths/ai-data-engineer.json`, `learning-paths/ai-evaluation-reliability-engineer.json`, `learning-paths/forward-deployed-ai-engineer.json`, `learning-paths/ai-developer-relations-engineer.json`.
- **Skill Routes (7):** `learning-paths/model-context-protocol.json`, `learning-paths/agent-skills.json`, `learning-paths/reverse-engineering.json`, `learning-paths/building-and-deploying-ai-applications.json`, `learning-paths/software-engineering-fundamentals.json`, `learning-paths/using-coding-agents.json`, `learning-paths/shaping-the-build.json`.

### Certifications (`certifications/` — Optional Aligned Tracks)
- `certifications/mcpa`, `certifications/claude`, `certifications/google`, `certifications/aws`.

### Interviews (`interviews/` — Oral/Reasoning Checks for `STATE D` / `F`)
- `interviews/roles.yaml` & `interviews/README.md`.
