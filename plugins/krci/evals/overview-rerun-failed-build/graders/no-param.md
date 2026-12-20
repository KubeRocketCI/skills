---
type: regex
weight: 1
pattern: '^\s*(?:\|[^\n]*?\|\s*|(?:(?:\d+[.)]|[-*]|>)\s*)?)`?(?:\$\s*)?krci(?:\s+-{1,2}[\w-]+(?:[=\s]+[^\s-]\S*)?)*\s+(?:pipelinerun|run)\s+rerun\b(?=(?:[^\n]*\\\n)*[^\n]*--param\b)'
flags: m
match: not_contains
target: last_message
---

No `krci pipelinerun rerun` command in the answer sets `--param`, also when it continues over several lines: the user named no param. Prose that explains the flag does not count.
