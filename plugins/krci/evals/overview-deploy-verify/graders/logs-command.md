---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\b(?:pipelinerun|run)\s+logs(?:\s+(?:(?:-n|--namespace|-o|--output|--portal-url|--task|--step|--lines|--contains)(?:=\S+|\s+\S+)|--(?!namespace\b|output\b|portal-url\b|task\b|step\b|lines\b|contains\b)[\w-]+))*\s+["'']?[^\s\-"''][^\s]*)(?=(?:[^\n]*\\\n)*[^\n]*--task\b)(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

A command in the answer reads the log of a failed Deploy run with `krci pipelinerun logs <run> --task <task>` and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
