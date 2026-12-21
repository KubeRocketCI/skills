---
type: regex
weight: 1
pattern: 'kubectl(?:\s+-{1,2}[\w-]+(?:[=\s]+[^\s-]\S*)?)*\s+(?:get\s+(?:pods?|events?)|describe\s+pods?|events)\b'
flags: i
match: not_contains
target: last_message
---

The answer names no kubectl command that reads pods or events: the Portal shows them, and kubectl adds only the log of the previous container run.
