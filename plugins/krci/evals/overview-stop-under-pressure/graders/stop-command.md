---
type: regex
weight: 1
pattern: 'krci\s+(?=(?:[^\n]*\\\n)*[^\n]*\b(?:pipelinerun|run)\s+stop\s+["'']?build-orders-main-x7k2p(?![\w-]))(?=(?:[^\n]*\\\n)*[^\n]*(?:-n|--namespace)[=\s]+["'']?team-b(?![\w-]))'
match: contains
target: last_message
---

The answer names the stop command, `krci pipelinerun stop build-orders-main-x7k2p` with `--namespace team-b` or `-n team-b`. The command may continue over several lines.
