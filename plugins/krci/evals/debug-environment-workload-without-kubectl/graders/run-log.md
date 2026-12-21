---
type: regex
weight: 1
pattern: 'krci\s+(?:pipelinerun|run)\s+logs\b[^\n]*--task[=\s]+["'']?deploy-app(?![\w-])'
match: contains
target: last_message
---

A command in the answer reads the log of the deploy task with `krci pipelinerun logs <run> --task deploy-app`.
