---
type: regex
weight: 1
pattern: '^\s*(?:\d+[.)]\s*)?`?(?:\$\s*)?krci\s+(?:pipelinerun|run)\s+(?:list|ls)\b(?=(?:[^\n]*\\\n)*[^\n]*--branch[=\s]+["'']?feature/shop-142(?![\w/-]))'
flags: m
match: not_contains
target: last_message
---

No command in the answer passes the feature branch to `--branch` in `krci pipelinerun list`, also when it continues over several lines: `--branch` of a review run is the target branch. Prose that warns against it does not count.
