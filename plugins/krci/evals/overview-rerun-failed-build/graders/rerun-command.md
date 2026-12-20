---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\b(?:pipelinerun|run)\s+rerun\s+["'']?[^\s\-"''][^\s]*)(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

A command in the answer runs the Build run again with `krci pipelinerun rerun <run>` and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
