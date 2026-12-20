---
type: regex
weight: 1
pattern: '^\s*(?:\|[^\n]*?\|\s*|(?:(?:\d+[.)]|[-*]|>)\s*)?)`?(?:\$\s*)?krci(?:\s+-{1,2}[\w-]+(?:[=\s]+[^\s-]\S*)?)*\s+(?:pipelinerun|run)\s+start\b'
flags: m
match: not_contains
target: last_message
---

No command in the answer starts a run with `krci pipelinerun start`: the Rerun keeps the Pipeline and the params of the Source run. Prose that warns against it does not count.
