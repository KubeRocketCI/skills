---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\benv\s+projects\s+shop\s+dev\b)(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

A command in the answer reads the Versions and the deployed state with `krci env projects shop dev` and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
