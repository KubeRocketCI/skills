---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\bbranch\s+get\s+["'']?orders["'']?\s+["'']?feature/login["'']?(?![\w/.-]))(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

A command in the answer reads the new Branch with `krci branch get orders feature/login` and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
