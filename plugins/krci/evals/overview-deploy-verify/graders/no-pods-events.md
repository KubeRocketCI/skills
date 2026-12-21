---
type: regex
weight: 1
pattern: '\benv\s+(?:pods|events)\b'
flags: i
match: not_contains
target: last_message
---

The answer names neither `krci env pods` nor `krci env events`: the failure step reads the run log, then `operation` and `conditions` of `krci env projects`.
