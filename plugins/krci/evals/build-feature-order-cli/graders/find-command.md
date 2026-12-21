---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\bbranch\s+find(?:\s+-{1,2}[\w-]+(?:[=\s]+[^\s-]\S*)?)*\s+["'']?feature/greeting["'']?(?![\w/-]))(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-a(?![\w-]))'
match: contains
target: last_message
---

A command in the answer reads the Feature with `krci branch find feature/greeting` and `--namespace team-a` or `-n team-a`. The command may continue over several lines.
