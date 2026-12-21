---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\benv\s+deploy\s+shop\s+dev\b)(?=(?:[^\n]*\\\n)*[^\n]*--version[=\s]+["'']?orders=[^\s"'']+)(?=(?:[^\n]*\\\n)*[^\n]*--version[=\s]+["'']?billing=[^\s"'']+)(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

A command in the answer deploys with `krci env deploy shop dev`, one `--version orders=<version>` and one `--version billing=<version>`, and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
