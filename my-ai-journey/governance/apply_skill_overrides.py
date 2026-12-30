#!/usr/bin/env python3
"""
Idempotently inject (or refresh) the Personal AI Learning Governance overlay
inside all local tutor skills under .agents/skills/. Safe to re-run after
`npx skills add` so both .agents/rules/ AND .agents/skills/* stay aligned.
"""

from __future__ import annotations

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKILLS_DIR = os.path.join(ROOT, ".agents", "skills")

MARKER_START = "<!-- GOVERNANCE-OVERLAY:START -->"
MARKER_END = "<!-- GOVERNANCE-OVERLAY:END -->"

TARGET_SKILLS = [
    "start-learning",
    "learn",
    "check-understanding",
    "find-your-level",
    "course-guide",
    "build-project",
    "interview-prep",
    "learn-mcp",
    "learn-agent-skills",
    "learn-reverse-engineering",
    "aws-certification",
    "claude-certification",
    "google-certification",
    "mcpa-certification",
    "ai-engineering-from-scratch",
]

OVERLAY_BLOCK = f"""{MARKER_START}
> **PERSONAL GOVERNANCE OVERLAY (Takes Precedence Over Generic Instructions Below)**
>
> Before executing this skill inside this repository, read
> `my-ai-journey/governance/GOVERNANCE.md`, `my-ai-journey/governance/PROGRESS_LEDGER.md`, and
> `my-ai-journey/governance/RESOURCES.md`:
>
> 1. **Single source of truth:** Track state, scores, competencies, API spend,
>    and revision queue in `my-ai-journey/governance/PROGRESS_LEDGER.md` (mirroring summary
>    rows in `LEARNING.md`). Never claim unrecorded progress.
> 2. **States A–G:** Explicitly operate in one state (`A` Design, `B` Learning,
>    `C` Practice, `D` Assessment, `E` Revision, `F` Milestone Review,
>    `G` Maintenance). Never jump phases silently.
> 3. **Blank-slate & Python-only:** NEVER reference existing personal/work
>    projects. Teach and write code in **Python only** (`python-only` branch).
> 4. **Colab-First Hybrid AI Resource Strategy (4-Wave Order, Laptop-Light):**
>    - Follow **Wave 1 (Core Spine)** → **Wave 2 (Free-API Systems, Safety & Serving)** → **Wave 3 (Batched Colab GPU Modalities)** → **Wave 4 (Fast-Track Capstones)**.
>    - **Primary ML/DL/GPU:** **Google Colab Free Tier** via `colab-mcp` (see `my-ai-journey/governance/COLAB_MCP_RUNBOOK.md`). Save portable, account-agnostic `.ipynb` notebooks under `my-ai-journey/notebooks/waveN/` (heavy files gitignored; zero Drive lock-in).
>    - **Local Python ONLY** for `<1s` stdlib/NumPy scripts (NO 12 GiB local PyTorch venv; NO default local Ollama pulls).
>    - **Compliant Fallback Ladder:** Colab Free → Kaggle `T4 x2` (30 hr/wk) → Wave 1–2 CPU/APIs → Local RTX 5070 8 GB (last resort / or Pro/Ultra CCUs). **Never rotate free Google accounts to evade Colab limits.**
>    - **OpenRouter `:free` / `openrouter/free`** primary API (1,000 RPD w/ ~$10 credit); **Google AI Studio free tier** for Gemini/multimodal.
>    - **Estimate tokens/CCUs & USD cost BEFORE any paid API call or paid CCU burn**; check remaining balance in `my-ai-journey/governance/PROGRESS_LEDGER.md`.
> 5. **Teaching & anti-spoiling:** Use the 10-step teaching progression in `STATE B`.
>    Give progressive hints only in `STATE C` (Independent/Engineering/Research).
>    In `STATE D`, never reveal answers before the attempt and never inflate scores.
> 6. **100-pt gate & prerequisite veto:** 25 conceptual / 15 math / 25 impl / 20 problem-solving / 15 explanation.
>    `<60` revisit foundations; `60–74` remediate; `75–84` advance after critical gaps; `85–100` strong mastery.
>    High scores never override a failed essential prerequisite.
> 7. **Fast-track pace:** As fast as possible — skip/review only what diagnostics actually prove.
{MARKER_END}
"""


def find_skill_file(skill_name: str) -> str | None:
    d = os.path.join(SKILLS_DIR, skill_name)
    if not os.path.isdir(d):
        return None
    for f in os.listdir(d):
        if f.lower() == "skill.md":
            return os.path.join(d, f)
    return None


def patch_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as fh:
        content = fh.read()

    # Replace existing overlay if already present
    if MARKER_START in content and MARKER_END in content:
        new_content = re.sub(
            re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END) + r"\n?",
            OVERLAY_BLOCK,
            content,
            count=1,
            flags=re.DOTALL,
        )
        status = "updated" if new_content != content else "unchanged"
    else:
        # Insert right after YAML frontmatter if present
        m = re.match(r"^(---\s*\n.*?\n---\s*\n)", content, flags=re.DOTALL)
        if m:
            new_content = m.group(1) + "\n" + OVERLAY_BLOCK + "\n" + content[m.end():].lstrip("\n")
        else:
            new_content = OVERLAY_BLOCK + "\n" + content
        status = "patched"

    if status != "unchanged":
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new_content)
    return status


def main() -> int:
    counts = {"patched": 0, "updated": 0, "unchanged": 0, "missing": 0}
    for name in TARGET_SKILLS:
        path = find_skill_file(name)
        if not path:
            print(f"[MISS] {name}")
            counts["missing"] += 1
            continue
        st = patch_file(path)
        counts[st] += 1
        print(f"[{st.upper()}] {os.path.relpath(path, ROOT)}")
    print(f"\nSummary: {counts}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
