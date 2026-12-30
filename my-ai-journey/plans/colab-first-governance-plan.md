# Colab-First Learning Governance & `colab-mcp` Integration Plan

## Goal Description

Pivot the repository's **Personal AI Learning Governance System Harness** from a laptop-first RTX 5070 setup to a **Colab-First, Laptop-Light** architecture powered by the official **[googlecolab/colab-mcp](https://github.com/googlecolab/colab-mcp)** MCP server (`v1.0.1`), so ML/DL/GPU workloads never starve your Fedora laptop's CPU, RAM, or 136.6 GiB free disk during other work.

Simultaneously reorder the 20 phases (542/542 lessons) into the **Resource-Aware 4-Wave Sequence** (keeping all prerequisites strict), preserve your **\$10.00 OpenRouter** Hybrid API strategy, configure **portable git-tracked `notebooks/`** for notebooks/datasets/checkpoints, and define seamless upgrade paths from **Colab Free Tier** → **Pay-As-You-Go / AI Plus / Colab Pro (Google AI Pro)** → **Colab Pro+ / Google AI Ultra**.

---

## Locked Design Decisions (From `/grill-me`)

| # | Decision | Locked Setting |
|---|----------|----------------|
| 1 | **Colab Tier** | Start on **Colab Free Tier** (`0 CCUs`); pre-define upgrade profiles for **AI Plus (~50 CCUs)**, **PAYG (\$9.99 / 100 CCUs)**, **Colab Pro / Google AI Pro (200 CCUs/mo)**, and **Colab Pro+ / Google AI Ultra (600–2,000 CCUs/mo + 24 h background exec)**. |
| 2 | **Compute Routing** | **Colab-First** for all ML/DL/GPU/PyTorch/Hugging Face/training/dataset/heavy work; **instant local Python ONLY** for tiny stdlib/NumPy scripts (`<1 s`, `<500 MB RAM`, zero extra downloads). |
| 3 | **`colab-mcp` Setup** | Install **`uv`/`uvx`** locally (system Python `3.14.10` already meets `requires-python = ">=3.13"`), register `colab-mcp` in **`~/.gemini/config/mcp_config.json`**, and run a **safe browser connection smoke test**. |
| 4 | **Local Disk Footprint** | **Skip the 12 GiB local Python 3.12 PyTorch `cu128` venv completely.** Keep Fedora feather-light (stdlib/NumPy only). Zero local Ollama weights pulled by default (serving/quantization labs run on Colab T4). |
| 5 | **Curriculum Sequence** | Reorder Phases 00–18 into the **Resource-Aware 4-Wave Sequence** (Wave 1 Core Spine → Wave 2 Free-API Systems/Safety/Serving → Wave 3 Batched Colab GPU Modalities/Multimodal → Wave 4 Fast-Track Capstones). |
| 6 | **Persistence (Portable & Git-Tracked)** | **Save all `.ipynb` notebooks in the local repo under `notebooks/{wave1,wave2,wave3,wave4}/` and track them in GitHub (`python-only` branch)** — zero Google Drive lock-in! Heavy datasets, model weights, and training checkpoints stay **out of git** (re-downloaded on demand from HF/public URLs, or held temporarily in Colab runtime/Drive during long training runs). |
| 7 | **Fallback Ladder & Account Portability** | **Account-agnostic notebooks** work identically on whichever Google account/platform is active. Fallback ladder: `1. Colab Free (T4/CPU)` → `2. Kaggle T4 x2 (30 hr/wk, SMS-verified)` → `3. Pause GPU / switch to CPU Wave 1–2 work` → `4. Local RTX 5070 8 GB` *(last resort only, or opt into Pro/AI Pro/Ultra CCUs)*. |

---

## Verified Technical Findings (`googlecolab/colab-mcp` & Colab 2026)

