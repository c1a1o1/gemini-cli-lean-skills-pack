# Gemini CLI Lean Skills Pack

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freegeminiskills.top-2563eb)](https://www.freegeminiskills.top)

A **compositional Gemini CLI extension** that prevents `GEMINI.md` context bloat using progressive disclosure: keep global rules lean (<1,500 tokens), offload specialized workflows to `.gemini/skills/*/SKILL.md`, and enforce budget discipline with `scripts/context_budget_check.py`.

> Curated alongside the [Free Gemini Skills Directory](https://www.freegeminiskills.top) — discover verified Gemini CLI extensions, `GEMINI.md` templates, and Workspace automations.

## What's Inside

| Component | Path | Problem Solved |
|---|---|---|
| Extension Manifest | [`gemini-extension.json`](gemini-extension.json) | Valid Gemini CLI extension manifest |
| Lean Global Context | [`GEMINI.md`](GEMINI.md) | Minimal always-on rules keeping baseline prompt cost low |
| Context Budget Checker | [`scripts/context_budget_check.py`](scripts/context_budget_check.py) | Estimates token overhead of `GEMINI.md` vs on-demand skills |
| Long-Context Repo Map | [`.gemini/skills/long-context-repo-map/SKILL.md`](.gemini/skills/long-context-repo-map/SKILL.md) | Maps large monorepos efficiently without noisy dumps |
| Code Reviewer Skill | [`.gemini/skills/code-reviewer/SKILL.md`](.gemini/skills/code-reviewer/SKILL.md) | Severity-ranked diff review for regressions and security |
| Git Commit Writer Skill | [`.gemini/skills/git-commit-writer/SKILL.md`](.gemini/skills/git-commit-writer/SKILL.md) | Semantic commits from active branch diffs |
| SQL Read-Only Analyst | [`.gemini/skills/sql-readonly-analyst/SKILL.md`](.gemini/skills/sql-readonly-analyst/SKILL.md) | Drafts bounded read-only SQL/CQL queries with `EXPLAIN` |

## Quick Install

```bash
gemini extensions install https://github.com/c1a1o1/gemini-cli-lean-skills-pack
```

Or run locally:

```bash
git clone https://github.com/c1a1o1/gemini-cli-lean-skills-pack.git
cd gemini-cli-lean-skills-pack
python3 scripts/validate.py
python3 scripts/context_budget_check.py --max-tokens 1500
```

> **More in this category:** Browse **107+ free GEMINI.md & Rules skills** (860+ total in the directory) on [Free Gemini Skills](https://www.freegeminiskills.top/category/gemini-md-rules).

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Gemini Skills — gemini-cli-lean-skills-pack](https://www.freegeminiskills.top/tool/gemini-cli-lean-skills-pack)
- **Browse Category**: [GEMINI.md & Rules on Free Gemini Skills](https://www.freegeminiskills.top/category/gemini-md-rules)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freegeminiskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Gemini Skills](https://www.freegeminiskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freegeminiskills.top/submit) · [Custom engineering & integrations](https://www.freegeminiskills.top/custom-dev)
