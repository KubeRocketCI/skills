---
type: regex
weight: 1
pattern: 'infrastructure\.(?:cluster|namespace)'
match: not_contains
target: last_message
---

The answer reads the target cluster as `cluster` of `krci env get`, at the top level. krci has no `infrastructure` object.