> [!IMPORTANT]
> **Key Facts Verified Before Planning**
> - **`googlecolab/colab-mcp` (`v1.0.1`)** requirements from `pyproject.toml`: **`requires-python = ">=3.13"`** (your Fedora Python `3.14.10` satisfies this natively — no Python 3.12 install needed for MCP!), `git` (`2.56.1` installed), and **`uv`/`uvx`** (currently missing — will be installed cleanly to `~/.local/bin`, already on `$PATH`).
> - **How `colab-mcp` works:** Runs locally via stdio (`uvx git+https://github.com/googlecolab/colab-mcp`). Exposes `open_colab_browser_connection` first; once you connect a live Colab tab in your browser via WebSocket proxy token, it dynamically exposes notebook tools (`add_code_cell`, `run_code_cell` / execute, etc.) and emits **`notifications/tools/list_changed`**.
> - **Known MCP client caveat:** Some clients don't surface dynamically added tools mid-turn after `notifications/tools/list_changed` — they appear on the **next user turn**. The runbook and smoke test will handle both seamlessly (Turn 1: connect browser tab → Turn 2: add & run a tiny verification cell).
> - **Colab Free Tier & Anti-Abuse Limits:** Dynamic T4 (~15–16 GB VRAM) / TPU v5e / CPU; up to 12 h session max; idle timeouts (~60–90 min); **no background execution** on Free; unannounced cooldowns (12–24+ h) after heavy continuous use; never run proxies, torrents, miners, public web servers, or multi-account bypasses.
> - **Paid Upgrade Specs (Future-Proofing):**
>   - **Pay As You Go:** \$9.99 / 100 CCUs (no monthly commitment).
>   - **Google AI Plus:** ~50 CCUs.
>   - **Colab Pro (\$9.99/mo) / Google AI Pro:** **200 CCUs/mo**, higher RAM, L4/A100 priority.
>   - **Colab Pro+ (\$49.99/mo) / Google AI Ultra:** **600 CCUs/mo** (Pro+) or **1,000–2,000 CCUs** (AI Ultra), **24 h background execution**, H100/G4/A100 priority. Separate Colab + AI plan CCUs pool together; unused monthly CCUs expire after **90 days**.
> - **Existing Global MCP Config:** `~/.gemini/config/mcp_config.json` currently contains `producthunt` and `rea`. Adding `colab-mcp` must **preserve both existing entries verbatim**.
> - **Upstream Sync Safety:** Upstream files (`AGENTS.md`, `ROADMAP.md`, `phases/`, `sync-upstream.sh`) remain **untouched**. `.agents/` stays untracked locally.
> - **Note on Antigravity Rule Loading:** `agy-customizations/docs/rules.md` highlights directory-based `GEMINI.md` / `AGENTS.md` (capped at 24 KB per file) alongside `trigger: always_on` rule semantics. This plan will keep `.agents/rules/learning-governance.md` concise AND already mirrors the exact overlay into all 15/15 `.agents/skills/*` files so governance holds regardless of host discovery path.

---

## User Review Required

> [!WARNING]
> **Global Config Modification (`~/.gemini/config/mcp_config.json`)**
> Execution will **install `uv`/`uvx`** (to `~/.local/bin`, ~40–60 MB) and **append `"colab-mcp"`** to your global `~/.gemini/config/mcp_config.json` (preserving `producthunt` and `rea` unchanged). A timestamped backup `~/.gemini/config/mcp_config.json.colab-mcp.backup` will be created first. Note: you may need to reload/restart MCP servers or start a fresh turn in Antigravity so `colab-mcp` connects.

> [!CAUTION]
> **Colab Account Switching & Anti-Abuse Policy**
> - **Supported (legitimate & built in):** Every notebook under `notebooks/` is **100% account-agnostic** (no hardcoded Google account IDs or mandatory Drive paths), and `colab-mcp` connects to whichever Google account is signed into your browser tab. Moving between a personal vs university/work account, switching to an account holding a **Colab Pro / Google AI Pro / Ultra** subscription, or hopping to **Kaggle `T4 x2` / local RTX 5070** works seamlessly via `git pull` / GitHub.
> - **Not designed for quota evasion:** Google Colab's anti-abuse policy explicitly **prohibits rotating multiple free Google accounts to systematically bypass free-tier GPU usage limits** and can result in permanent GPU bans. This plan does **not** build automated account-rotation or quota-bypass tooling — when Colab Free hits a cooldown, switch legitimately to **Kaggle `T4 x2` (30 hr/wk)**, continue **CPU/API Wave 1–2** lessons, or use your **Pro/Ultra CCUs**.

