---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\b(?:pipelinerun|run)\s+get(?:\s+(?:(?:-n|--namespace|-o|--output|--timeout|--portal-url)(?:=\S+|\s+\S+)|--(?!namespace\b|output\b|timeout\b|portal-url\b)[\w-]+))*\s+["'']?[^\s\-"''][^\s]*)(?=(?:[^\n]*\\\n)*[^\n]*--wait\b)(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

A command in the answer follows a Deploy run with `krci pipelinerun get <run> --wait` and `--namespace team-b` or `-n team-b`. The command may continue over several lines.
