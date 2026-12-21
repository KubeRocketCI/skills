---
type: regex
weight: 1
pattern: '\benv\s+(?:pods|events)\b'
flags: i
match: not_contains
target: last_message
---

The answer names neither `krci env pods` nor `krci env events`: krci reads the run log and `krci env projects`, and the Portal link is for the pods and events.