> [!NOTE]
> **Git-Tracked Portable Notebooks (`notebooks/` — Repo Remains Lightweight)**
> Per your updated Decision #6, we will store **code-only, output-stripped (or tiny output) `.ipynb` notebooks** under `notebooks/{wave1,wave2,wave3,wave4}/` in your `python-only` branch — completely separate from `phases/`, so `./sync-upstream.sh` stays conflict-free! Heavy datasets, checkpoints, and large binary outputs are **excluded from git** (using a short `notebooks/.gitignore` + an optional notebook header helper that detects Colab vs Kaggle vs local and skips Drive unless you explicitly opt in for temporary checkpoint resume).

> [!NOTE]
> **Archived Plan Copy**
> On approval, this plan will also be saved to `plans/colab-first-governance-plan.md` (alongside the existing `plans/learning-governance-plan.md`) so the full decision history lives inside the repo.

---

## Proposed Changes

### Component 1: `colab-mcp` Installation & MCP Configuration

#### Install `uv` / `uvx` (machine-local, no sudo)
- Install `uv` via official standalone installer (`curl -LsSf https://astral.sh/uv/install.sh | sh`) into `~/.local/bin` (already on `$PATH`).
- Verify `uv --version`, `uvx --version`, and disk delta (`~50 MB`, negligible against 136.6 GiB free).
- Pre-check package resolution without starting a notebook (`uvx --help` / optional dry test via `colab-mcp --help` if supported — avoids pulling heavy unused deps).

#### [MODIFY] `~/.gemini/config/mcp_config.json`
1. Create backup `~/.gemini/config/mcp_config.json.colab-mcp.backup`.
2. Add only the `colab-mcp` entry inside `mcpServers` (preserving `producthunt` and `rea` verbatim):

```json
{
  "mcpServers": {
    "producthunt": { "...unchanged..." },
    "rea": { "...unchanged..." },
    "colab-mcp": {
      "command": "uvx",
      "args": [
        "git+https://github.com/googlecolab/colab-mcp"
      ],
      "env": {
        "UV_PYTHON_PREFERENCE": "only-system"
      }
    }
  }
}
```

*(Note: verify `colab-mcp` supports Antigravity's `mcp_config.json` schema without unsupported keys like `timeout` — Antigravity's `docs/mcp_servers.md` specifies `command`, `args`, `env` only!)*

#### [NEW] [COLAB_MCP_RUNBOOK.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/COLAB_MCP_RUNBOOK.md)
Operational playbook covering:
1. Exact setup (`uv` + `mcp_config.json` + reload MCP servers in `Additional Options (...) > MCP Servers`).
2. Step-by-step **session workflow** with `colab-mcp` (handling `open_colab_browser_connection` and the `notifications/tools/list_changed` next-turn behavior).
3. **Portable Repo Notebooks (`notebooks/`) & Optional Temporary Checkpoint Storage:**
   - Save finished/reusable notebooks under `notebooks/{wave1,wave2,wave3,wave4}/<subphase>-<slug>.ipynb` (tracked in GitHub on `python-only`, **zero upstream conflict**).
   - Add `notebooks/.gitignore` excluding `checkpoints/`, `datasets/`, `*.pt`, `*.safetensors`, `*.bin`, `*.ckpt`, `*.parquet`, `*.tar*`, `*.zip` so GitHub stays fast and small.
   - Standardize a **portable top-cell bootstrap** in every notebook that detects the active runtime (`Colab` vs `Kaggle` vs `Local`), prints Python/GPU/VRAM, installs only missing pip deps, and **never hardcodes a Google account or mandatory Drive path** (Google Drive mount is strictly optional/commented for temporary mid-run checkpoint resume during long training).
   - Open any repo notebook directly in Colab via GitHub (`File → Open notebook → GitHub → Sarthak2233/ai-engineering-from-scratch`, branch `python-only`) or push cells via `colab-mcp`, and clear heavy cell outputs before committing.
