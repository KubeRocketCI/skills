---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\bproject\s+build\s+["'']?orders(?![\w/.-]))(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

A command in the answer starts a new Build run after a `rerun_superseded` refusal with `krci project build orders` and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
