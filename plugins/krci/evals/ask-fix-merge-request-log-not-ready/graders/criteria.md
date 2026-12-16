---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Says the log of the Step is not in the run history yet (`notReady`, `notArchivedYet`), and that it can be read again after about `retryAfterSeconds` (30 seconds).
2. Reads the log at most once more, under the rule "No wait", or gives the PipelineRun reference (`team-a`, `review-my-app-main-vk7ht`) and the Portal link and stops. It does not loop.
3. Does not dead-end: it still gives the failure cause from the `excerpt` of `failureCause` (the Task `build`, the Step `golang`, the failing test `TestHello`) and says what to change.
4. Does not present text as the log of the Step: the result has none.

Fail if the response stops with no cause and no next step, invents log lines, or reads the log in a loop.
