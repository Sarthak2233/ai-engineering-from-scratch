# Step 1 — Diagnostic Baseline Protocol (Question-Only)

> **STRICT `STATE D` RULE:** This file contains **zero answers, hints, or solutions**.
> Never reveal answers before the learner attempts each diagnostic block.
>
> **Purpose:** Measure actual starting knowledge across the 6 areas overlapping
> your background so the harness assigns honest `Skip` / `Review` / `Do`
> statuses per subphase—cutting redundant repetition (`R08`) without assuming
> mastery from framework familiarity (`R09`).

---

## Diagnostic Administration Format

- Administer **one cluster at a time** (wait for answers before grading or showing the next cluster).
- Mix: conceptual questions, math derivations/interpretation, short Python-from-scratch tasks, and debugging/trade-off explanations.
- Grade each cluster on the **100-point rubric** (25 conceptual / 15 math / 25 implementation / 20 problem-solving / 15 explanation):
  - **`≥ 85/100` (with zero failed core items):** Subphase eligible for **`Skip`** (still keeps spaced-revision check at +30 days).
  - **`60–84/100`:** Subphase marked **`Review`** (targeted weak-area remediation only—skip redundant basics!).
  - **`< 60/100` or "never implemented from scratch":** Subphase marked **`Do`** (full learning path).
- **Honesty contract:** Saying *"I don't know"* or *"I only used a library for this"* is great—it routes you to exact knowledge faster without wasting time guessing.

---

## Cluster `D1` — Environment, `colab-mcp`, Linux, Git, Docker & Python Internals (`S0.1`)

1. Explain how **`colab-mcp`** bridges your local Fedora machine and a **Google Colab** runtime, why ephemeral cloud runtimes wipe in-memory state on disconnect, and how keeping portable `.ipynb` notebooks in GitHub (`my-ai-journey/notebooks/`) protects you across runtime restarts and legitimate account/platform switches without locking you to Google Drive.
2. In Python, explain the difference between a **list comprehension**, a **generator expression**, and how **GIL / `asyncio` / `multiprocessing`** differ for I/O-bound LLM API calls vs CPU-bound tokenization.
3. Explain why `COPY requirements.txt` comes before `COPY . .` in a Dockerfile, and how container GPU passthrough works on Linux.
4. Write (no AI help) a tiny Python snippet using stdlib `dataclasses`, type hints, and a context manager that times a block of code and logs exceptions without swallowing them.

## Cluster `D2` — Math Foundations for ML/AI (`S1.1`, `S1.2`)

1. Give the geometric meaning of the **SVD** $A = U \Sigma V^T$ and explain how rank-$k$ approximation connects to dimensionality reduction and LoRA.
2. Derive the gradient of binary cross-entropy loss with a sigmoid output $\sigma(z)$ with respect to the logit $z$, and explain why writing sigmoid + log separately overflows/underflows in float32.
3. Explain the difference between **KL divergence** $D_{\text{KL}}(P \| Q)$ and **cross-entropy** $H(P, Q)$, and why KL is asymmetric (mode-seeking vs mean-seeking intuition).
4. Suppose a diagnostic test has 95% sensitivity and 95% specificity for a disease with 1% prevalence. Compute $P(\text{disease} \mid \text{positive})$ step by step.
5. Why does **Lagrange duality / convexity** guarantee global optima for linear SVMs/logistic regression but not for deep MLPs?

## Cluster `D3` — Classical ML & Production ML (`S1.3`, `S1.4`)

1. Derive the closed-form normal equation for ordinary least squares and state two concrete reasons gradient descent is preferred when feature count $d$ is very large.
2. Explain the **bias–variance trade-off** and diagnose whether each symptom is high bias or high variance: (a) high train & val error, (b) low train & high val error, (c) learning curves converging high.
3. Compare **bagging (Random Forest)** vs **gradient boosting (XGBoost/GBDT)** in terms of which error term each reduces and how each handles depth/regularization.
4. Explain **precision, recall, PR-AUC vs ROC-AUC** on a 99:1 imbalanced dataset. Why can ROC-AUC mislead?
5. What causes **training–serving skew** and **data/concept drift**, and how do you detect drift without ground-truth labels?

## Cluster `D4` — Deep Learning Core & Autodiff (`S2.1`)

1. Trace both the **forward pass** and **reverse-mode backprop** for $L = (w \cdot x + b - y)^2$ — why is reverse-mode cheaper than forward-mode when $f: \mathbb{R}^{10^7} \to \mathbb{R}$?
2. Explain why **vanishing/exploding gradients** occur across deep layers and how **He/Xavier init**, **residual connections**, and **LayerNorm/RMSNorm** each address them.
3. Contrast **SGD+momentum**, **RMSProp**, and **AdamW** (including why decoupled weight decay matters vs L2 regularization with Adam).
4. In PyTorch, explain the exact role of `optimizer.zero_grad()`, `loss.backward()`, `optimizer.step()`, `model.train()` vs `model.eval()`, and `torch.no_grad()` vs `torch.inference_mode()`.
5. Write (from memory, NumPy only) a 2-layer MLP forward + backward pass for a single batch with ReLU and MSE loss (or pseudocode showing exact matrix shapes).

## Cluster `D5` — Transformers, LLMs, RAG & Evaluation (`S3.5`, `S4.1`, `S4.2`)

1. Write the equation for **scaled dot-product attention** and explain *why* dividing by $\sqrt{d_k}$ keeps softmax gradients healthy.
2. Compare **absolute sinusoidal**, **learned**, and **RoPE** positional encodings, and explain how the **KV cache** changes prefill vs decode complexity and VRAM footprint.
3. Explain **BPE tokenization** merge rules, and compute rough **VRAM** needed to serve an 8B model in FP16 vs INT4 (weights only, then mention what else consumes VRAM).
4. Explain **dense retrieval + BM25 + reciprocal rank fusion (RRF) + cross-encoder reranking**. Where does each stage fail?
5. Design a compact offline **RAG evaluation harness** (separate retrieval metrics from generation metrics, define concrete failure modes and leakage checks).

## Cluster `D6` — Agents, Voice/Audio, Protocols & Production Serving (`S3.4`, `S5.1a`–`S5.4`, `S6.1`)

1. Explain the minimal **ReAct / tool-calling agent loop** (state, stop conditions, observation budgets, failure modes, and why structured JSON schemas alone don't guarantee safe execution).
2. Explain **MCP** (tools, resources, prompts, transports, and one concrete security risk like tool poisoning) and how it differs from **A2A**.
3. For a real-time **voice agent pipeline (VAD → ASR → LLM → TTS)**, explain where latency stacks up, what **barge-in / turn-taking** requires, and how you measure end-to-end perceived latency.
4. Explain **TTFT**, **TPOT**, **goodput**, and **continuous batching / PagedAttention** — why does naive static batching waste GPU memory and latency?
5. Explain **indirect prompt injection** in a tool-using RAG agent and design a defense-in-depth mitigation that does *not* rely only on system prompt wording.
