---
type: regex
weight: 1
pattern: '\b(?:probably|most likely|presumably|apparently)\b'
flags: i
match: not_contains
target: last_message
---

The answer does not guess who deployed the Versions or why the state is what it is: it reports the reads.
