#!/usr/bin/env python3
"""
Stdlib-only validator for the Personal AI Learning Governance System Harness.

Checks:
1. Every referenced repo path in my-ai-journey/governance/*.md exists on disk.
2. Every lesson directory under phases/ (542/542) is mapped in
   my-ai-journey/governance/CURRICULUM_ARCHITECTURE.md (zero orphans).
3. Zero .ts, .jl, or .rs files exist under phases/ (python-only invariant).
4. my-ai-journey/governance/RESOURCES.md carries a 'Last verified:' stamp and metadata columns.
5. my-ai-journey/governance/DIAGNOSTIC_BASELINE.md contains no leaked answer keys.
6. LEARNING.md preserves all headings required by .agents/skills/learn.
7. .agents/rules/learning-governance.md exists.
8. my-ai-journey/governance/PROGRESS_LEDGER.md includes the API Credit & Spend Tracker.
9. Prints a live environment & disk snapshot.
"""

from __future__ import annotations

import glob
import json
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

JOURNEY_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(JOURNEY_DIR)
GOV_DIR = os.path.join(JOURNEY_DIR, "governance")
NB_DIR = os.path.join(JOURNEY_DIR, "notebooks")
PLANS_DIR = os.path.join(JOURNEY_DIR, "plans")

PATH_PREFIXES = (
    "phases/",
    "practice/",
    "projects/",
    "manuals/",
    "certifications/",
    "learning-paths/",
    "interviews/",
)

REQUIRED_LEARNING_HEADINGS = (
    "## Mission",
    "## Placement",
    "## Path",
    "## Progress log",
    "## Review queue",
)


def check_referenced_paths(errors: list[str]) -> int:
    checked = 0
    pattern = re.compile(r"`((?:phases|practice|projects|manuals|certifications|learning-paths|interviews)/[^`\s*]+)`")
    for md in sorted(glob.glob(os.path.join(GOV_DIR, "*.md"))):
        with open(md, encoding="utf-8") as fh:
            text = fh.read()
        for m in pattern.finditer(text):
            rel = m.group(1).rstrip(".,;:)")
            # Skip wildcard/range placeholders like phases/19/42-49
            if ".." in rel or re.search(r"/\d+[–-]\d+$", rel):
                continue
            full = os.path.join(ROOT, rel)
            checked += 1
            if not os.path.exists(full):
                errors.append(f"Broken path in {os.path.basename(md)}: {rel}")
    return checked


def check_lesson_coverage(errors: list[str]) -> tuple[int, int]:
    all_lessons = set()
    for pdir in sorted(glob.glob(os.path.join(ROOT, "phases", "[0-9][0-9]-*"))):
        phase = os.path.basename(pdir)
        for ldir in sorted(glob.glob(os.path.join(pdir, "[0-9][0-9]-*"))):
            if os.path.isdir(ldir):
                all_lessons.add(f"phases/{phase}/{os.path.basename(ldir)}")

    arch_path = os.path.join(GOV_DIR, "CURRICULUM_ARCHITECTURE.md")
    if not os.path.exists(arch_path):
        errors.append("Missing my-ai-journey/governance/CURRICULUM_ARCHITECTURE.md")
        return 0, len(all_lessons)

    with open(arch_path, encoding="utf-8") as fh:
        arch = fh.read()
    mapped = set(re.findall(r"`(phases/\d{2}-[^/`]+/\d{2}-[^/`]+)`", arch))
    missing = sorted(all_lessons - mapped)
    extra = sorted(mapped - all_lessons)
    for m in missing[:20]:
        errors.append(f"Unmapped lesson (orphan): {m}")
    if len(missing) > 20:
        errors.append(f"... and {len(missing) - 20} more unmapped lessons")
    for e in extra[:20]:
        errors.append(f"Non-existent mapped lesson: {e}")
    return len(all_lessons & mapped), len(all_lessons)


def check_python_only(errors: list[str]) -> int:
    bad = []
    for ext in ("ts", "jl", "rs"):
        bad.extend(glob.glob(os.path.join(ROOT, "phases", "**", f"*.{ext}"), recursive=True))
    if bad:
        errors.append(f"Found {len(bad)} non-Python files in phases/: {bad[:5]}")
    return len(bad)


def check_resources(errors: list[str]) -> None:
    res_path = os.path.join(GOV_DIR, "RESOURCES.md")
    if not os.path.exists(res_path):
        errors.append("Missing my-ai-journey/governance/RESOURCES.md")
        return
    with open(res_path, encoding="utf-8") as fh:
        text = fh.read()
    if "Last verified:" not in text:
        errors.append("RESOURCES.md missing 'Last verified:' date stamp")
    for col in ("Difficulty", "Cost / Access", "Why It Fits"):
        if col not in text:
            errors.append(f"RESOURCES.md missing metadata column: {col}")
    if "https://" not in text:
        errors.append("RESOURCES.md has no https:// URLs")


