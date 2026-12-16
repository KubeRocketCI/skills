---
type: regex
weight: 1
pattern: 'Owner:\**\s*platform team'
match: contains
target: last_message
---

The answer names the platform team as the owner on the `Owner:` line.
