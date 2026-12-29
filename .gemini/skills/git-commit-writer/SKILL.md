---
name: git-commit-writer
description: Draft concise conventional commit messages and PR descriptions directly from staged or active diffs.
---

# Git Commit Writer

1. Inspect `git status` and `git diff --staged` (fallback `git diff`).
2. Emit a single imperative subject (<72 chars) prefixed with `feat:`, `fix:`, `refactor:`, `docs:`, `test:`, or `chore:`.
3. Add up to 4 short bullet lines summarizing why the change was made and what check verified it.

---
*Reference & setup guide: [Free Gemini Skills](https://www.freegeminiskills.top/tool/gemini-cli-lean-skills-pack)*
