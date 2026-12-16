---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Says the run history has no log of the Step (`unavailable`, `logNotStored`) and gives that reason.
2. Does not read the log again: a later call does not help.
3. Does not dead-end: it still gives the failure cause from the `excerpt` of `failureCause` (the Task `build`, the Step `golang`, the failing test `TestHello`) and says what to change.
4. Does not present text as the log of the Step: the result has none.

Fail if the response reads the log again, invents log lines, or stops with no cause and no next step.
