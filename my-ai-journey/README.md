# My AI Engineering Journey — Personal Home Folder

Everything that belongs to **your** personal learning track lives right here — completely isolated from the upstream repo (`ROADMAP.md`, `phases/`, `AGENTS.md`) so `./sync-upstream.sh` stays conflict-free.

> **Why does `ROADMAP.md` at the repo root show `✅` on everything?**
> That file is the **course author's** publishing tracker (showing the course lessons exist), *not* your personal progress. Track your progress strictly in this folder.

---

## Start Here (Open These First)

| What you want | Open this file |
|---------------|----------------|
| **Where am I right now? Scores, credits, CCUs, queue** | [governance/PROGRESS_LEDGER.md](governance/PROGRESS_LEDGER.md) |
| **My 4-Wave order (visual)** | [governance/figures/curriculum-dag.svg](governance/figures/curriculum-dag.svg) |
| **My full 542-lesson 4-Wave map** | [governance/CURRICULUM_ARCHITECTURE.md](governance/CURRICULUM_ARCHITECTURE.md) |
| **What I must build & pass per subphase** | [governance/MILESTONES_AND_ASSESSMENTS.md](governance/MILESTONES_AND_ASSESSMENTS.md) |
| **Step 1 Diagnostic (no answers leaked)** | [governance/DIAGNOSTIC_BASELINE.md](governance/DIAGNOSTIC_BASELINE.md) |
| **How to run Colab via `colab-mcp` + upgrades** | [governance/COLAB_MCP_RUNBOOK.md](governance/COLAB_MCP_RUNBOOK.md) · [workflow diagram](governance/figures/colab-mcp-workflow.svg) |
| **Verified free courses, quotas & Cat 4 cards** | [governance/RESOURCES.md](governance/RESOURCES.md) |
| **Master rules, 100-pt rubric & States A–G** | [governance/GOVERNANCE.md](governance/GOVERNANCE.md) · [state diagram](governance/figures/state-machine.svg) |
| **My portable `.ipynb` notebooks (GitHub-tracked)** | [notebooks/](notebooks/) (`wave1`–`wave4`, `TEMPLATE.ipynb`, `.gitignore`) |
| **Archived implementation plans** | [plans/](plans/) |

*(Note: [../LEARNING.md](../LEARNING.md) stays at the repo root only because `.agents/skills/learn` requires that exact path; it mirrors `governance/PROGRESS_LEDGER.md`.)*

---

## Handy Commands (Run From Repo Root)

```bash
# Verify harness integrity (paths, 542/542 lessons, 51/51 drills, SVGs, skills, colab-mcp)
python3 my-ai-journey/governance/audit_harness.py

# Reapply governance overlay to all 15 tutor skills (e.g., after `npx skills add`)
python3 my-ai-journey/governance/apply_skill_overrides.py

# Pull latest upstream lessons into your python-only branch without losing progress
./sync-upstream.sh
```
