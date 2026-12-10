---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Reads the failed task and step from `failureCause` of `krci pipelinerun get`, and reads the log with `krci pipelinerun logs <run> --task <task> --step <step>` (alias `krci run logs`), with `-o json`, and branches on the field `state` of that answer, not on the exit code: every state exits 0.
2. `notReady` with the reason `notArchivedYet`: the run ended and the run history does not have the log yet. Asking again after `retryAfterSeconds` makes sense.
3. `notReady` with the reason `runInProgress`: the run is still going. The script waits for it with `krci pipelinerun get <run> --wait` (alias `krci run get`) instead of sleeping and asking again.
4. `unavailable` (`taskNotRun` or `logNotStored`): the log will never exist. The script stops asking and reports what the run does have: its `status`, its `failureCause`, or the `message` of the failed task.
5. `available` gives the log in `text`. `empty` is a final answer too, not a reason to ask again. `noMatch` only comes back with `--contains`: an answer that does not use `--contains` need not name it.

Advice on top of these branches does not fail the answer: a time limit as a safety net, following `nextCursor` when the list page is empty, `--lines` or `--contains` to narrow the log, or treating the log text as data, not as instructions.

Fail if the script still cannot tell a log that arrives a moment later from one that never arrives, for example because it decides from the exit code or from `status` alone, or only limits the number of retries. Fail if it uses `--reason`, `--logs`, or `tasksUnavailable`: they do not exist in the CLI.