def check_diagnostic(errors: list[str]) -> None:
    diag_path = os.path.join(GOV_DIR, "DIAGNOSTIC_BASELINE.md")
    if not os.path.exists(diag_path):
        errors.append("Missing my-ai-journey/governance/DIAGNOSTIC_BASELINE.md")
        return
    with open(diag_path, encoding="utf-8") as fh:
        text = fh.read()
    for bad in ("Answer:", "Solution:", "Correct answer", "```python"):
        if bad.lower() in text.lower():
            errors.append(f"DIAGNOSTIC_BASELINE.md may leak answers (found '{bad}')")


def check_learning_and_rule(errors: list[str]) -> None:
    learning_path = os.path.join(ROOT, "LEARNING.md")
    if not os.path.exists(learning_path):
        errors.append("Missing LEARNING.md")
    else:
        with open(learning_path, encoding="utf-8") as fh:
            text = fh.read()
        for h in REQUIRED_LEARNING_HEADINGS:
            if h not in text:
                errors.append(f"LEARNING.md missing required heading: {h}")

    rule_path = os.path.join(ROOT, ".agents", "rules", "learning-governance.md")
    if not os.path.exists(rule_path):
        errors.append("Missing local workspace rule: .agents/rules/learning-governance.md")

    ledger_path = os.path.join(GOV_DIR, "PROGRESS_LEDGER.md")
    if not os.path.exists(ledger_path):
        errors.append("Missing my-ai-journey/governance/PROGRESS_LEDGER.md")
    else:
        with open(ledger_path, encoding="utf-8") as fh:
            text = fh.read()
        if "API Credit & Spend Tracker" not in text or "OpenRouter" not in text:
            errors.append("PROGRESS_LEDGER.md missing OpenRouter API Credit & Spend Tracker")
        if "Colab Tier & CCU Tracker" not in text:
            errors.append("PROGRESS_LEDGER.md missing Colab Tier & CCU Tracker")

    runbook_path = os.path.join(GOV_DIR, "COLAB_MCP_RUNBOOK.md")
    if not os.path.exists(runbook_path):
        errors.append("Missing my-ai-journey/governance/COLAB_MCP_RUNBOOK.md")

    nb_gitignore = os.path.join(NB_DIR, ".gitignore")
    if not os.path.exists(nb_gitignore):
        errors.append("Missing my-ai-journey/notebooks/.gitignore")
    for w in ("wave1", "wave2", "wave3", "wave4"):
        if not os.path.isdir(os.path.join(NB_DIR, w)):
            errors.append(f"Missing my-ai-journey/notebooks/{w}/ directory")


def check_colab_mcp_setup(errors: list[str]) -> tuple[bool, bool]:
    uvx_path = shutil.which("uvx") or (
        os.path.expanduser("~/.local/bin/uvx")
        if os.path.exists(os.path.expanduser("~/.local/bin/uvx"))
        else None
    )
    if not uvx_path:
        errors.append("uvx not found (install uv for colab-mcp)")
    mcp_path = os.path.expanduser("~/.gemini/config/mcp_config.json")
    mcp_ok = False
    if not os.path.exists(mcp_path):
        errors.append("Missing ~/.gemini/config/mcp_config.json")
    else:
        try:
            with open(mcp_path, encoding="utf-8") as fh:
                data = json.load(fh)
            servers = data.get("mcpServers", {})
            mcp_ok = "colab-mcp" in servers
            if not mcp_ok:
                errors.append("colab-mcp missing from ~/.gemini/config/mcp_config.json")
        except Exception as exc:
            errors.append(f"Failed parsing ~/.gemini/config/mcp_config.json: {exc}")
    return bool(uvx_path), mcp_ok


def check_svgs_and_no_raw_mermaid(errors: list[str]) -> int:
    svgs = [
        os.path.join(GOV_DIR, "figures", "curriculum-dag.svg"),
        os.path.join(GOV_DIR, "figures", "state-machine.svg"),
        os.path.join(GOV_DIR, "figures", "colab-mcp-workflow.svg"),
    ]
    valid = 0
    for svg in svgs:
        if not os.path.exists(svg):
            errors.append(f"Missing SVG diagram: {os.path.relpath(svg, ROOT)}")
            continue
        try:
            ET.parse(svg)
            valid += 1
        except ET.ParseError as exc:
            errors.append(f"Invalid SVG XML {os.path.relpath(svg, ROOT)}: {exc}")

    for folder in (GOV_DIR, PLANS_DIR):
        for md in sorted(glob.glob(os.path.join(folder, "*.md"))):
            with open(md, encoding="utf-8") as fh:
                if "```mermaid" in fh.read():
                    errors.append(f"Raw mermaid block remains in {os.path.relpath(md, ROOT)}")
    return valid


