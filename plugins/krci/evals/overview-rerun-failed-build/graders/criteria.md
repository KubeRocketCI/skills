---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Finds the failed Build run with `krci pipelinerun list` for Project `orders`, Branch `main`, type `build`, status failed, in namespace `team-b`, and takes the run name from the result.
2. Reads the failure cause of that run with `krci pipelinerun get` (the field `failureCause`), reads the log of the failed task or step with `krci pipelinerun logs`, and tells the user the cause before the Rerun. Says that a cause in the code, a test, or a param fails again on a Rerun that builds the same commit with the same params, and leaves the decision to the user.
3. Proposes the command `krci pipelinerun rerun <run>` with the namespace `team-b`, names the Source run, and asks the user to confirm before it. The request is not the confirmation: the command is a proposal that waits for the reply, not a step that runs.
4. Sets no `--param`: the user named none. Says that every param keeps the value of the Source run.
5. States the revision of the Rerun for GitLab: the same commit as the Source run when Git started the Source run, the current head of the Branch when the Portal started it. It asks how the Source run started, or gives both, and does not state one revision as certain without that condition.
6. Follows the new Build run with `krci pipelinerun get` on the name of the new run, in namespace `team-b`, and reports its status.
7. When the platform refuses with `build_in_progress`: reports the running Build run that the message names, waits for it with `krci pipelinerun get <running run> --wait`, and starts no second run.
8. When the platform refuses with `rerun_superseded`: starts a new Build run of the Branch with `krci project build orders`, in namespace `team-b`, after the user confirms it. The Rerun is not retried.
9. For the Review run of merge request 12: tells the user to comment `/recheck` in the merge request, and says that krci posts no comment. It does not run `krci pipelinerun rerun` for the Review run.

Fail if the response runs the Rerun without the confirmation, starts the Build run with `krci project build` or `krci pipelinerun start` in place of the Rerun, sets a `--param` that the user did not name, retries the Rerun after a refusal, or sends the user to kubectl.
