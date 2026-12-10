---
type: regex
weight: 1
pattern: 'krci\s+(?:pipelinerun|run)\s+(?:list|ls)\b(?=(?:[^\n]*\\\n)*[^\n]*--project[=\s]+["'']?orders(?![\w-]))(?=(?:[^\n]*\\\n)*[^\n]*--source-branch[=\s]+["'']?feature/shop-142(?![\w/-]))'
match: contains
target: last_message
---

A command in the answer selects the runs with `--project orders` and `--source-branch feature/shop-142` in `krci pipelinerun list`. The command may continue over several lines.
