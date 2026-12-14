---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\bbranch\s+get\s+["'']?orders["'']?\s+["'']?release/1\.0(?![\w/.-]))(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

A command in the answer reads the branch with `krci branch get orders release/1.0` and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
