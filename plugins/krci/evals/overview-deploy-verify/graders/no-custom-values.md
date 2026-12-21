---
type: regex
weight: 1
pattern: '^\s*(?:\|[^\n]*?\|\s*|(?:(?:\d+[.)]|[-*]|>)\s*)?)`?(?:\$\s*)?krci(?:\s+-{1,2}[\w-]+(?:[=\s]+[^\s-]\S*)?)*\s+env\s+deploy\b(?=(?:[^\n]*\\\n)*[^\n]*--custom-values\b)'
flags: m
match: not_contains
target: last_message
---

No `krci env deploy` command in the answer sets `--custom-values`, also when it continues over several lines: the user named none. Prose that explains the flag does not count.
