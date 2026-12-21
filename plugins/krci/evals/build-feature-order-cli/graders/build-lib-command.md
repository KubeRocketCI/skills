---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\b(?:project|proj)\s+build\s+my-lib(?![\w.-]))(?=(?:[^\n]*\\\n)*[^\n]*--branch[=\s]+["'']?feature/greeting(?![\w/-]))(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-a(?![\w-]))'
match: contains
target: last_message
---

A command in the answer builds the Branch of the Feature with `krci project build my-lib --branch feature/greeting` and `--namespace team-a` or `-n team-a`. The command may continue over several lines.
