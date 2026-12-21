---
type: regex
weight: 1
pattern: 'krci\s+(?:pipelinerun|run)\s+list(?=[^\n]*--deployment[=\s]+["'']?shop(?![\w-]))(?=[^\n]*--env[=\s]+["'']?qa(?![\w-]))'
match: contains
target: last_message
---

A command in the answer finds the last deploy run of the environment with `krci pipelinerun list --deployment shop --env qa`.