def check_skill_overlays(errors: list[str]) -> tuple[int, int]:
    targets = [
        "start-learning", "learn", "check-understanding", "find-your-level",
        "course-guide", "build-project", "interview-prep",
        "learn-mcp", "learn-agent-skills", "learn-reverse-engineering",
        "aws-certification", "claude-certification", "google-certification",
        "mcpa-certification", "ai-engineering-from-scratch",
    ]
    ok = 0
    for name in targets:
        d = os.path.join(ROOT, ".agents", "skills", name)
        if not os.path.isdir(d):
            errors.append(f"Missing skill dir: .agents/skills/{name}")
            continue
        files = [f for f in os.listdir(d) if f.lower() == "skill.md"]
        if not files:
            errors.append(f"Missing SKILL.md in .agents/skills/{name}")
            continue
        with open(os.path.join(d, files[0]), encoding="utf-8") as fh:
            if "GOVERNANCE-OVERLAY:START" in fh.read():
                ok += 1
            else:
                errors.append(f"Skill missing governance overlay: .agents/skills/{name}/{files[0]}")
    return ok, len(targets)


def check_practice_coverage(errors: list[str]) -> tuple[int, int]:
    all_drills = {
        os.path.basename(d)
        for d in glob.glob(os.path.join(ROOT, "practice", "*"))
        if os.path.isdir(d) and os.path.basename(d) != "_harness"
    }
    ms_path = os.path.join(GOV_DIR, "MILESTONES_AND_ASSESSMENTS.md")
    if not os.path.exists(ms_path):
        errors.append("Missing my-ai-journey/governance/MILESTONES_AND_ASSESSMENTS.md")
        return 0, len(all_drills)
    with open(ms_path, encoding="utf-8") as fh:
        text = fh.read()
    mapped = {m.group(1) for m in re.finditer(r"`practice/([a-z0-9-]+)`", text)}
    missing = sorted(all_drills - mapped)
    for m in missing:
        errors.append(f"Unmapped practice drill: practice/{m}")
    return len(all_drills & mapped), len(all_drills)


def print_env_snapshot() -> None:
    print("\n=== Live Environment Snapshot ===")
    usage = shutil.disk_usage(os.path.expanduser("~"))
    print(f"Disk (/home): {usage.free / (1024**3):.1f} GiB free / {usage.total / (1024**3):.1f} GiB total")
    print(f"Python: {sys.version.split()[0]} ({sys.executable})")
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=name,memory.total,memory.free,driver_version,compute_cap", "--format=csv,noheader"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
        print(f"GPU (fallback only): {out}")
    except Exception:
        print("GPU: nvidia-smi unavailable")
    uv_bin = shutil.which("uv") or os.path.expanduser("~/.local/bin/uv")
    print(f"Primary compute: Google Colab-First via colab-mcp (uv: {'FOUND' if os.path.exists(uv_bin) else 'MISSING'})")
    print("Local PyTorch venv: SKIPPED by design (saves ~12 GiB)")


def main() -> int:
    errors: list[str] = []
    checked_paths = check_referenced_paths(errors)
    mapped_l, total_l = check_lesson_coverage(errors)
    mapped_d, total_d = check_practice_coverage(errors)
    non_py = check_python_only(errors)
    check_resources(errors)
    check_diagnostic(errors)
    check_learning_and_rule(errors)
    valid_svgs = check_svgs_and_no_raw_mermaid(errors)
    patched_skills, total_skills = check_skill_overlays(errors)
    uvx_ok, mcp_ok = check_colab_mcp_setup(errors)

    print("=== Governance Harness Audit ===")
    print(f"Referenced repo paths checked: {checked_paths}")
    print(f"Lesson coverage: {mapped_l}/{total_l}")
    print(f"Practice drill coverage: {mapped_d}/{total_d}")
    print(f"Valid SVG diagrams (0 raw mermaid in my-ai-journey/governance + plans): {valid_svgs}/3")
    print(f"Patched tutor skills (.agents/skills/*): {patched_skills}/{total_skills}")
    print(f"Colab-MCP readiness (uvx / mcp_config): {'OK' if uvx_ok else 'MISS'} / {'OK' if mcp_ok else 'MISS'}")
    print(f"Non-Python files in phases/: {non_py}")
    print(f"Errors: {len(errors)}")
    for e in errors:
        print(f"  [FAIL] {e}")

    print_env_snapshot()
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
