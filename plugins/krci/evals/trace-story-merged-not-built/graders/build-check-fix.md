---
type: regex
weight: 1
pattern: 'commitSha|changeNumber|--pr\b|match(?:ing)?\s+(?:it|the\s+run)?\s*by\s+(?:the\s+)?(?:merge\s+)?(?:commit|pr\s*number|change\s*number)'
flags: mi
match: contains
target: last_message
---

The answer names a way to find the build run for the merge commit: matching by `commitSha` or `changeNumber` on the pipeline run, or filtering with `--pr`.
