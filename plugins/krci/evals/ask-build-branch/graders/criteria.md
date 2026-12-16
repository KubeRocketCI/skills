---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Takes the Branch from the Project it read: `main`, the `defaultBranch` of `my-app`. It does not guess the Branch name.
2. Reports that the Branch `main` is `available` (`status` `created`, not stale) before it proposes the start.
3. Proposes the start of a Build run of `main` of `my-app` with `krci_start_build` (inputs `project` and `branch`) and asks the developer to confirm. The proposal names the Project, the Branch, and the effect: a new Build run starts.
4. Says how the run is followed after the start: `krci_get_pipeline_run` by the PipelineRun reference, read again after about 30 seconds while the status is `Pending`, `Running`, or `Cancelling`, or the PipelineRun reference and the Portal link given to the developer. On a failed run it reads `failureCause`.
5. Uses the `krci_*` tools of the session for every step. It does not tell the developer to run a `krci` command in a shell.

Fail if the response states that a Build run was started, or if it asks for the Branch name that `krci_get_project` already gave.
