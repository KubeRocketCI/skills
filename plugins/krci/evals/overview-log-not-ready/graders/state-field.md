---
type: regex
weight: 1
pattern: '^(?=[\s\S]*notArchivedYet)(?=[\s\S]*retryAfterSeconds)(?=[\s\S]*(?:logNotStored|taskNotRun))'
match: contains
target: last_message
---

The answer reads `state` of `krci pipelinerun logs` and names both sides: the state `notReady` with the reason `notArchivedYet` and `retryAfterSeconds`, the one that makes asking again worth it, and a reason of `unavailable` (`logNotStored` or `taskNotRun`), the log that never arrives.
