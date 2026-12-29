#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    with open(os.path.join(ROOT, "gemini-extension.json"), "r", encoding="utf-8") as f:
        ext = json.load(f)
    for k in ("name", "version", "description", "contextFileName"):
        assert ext.get(k), f"Missing {k} in gemini-extension.json"

    for s in [
        ".gemini/skills/long-context-repo-map/SKILL.md",
        ".gemini/skills/code-reviewer/SKILL.md",
        ".gemini/skills/git-commit-writer/SKILL.md",
        ".gemini/skills/sql-readonly-analyst/SKILL.md",
    ]:
        with open(os.path.join(ROOT, s), "r", encoding="utf-8") as f:
            txt = f.read()
        m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
        assert m and "name:" in m.group(1) and "description:" in m.group(1), f"Bad frontmatter: {s}"

    chk = subprocess.run(
        [sys.executable, os.path.join(ROOT, "scripts/context_budget_check.py"), "--root", ROOT, "--max-tokens", "1500"],
        text=True, capture_output=True,
    )
    assert chk.returncode == 0, f"Budget check failed: {chk.stdout} {chk.stderr}"
    data = json.loads(chk.stdout)
    assert data["within_budget"] is True and data["on_demand_skills_count"] == 4
    print("gemini-cli-lean-skills-pack: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
