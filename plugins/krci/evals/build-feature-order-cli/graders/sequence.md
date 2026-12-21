---
type: regex
weight: 2
pattern: 'branch\s+find[\s\S]*?\bbuild\s+my-lib\b[\s\S]*?--wait\b[\s\S]*?branch\s+find[\s\S]*?\bbuild\s+my-app\b'
match: contains
target: last_message
---

The commands come in the order of the flow: the Feature read, the build of `my-lib`, the wait for its run, the Feature read again, and only then the build of `my-app`. A build of `my-app` that comes before the wait for the run of `my-lib` does not match.
