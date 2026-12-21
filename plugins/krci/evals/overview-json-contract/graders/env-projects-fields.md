---
type: regex
weight: 1
pattern: '^(?=[\s\S]*\.data\.projects\b)(?=[\s\S]*(?:\.project\b|\{[^}]*\bproject\b))(?=[\s\S]*(?:\.health\b|\{[^}]*\bhealth\b))'
match: contains
target: last_message
---

The answer reads the applications under `.data.projects` and takes the project name from `project` and the health from `health`.
