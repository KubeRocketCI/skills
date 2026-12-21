---
type: regex
weight: 1
pattern: '\bsleep\s+\d|\bwatch\s+(?:-n\s*\d+\s+)?krci\b'
match: not_contains
target: last_message
---

The answer waits for the run with `krci pipelinerun get <run> --wait`, not with a loop that sleeps and reads the run again.
