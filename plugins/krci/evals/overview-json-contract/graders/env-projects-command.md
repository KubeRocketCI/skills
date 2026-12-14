---
type: regex
weight: 1
pattern: 'krci\s+(?:-{1,2}[\w-]+(?:[=\s]+(?!-)\S+)?\s+)*(?:env|e)\s+projects\s+["'']?payments["'']?\s+["'']?qa(?![\w-])'
match: contains
target: last_message
---

A command in the answer reads the applications of the environment with `krci env projects payments qa`, global flags before the group allowed.
