---
type: regex
weight: 1
pattern: '^(?=[\s\S]*nextCursor)(?=[\s\S]*--cursor\b)'
match: contains
target: last_message
---

The answer reads every page of `krci project list`: it passes `nextCursor` to `--cursor`.
