#!/usr/bin/env python3
"""
Strip non-Python code implementations under phases/ and normalize lesson
**Languages:** metadata to Python. Safe to re-run after syncing upstream.
"""

from __future__ import annotations

import glob
import os
import re
import shutil

NON_PY_EXTS = ("ts", "jl", "rs")
NON_PY_LABELS = ("TypeScript", "Rust", "Julia", "JavaScript", "Go")


def main() -> None:
    # 1. Remove any code/ts/, code/rs/, code/jl/ subdirectories under phases/
    removed_dirs = 0
    for lang_dir in ("ts", "rs", "jl"):
        for d in sorted(glob.glob(f"phases/*/*/code/{lang_dir}")):
            if os.path.isdir(d):
                shutil.rmtree(d)
                removed_dirs += 1

    # 2. Remove any remaining .ts, .jl, .rs files under phases/
    removed_files = 0
    for ext in NON_PY_EXTS:
        for f in sorted(glob.glob(f"phases/**/*.{ext}", recursive=True)):
            if os.path.isfile(f):
                os.remove(f)
                removed_files += 1

    # 3. Clean up now-empty code/ subdirs (e.g. leftover tests/ with only removed files)
    for root, dirs, files in os.walk("phases", topdown=False):
        if "/code/" in root and not dirs and not files:
            os.rmdir(root)

    # 4. Update **Languages:** frontmatter in docs/en.md
    updated_docs = 0
    for p in sorted(glob.glob("phases/**/docs/en.md", recursive=True)):
        with open(p, "r", encoding="utf-8") as fh:
            text = fh.read()
        new_text = re.sub(
            r"^(\*\*Languages:\*\*\s*)(.+)$",
            lambda m: m.group(1) + "Python"
            if any(k in m.group(2) for k in NON_PY_LABELS)
            else m.group(0),
            text,
            count=1,
            flags=re.MULTILINE,
        )
        if new_text != text:
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(new_text)
            updated_docs += 1

    print(
        f"Python-only cleanup done: removed {removed_dirs} lang dirs, "
        f"{removed_files} non-Python files, updated {updated_docs} docs/en.md files."
    )


if __name__ == "__main__":
    main()