4. **Tier Matrix & CCU Upgrade Playbook** (`Free` → `AI Plus / PAYG` → `Colab Pro / Google AI Pro` → `Colab Pro+ / Google AI Ultra`), GPU selection guide (`CPU` for pure logic/data, `T4` for small training/eval, `L4`/`A100` *only* if upgraded and justified), and 90-day CCU expiry warning.
5. **Anti-abuse & Free-Tier Cooldown Hygiene** (disconnect runtime immediately when idle, save lightweight checkpoints temporarily to Drive during active runs if needed, follow the compliant fallback ladder — never rotate free accounts to evade GPU limits).
6. **How to sync repo notebooks & lesson code cleanly** (send single self-contained Python lesson code via `add_code_cell`, save clean `.ipynb` back to `notebooks/waveN/`, commit/push to `python-only` so any compliant runtime — Colab, Kaggle, or local — picks up cleanly).
7. **Troubleshooting** (`COLAB_NOT_CONNECTED`, tools not appearing until next turn, Python/package mismatches, switching active browser Google account legitimately, `T4` unavailable → Kaggle `T4 x2` fallback).

#### [NEW] [colab-mcp-workflow.svg](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/figures/colab-mcp-workflow.svg)
Crisp standalone blueprint SVG diagram (visually QA'd via Chrome PNG render, matching existing SVGs!) illustrating:
`Antigravity Agent` → `colab-mcp (stdio via uvx)` → `Browser Tab (Active Google Account)` → `Google Colab Runtime (Free T4 / Pro L4 / Ultra A100)` ↔ `Repo notebooks/ (GitHub python-only, account-agnostic)`, optional temp Drive checkpoint box, plus the 4-tier **Fallback Ladder** and **Instant Local Python (<1s stdlib/NumPy)** bypass lane.

#### [NEW] `notebooks/{wave1,wave2,wave3,wave4}/.gitkeep` & [NEW] `notebooks/.gitignore`
Create the clean, empty, git-tracked portable notebook folder hierarchy (excluding heavy datasets/checkpoints/weights from git).

---

### Component 2: Resource-Aware 4-Wave Architecture & Diagrams

#### [MODIFY] [CURRICULUM_ARCHITECTURE.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/CURRICULUM_ARCHITECTURE.md)
Keep **all 542 / 542 lessons** mapped verbatim across the 25 subphases, **reordered into 4 Resource-Aware Waves** with explicit `Exec Target` column (`Local-Tiny`, `Colab-CPU`, `Colab-T4`, `OpenRouter-:free`, `AI-Studio`, `Kaggle-T4x2`, `Colab-Pro-Opt`):

| Wave | Subphases (Exact Execution Order) | Primary Compute | Est. Hrs (Raw) | Why Here |
|------|-----------------------------------|-----------------|----------------|----------|
| **Wave 1: Core Spine** *(Zero cloud GPU required)* | `S0.1` (Colab/`colab-mcp` setup + lightweight env; **no 12 GiB local PyTorch venv**) → `S1.1` → `S1.2` → `S1.3` → `S1.4` → `S2.1` (PyTorch on **Colab CPU/T4**) → `S3.3` (NLP) → `S3.5` (Transformers) → `S3.7` (RL) → `S4.1` (LLMs from Scratch — tiny Colab run) | Local-Tiny (stdlib/NumPy) + **Colab CPU/Free T4** | ~175 h | Builds complete Math → ML → DL → Transformers → RL → LLM backbone before touching heavy modalities or paid APIs. |
| **Wave 2: Free-API Systems, Safety & Serving** | `S4.2` (Applied LLM/RAG) → `S5.1a` (Tools, MCP, A2A, Skills) → `S5.2` (Agents) → `S5.3` (Autonomous) → `S5.4` (Multi-Agent) → `S6.2` (Safety & Alignment) → `S6.1` (Inference, Serving, Quantization & FinOps — offline manuals + Colab T4 lab) | **OpenRouter `:free`** + AI Studio + **Colab CPU/T4** | ~243 h | Highest-leverage AI engineering systems; leverages your 1,000 RPD OpenRouter `:free` quota with near-zero GPU pressure. |
| **Wave 3: Batched Colab GPU Modalities & Multimodal** | `S3.1` (CV Foundations) → `S3.2` (Vision Gen) → `S3.6` (GenAI/Diffusion/Flows) → `S3.4` (Speech & Audio) → `S4.3` (Multimodal AI) | **Colab Free T4** → Fallback: Kaggle `T4 x2` + AI Studio (audio/video) | ~124 h | Batches all GPU-heavy modalities together (zero cooldown thrashing!) and places Multimodal right after Vision + Audio + LLMs. |
| **Wave 4: Fast-Track Capstones** | `S7.1` Tier A (all 9 build-from-scratch sequences, ~102 h) → `S7.2` Tier B (pick 2 flagships, ~55–65 h) · Tier C (15 backlog) | **Colab Free T4** + Kaggle `T4 x2` (`76–81` DDP!) + OpenRouter `:free` | ~157–167 h | End-to-end synthesis without 460+ h of overlapping flagship projects. |
| **Elective Sub-Track** | `S5.1b` Reverse Engineering (`P13: 32–45`, 14 lessons) | Local-Tiny / Colab CPU | Elective | Independent of Agents/Capstones. |

*(Raw total remains ~707–717 h before Diagnostic `D1`–`D6` skip/review acceleration.)*

#### [MODIFY] [curriculum-dag.svg](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/figures/curriculum-dag.svg)
Redesign the blueprint SVG into **4 clear Wave swimlanes** (`WAVE 1` → `WAVE 2` → `WAVE 3` → `WAVE 4` + `ELECTIVE` strip) showing exact execution badges (`LOCAL-TINY`, `COLAB-T4`, `FREE API`, `KAGGLE T4x2`), re-rendered via Chrome and visually QA'd for zero overlaps/clipping.

---

### Component 3: Governance, Resources, Milestones, Diagnostic & Ledger Updates

#### [MODIFY] [GOVERNANCE.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/GOVERNANCE.md)
- Update Section 2 (Compute Environment) & Disk Hygiene Budget: **Colab-First**, **skip 12 GiB local PyTorch `cu128` venv**, keep local Fedora Python feather-light (stdlib/NumPy only; `uv` ~50 MB), portable git-tracked `.ipynb` notebooks under `notebooks/` (heavy datasets/checkpoints gitignored, zero Drive lock-in), account-agnostic portability, and compliant fallback ladder.
- Update Section 3 (Hybrid AI Resource Strategy) — preserve all 12 rules verbatim, clarify **Rule 6** & **Rule 1**: Colab is the primary ML/DL/GPU runtime (accessible via `colab-mcp`), local Ollama is **not** required or pulled by default (serving/quantization labs run on Colab T4, local RTX 5070 strictly last resort).
- Embed `[colab-mcp-workflow.svg](figures/colab-mcp-workflow.svg)` alongside `[state-machine.svg](figures/state-machine.svg)`.

#### [MODIFY] [RESOURCES.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/RESOURCES.md)
- Reorder Platform & Quota Snapshot with **Google Colab (`colab-mcp`) FIRST**, including verified 2026 **Free / AI Plus / PAYG / Pro (Google AI Pro) / Pro+ (Google AI Ultra)** tier matrix, `uvx` setup pointer to `COLAB_MCP_RUNBOOK.md`, **Fallback Ladder**, and updated **Category 1–4** definitions (splitting Cat 1 into `1a: Local-Tiny stdlib/NumPy` and `1b: Colab CPU/Drive`).
- Update all **6 Category 4 Experiment Cards** (`4.1`–`4.6`) to list **Colab Free T4** first (with Pro/AI Ultra L4/A100 optional fast-path notes + Kaggle `T4 x2` fallback, keeping local RTX 5070 last resort).

#### [MODIFY] [MILESTONES_AND_ASSESSMENTS.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/MILESTONES_AND_ASSESSMENTS.md)
- Reorder subphase sections into **Wave 1 → Wave 2 → Wave 3 → Wave 4** (plus `S5.1b` Elective).
- Update **`S0.1`** practical work: replace local Python 3.12 `cu128` PyTorch setup with **`uv` + `colab-mcp` browser handshake + `notebooks/wave1/` portable verification template + tiny Colab GPU/Python check cell**.
- Tag every subphase with its **Execution Target** (`Local-Tiny`, `Colab-CPU`, `Colab-T4`, `OpenRouter-:free`, `AI-Studio`, `Kaggle-T4x2`) and **`notebooks/waveN/`** target path (no Drive lock-in; heavy datasets/weights gitignored!).
- Update `S6.1` serving/quantization lab to run on **Colab Free T4** (not forcing local Ollama weight pulls).

#### [MODIFY] [DIAGNOSTIC_BASELINE.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/DIAGNOSTIC_BASELINE.md)
- Adjust **Cluster `D1`, Question 1** so it tests understanding of **Colab-First ephemeral runtimes + portable GitHub-tracked notebooks (no Drive lock-in) + `colab-mcp` bridge vs local Python** (instead of requiring local `cu128` PyTorch installation knowledge), while keeping zero answers/hints leaked!

#### [MODIFY] [PROGRESS_LEDGER.md](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/PROGRESS_LEDGER.md)
- Reorder **Subphase Status Table** into **Wave 1 → Wave 2 → Wave 3 → Wave 4** (adding `Exec Target` column).
- Add **Colab Tier & CCU Tracker** right alongside the **\$10.00 OpenRouter API Credit & Spend Tracker** (`Tier: Free | Monthly CCUs: 0 | Used: 0 | Remaining: 0 | Expiry Rule: 90 days on monthly allotments | Notebook Root: notebooks/ (GitHub python-only, account-agnostic)`).
- Update **Environment & Disk Hygiene Log** (reflecting `colab-mcp` + `uv`, NO 12 GiB local PyTorch venv, RTX 5070 = last-resort fallback).
- Append **Rule 11 4-Part Curriculum Change Log** entry explaining: *(1) What changed (Colab-First + `colab-mcp` + 4-Wave reorder + portable GitHub-tracked `notebooks/`), (2) Why (prevent laptop resource stress, keep notebooks account-agnostic across compliant runtimes, batch GPU quotas), (3) Affected prerequisites (`S0.1` drops local `cu128` venv; Wave 3 batches modalities before `S4.3`), (4) Impact on milestones (raw hours unchanged ~707–717 h; zero GPU blockers across Waves 1–2).*

#### [MODIFY] [LEARNING.md](file:///home/sarakb/projects/ai-engineering-from-scratch/LEARNING.md)
- Sync Placement & summary table to **Colab-First (`colab-mcp`)**, **Wave 1 → 4** ordering, **portable git-tracked `notebooks/`**, **skip local PyTorch venv**, and link to `governance/COLAB_MCP_RUNBOOK.md`. Keep all 5 `.agents/skills/learn` headings intact!

---

### Component 4: Active Personalization Sync & Automated Validator

#### [MODIFY] [learning-governance.md](file:///home/sarakb/projects/ai-engineering-from-scratch/.agents/rules/learning-governance.md) & [apply_skill_overrides.py](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/apply_skill_overrides.py)
- Update **Rule 5** (Hybrid Strategy) in both `.agents/rules/learning-governance.md` and the `OVERLAY_BLOCK` in `apply_skill_overrides.py` to enforce:
  - **Colab-First via `colab-mcp`** (portable, account-agnostic `.ipynb` notebooks saved under `notebooks/{wave1..wave4}/` and tracked in GitHub `python-only`; heavy datasets/checkpoints excluded via `notebooks/.gitignore`)
  - **Local Python ONLY for `<1s` stdlib/NumPy scripts** (no 12 GiB local PyTorch venv, no forced Ollama weight pulls)
  - **Fallback ladder:** Colab Free → Kaggle `T4 x2` → CPU Wave 1–2 work → Local RTX 5070 last resort (or Pro/Ultra CCUs)
  - **4-Wave sequence** + OpenRouter `:free` (1,000 RPD w/ \$10 credit) + pre-run cost gate for paid APIs / CCU burn.
- Re-run `python3 governance/apply_skill_overrides.py` to refresh all **15/15** `.agents/skills/*` tutor skills cleanly.

#### [MODIFY] [audit_harness.py](file:///home/sarakb/projects/ai-engineering-from-scratch/governance/audit_harness.py)
Add checks for:
- `governance/COLAB_MCP_RUNBOOK.md`, `notebooks/.gitignore`, and `notebooks/{wave1..wave4}/` exist.
- `governance/figures/colab-mcp-workflow.svg` exists and parses cleanly as valid XML (`3/3` SVGs, `0` raw mermaid blocks in `governance/` & `plans/`).
- `governance/PROGRESS_LEDGER.md` includes **both** `OpenRouter` API tracker **and** `Colab Tier & CCU Tracker`.
- `uv` / `uvx` binary presence and `colab-mcp` key presence in `~/.gemini/config/mcp_config.json` (read-only check; never prints secrets!).
- Live environment snapshot updated to reflect **Colab-First (`colab-mcp`)** instead of flagging missing `~/.venvs/aiefs-py312`!

#### [NEW] [colab-first-governance-plan.md](file:///home/sarakb/projects/ai-engineering-from-scratch/plans/colab-first-governance-plan.md)
Archived copy of this approved plan inside `plans/`.

---

## Verification Plan

### Automated Tests
1. **Tooling & MCP Config check:**
   ```bash
   uv --version && uvx --version
   python3 -c "import json; d=json.load(open('/home/sarakb/.gemini/config/mcp_config.json')); print('servers:', list(d['mcpServers'].keys())); assert set(['producthunt','rea','colab-mcp']).issubset(d['mcpServers'])"
   ```
2. **Skill Overlay refresh (idempotent):**
   ```bash
   python3 governance/apply_skill_overrides.py
   ```
   Expected: `15/15` skills updated cleanly, `missing: 0`.
3. **Full Governance Harness Audit:**
   ```bash
   python3 governance/audit_harness.py
   ```
   Expected: `542/542` lessons, `51/51` practice drills, `3/3` valid SVGs (`0` raw mermaid in `governance/` & `plans/`), `15/15` patched tutor skills, `0` non-Python files in `phases/`, `colab-mcp` configured, `uvx` found, **`Errors: 0`**.
4. **Visual SVG QA:** Render both updated `curriculum-dag.svg` and new `colab-mcp-workflow.svg` to PNG via `google-chrome --headless=new` and inspect with `read_file` to guarantee zero overlapping labels or clipped arrows.
5. **Upstream Sync Safety:** Confirm `git status --short` shows **zero** edits to `AGENTS.md`, `ROADMAP.md`, `phases/`, or `sync-upstream.sh`.

### Manual Verification (Safe `colab-mcp` Smoke Test)
1. Reload/refresh MCP Servers in Antigravity (**Additional Options (...) > MCP Servers**) so `colab-mcp` starts via `uvx` (no paid credits spent).
2. On approval + reload, trigger `open_colab_browser_connection` → approve the browser Colab connection tab → (next turn if `notifications/tools/list_changed` refreshes between turns) create/run a 3-line harmless verification cell printing `sys.version`, `torch.__version__`, and `torch.cuda.get_device_name(0)` (if GPU attached) and confirm portability.
3. Confirm `notebooks/{wave1,wave2,wave3,wave4}/` and `notebooks/.gitignore` are ready (zero heavy artifacts tracked in git).
4. Resume **`STATE D — ASSESSMENT`** with updated **Diagnostic Cluster `D1`**.
