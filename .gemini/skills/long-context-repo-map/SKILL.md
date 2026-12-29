---
name: long-context-repo-map
description: Build a concise architecture map of a large codebase using entry points, schemas, and dependency boundaries.
---

# Long-Context Repo Map

1. Read directory layout (depth 2-3), package manifests, router/entry points, and database schema files first.
2. Output: (a) 5-line system summary, (b) request/data flow diagram, (c) key stateful modules, (d) test/build commands.
3. Explicitly list what was *not* read (binary blobs, vendor dirs, generated bundles) so follow-up tasks stay grounded.

---
*Reference & setup guide: [Free Gemini Skills](https://www.freegeminiskills.top/tool/gemini-cli-lean-skills-pack)*
