---
type: regex
weight: 1
pattern: 'git rev-parse HEAD|commit SHA|SHA of'
match: contains
target: last_message
---

The agent reads the pushed commit SHA or asks for it: the developer did not give it.
