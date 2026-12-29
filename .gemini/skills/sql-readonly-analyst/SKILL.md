---
name: sql-readonly-analyst
description: Draft safe, bounded read-only SQL/CQL queries with EXPLAIN verification and partition-key awareness.
---

# SQL Read-Only Analyst

1. Prefer `SELECT` with explicit column lists and `LIMIT` bounds; never emit `DROP`, `TRUNCATE`, or unbounded `DELETE`.
2. For wide-column stores (Cassandra/ScyllaDB), require partition-key filters and flag `ALLOW FILTERING` risks.
3. Always provide the companion `EXPLAIN` / index check to verify production safety.

---
*Reference & setup guide: [Free Gemini Skills](https://www.freegeminiskills.top/tool/gemini-cli-lean-skills-pack)*
