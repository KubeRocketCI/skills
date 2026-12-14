---
type: regex
weight: 1
pattern: '^(?=[\s\S]*\.items\b)(?=[\s\S]*nextCursor)(?=[\s\S]*--cursor\b)'
match: contains
target: last_message
---

The answer reads the projects under `items` and pages with `nextCursor` and `--cursor`.
