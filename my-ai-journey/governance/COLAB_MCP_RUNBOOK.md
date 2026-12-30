# Google Colab & `colab-mcp` Operational Runbook

> **Compute Strategy:** **Colab-First, Laptop-Light, Account-Agnostic.**
> Run ML/DL/GPU/PyTorch/Hugging Face/training/dataset workloads in **Google Colab** (via `colab-mcp`) so your Fedora laptop stays cool and free for other work. Keep local Python strictly for instant stdlib/NumPy scripts (`<1 s`, `<500 MB RAM`, zero extra downloads).

![Colab-First MCP Workflow and Compliant Fallback Ladder](figures/colab-mcp-workflow.svg)

---

## 1. Installed Setup (Verified `2026-12-30`)

- **`uv` / `uvx`:** Installed at `~/.local/bin/uv` and `~/.local/bin/uvx` (system Python `3.14.10` already satisfies `colab-mcp`'s `requires-python = ">=3.13"`).
- **MCP Config:** Registered in `~/.gemini/config/mcp_config.json` (backup: `~/.gemini/config/mcp_config.json.colab-mcp.backup`), preserving `producthunt` and `rea` verbatim:

```json
"colab-mcp": {
  "command": "uvx",
  "args": [
    "git+https://github.com/googlecolab/colab-mcp"
  ],
  "env": {
    "UV_PYTHON_PREFERENCE": "only-system"
  }
}
```

- **Activate / Reload:** Open Antigravity **Additional Options (`...`) > MCP Servers** and refresh/reload so `colab-mcp` connects.

---

## 2. Standard `colab-mcp` Session Workflow

1. **Attach browser tab (Turn 1):** Ask the agent to call `open_colab_browser_connection`. A Google Colab tab opens in your browser with the active signed-in Google account and establishes a WebSocket bridge.
2. **Dynamic tool refresh note (`notifications/tools/list_changed`):** `colab-mcp` reveals notebook-editing tools (`add_code_cell`, execute cell, etc.) *after* the browser handshake. If your MCP host does not display the newly added tools mid-turn, send one short follow-up message (e.g., *"Connected — run the check cell"*) so the updated tool list loads on the next turn.
3. **Bootstrap cell:** Start every notebook from [my-ai-journey/notebooks/TEMPLATE.ipynb](../notebooks/TEMPLATE.ipynb) — it detects `colab` vs `kaggle` vs `local`, prints Python/PyTorch/GPU/VRAM, and never hardcodes a Google account or mandatory Drive path.
4. **Inject repo lesson code cleanly:** Push only the single active lesson's Python code into cells via `add_code_cell` (do **not** clone large external datasets or caches to your laptop!).
5. **Disconnect when done:** Explicitly **Disconnect and delete runtime** inside Colab when stepping away so you never burn Free cooldowns or paid CCUs while idle.

---

## 3. Portable Repo Notebooks (`my-ai-journey/notebooks/`) — Zero Drive Lock-In

- **Structure (tracked in GitHub on `python-only`):**
  - `my-ai-journey/notebooks/wave1/` — Core Spine (`S0.1`–`S4.1`)
  - `my-ai-journey/notebooks/wave2/` — Free-API Systems, Safety & Serving (`S4.2`, `S5.1a`–`S5.4`, `S6.2`, `S6.1`)
  - `my-ai-journey/notebooks/wave3/` — Batched GPU Modalities & Multimodal (`S3.1`–`S3.2`, `S3.6`, `S3.4`, `S4.3`)
  - `my-ai-journey/notebooks/wave4/` — Fast-Track Capstones (`S7.1`–`S7.2`)
- **Naming:** `<subphase>-<short-slug>.ipynb` (e.g. `wave1/s2-1-pytorch-autograd-lab.ipynb`).
- **Open any repo notebook directly in Colab:** `File → Open notebook → GitHub → Sarthak2233/ai-engineering-from-scratch` (branch `python-only`).
- **Git hygiene:** `my-ai-journey/notebooks/.gitignore` excludes `checkpoints/`, `datasets/`, `*.pt`, `*.safetensors`, `*.bin`, `*.ckpt`, `*.parquet`, `*.zip`, `*.mp3`, `*.mp4`, etc. Always **clear heavy cell outputs** (`Edit → Clear all outputs`) before committing `.ipynb` files to GitHub.
- **Temporary mid-run checkpoints:** For long training runs (>30 min), optionally uncomment the Drive mount block in `TEMPLATE.ipynb` strictly for temporary resumable checkpoints, then delete large checkpoints once complete.

---

## 4. Google Colab Tier Matrix & Seamless Upgrade Path (`2026`)

| Tier | Typical Cost | Compute Units (CCUs) | Hardware & Execution | When to Use |
|------|--------------|----------------------|----------------------|-------------|
| **Free Tier** *(ACTIVE)* | \$0 | 0 CCUs | CPU, TPU v5e, or dynamic **T4 (~15–16 GB VRAM)**; up to 12 h max; ~60–90 min idle timeout; **no background execution**; unannounced cooldowns (12–24+ h) | Default for Waves 1–4; zero cost |
| **Google AI Plus** | Bundled | ~50 CCUs | Higher access than Free | Light burst upgrade |
| **Pay As You Go** | \$9.99 / 100 CCUs | 100 CCUs pack | L4 / A100 access when available; no monthly commitment | One-off Wave 3/4 heavy lab burst |
| **Colab Pro / Google AI Pro** | \$9.99/mo (or AI Pro bundle) | **200 CCUs/mo** | Higher RAM + **L4 / A100 priority** | Fast-track Wave 3/4 if you choose to upgrade |
| **Colab Pro+ / Google AI Ultra** | \$49.99/mo (or AI Ultra bundle) | **600 CCUs/mo** (Pro+) or **1,000–2,000 CCUs** (AI Ultra) | **24 h background execution**, H100/G4/A100 priority | Only if already subscribed for other work |

- **Pooling & expiry:** Separate Colab and Google AI plan CCUs pool on the same account; unused monthly CCUs expire after **90 days**.
- **GPU selection discipline:** Always start on **CPU** for pure logic/data/API debugging. Switch to **T4** only for training/inference. Never leave **L4/A100** attached while reading docs.
- **No guaranteed reservation:** Even Pro/Ultra can temporarily fall back to T4 when regional capacity peaks.

---

## 5. Account Portability & Anti-Abuse Policy

- **Supported (legitimate switching):** Because every notebook is **account-agnostic** (tracked on GitHub with no hardcoded account IDs or Drive paths), moving between a personal vs university/work account, switching to an account holding a paid Pro/Ultra plan, or switching platforms (`Colab ↔ Kaggle ↔ local`) works immediately.
- **Prohibited (do NOT do):** Google Colab's anti-abuse policy explicitly forbids **rotating multiple free Google accounts to systematically bypass free-tier GPU usage limits**, crypto mining, running public web servers/proxies/torrents, and can trigger permanent GPU bans.
- **Compliant Fallback Ladder** when Colab Free hits a T4 cooldown:
  1. **Colab Free** (T4 / TPU v5e / CPU)
  2. **Kaggle Notebooks** (`T4 x2`, 2×16 GB VRAM, ~**30 hr/wk**, resets Sat 00:00 UTC, SMS verification)
  3. **Switch to CPU / Free-API Wave 1–2 lessons** or offline `manuals/` while waiting out the cooldown
  4. **Local RTX 5070 Laptop GPU (8 GB)** *only as a last resort* (or opt into Pro/Ultra CCUs if you already hold them)

---

## 6. Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `COLAB_NOT_CONNECTED` | No browser tab connected to `colab-mcp` | Call `open_colab_browser_connection` first and keep the Colab tab open. |
| Notebook tools missing right after connecting | Host applies `notifications/tools/list_changed` on the next turn | Send a short follow-up prompt so the tool list refreshes. |
| `colab-mcp` missing from MCP Servers | Antigravity hasn't reloaded `~/.gemini/config/mcp_config.json` | Refresh/reload MCP Servers in `Additional Options (...) > MCP Servers`. |
| Colab Free says "Cannot connect to GPU" | Regional peak capacity or cooldown | Switch to **Kaggle `T4 x2`**, run CPU/API Wave 1–2 lessons, or check Pro/Ultra CCU balance. |
| Different Google account needed (e.g., paid sub) | Wrong browser profile signed in | Sign into the intended account in the browser tab and reconnect `open_colab_browser_connection`. |
| Lost runtime variables after idle | Ephemeral VM recycled | Re-run from `my-ai-journey/notebooks/waveN/<file>.ipynb` (and keep long-run checkpoints on optional Drive). |
