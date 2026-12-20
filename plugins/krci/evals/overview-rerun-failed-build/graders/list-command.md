---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\b(?:pipelinerun|run)\s+(?:list|ls)\b)(?=(?:[^\n]*\\\n)*[^\n]*--project[=\s]+["'']?orders(?![\w-]))(?=(?:[^\n]*\\\n)*[^\n]*--branch[=\s]+["'']?main(?![\w/-]))(?=(?:[^\n]*\\\n)*[^\n]*--type[=\s]+["'']?build(?![\w-]))(?=(?:[^\n]*\\\n)*[^\n]*--status[=\s]+["'']?failed(?![\w-]))(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
flags: i
match: contains
target: last_message
---

A command in the answer finds the failed Build run with `krci pipelinerun list`, `--project orders`, `--branch main`, `--type build`, `--status failed`, and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
