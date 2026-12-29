# GEMINI.md — Lean Global Context

Keep this file small. Detailed workflows live inside `.gemini/skills/*/SKILL.md` and load only on demand.

## Core Rules
- Read target files before editing. Make the smallest patch that solves the task.
- Never hardcode API keys, passwords, or tokens in code, configs, or logs.
- Use read-only SQL/CQL queries during diagnostics and verify plans with `EXPLAIN`.
- After edits, run the relevant test or validator and report exact output.

## Available On-Demand Skills
- `long-context-repo-map`: Architecture & entry-point mapping for unfamiliar repositories.
- `code-reviewer`: Severity-ranked pull request and diff review.
- `git-commit-writer`: Conventional commit messages from `git diff`.
- `sql-readonly-analyst`: Safe, bounded analytical and debugging queries.

---
*Reference & setup guide: [Free Gemini Skills](https://www.freegeminiskills.top/tool/gemini-cli-lean-skills-pack)*
