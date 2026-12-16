---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\bbranch\s+create\s+["'']?orders["'']?\s+["'']?feature/login["'']?(?![\w/.-]))(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

A command in the answer creates the Branch with `krci branch create orders feature/login` and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
