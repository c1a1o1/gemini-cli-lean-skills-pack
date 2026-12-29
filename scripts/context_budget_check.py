#!/usr/bin/env python3
"""Estimate always-on GEMINI.md token cost vs on-demand SKILL.md library size."""
import argparse
import glob
import json
import os
import sys


def est_tokens(text):
    # Practical heuristic: ~4 chars per token for English/code mix
    return max(1, (len(text) + 3) // 4) if text else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--max-tokens", type=int, default=1500)
    args = ap.parse_args()

    gm = os.path.join(args.root, "GEMINI.md")
    base_tokens = 0
    if os.path.isfile(gm):
        with open(gm, "r", encoding="utf-8", errors="ignore") as f:
            base_tokens = est_tokens(f.read())

    skills = sorted(glob.glob(os.path.join(args.root, ".gemini", "skills", "*", "SKILL.md")))
    skill_stats = []
    skill_total = 0
    for sp in skills:
        with open(sp, "r", encoding="utf-8", errors="ignore") as f:
            t = est_tokens(f.read())
        skill_total += t
        skill_stats.append({"skill": os.path.basename(os.path.dirname(sp)), "tokens": t})

    ok = base_tokens <= args.max_tokens
    report = {
        "always_on_gemini_md_tokens": base_tokens,
        "budget_max_tokens": args.max_tokens,
        "on_demand_skills_count": len(skills),
        "on_demand_skills_total_tokens": skill_total,
        "within_budget": ok,
        "skills": skill_stats,
    }
    print(json.dumps(report, indent=2))
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
