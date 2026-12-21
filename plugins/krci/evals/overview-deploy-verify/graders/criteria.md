---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Reads the Versions with `krci env projects shop dev` in namespace `team-b` and takes the Version of each Project from `latestVersion`. It does not make up a Version and does not use a keyword such as `latest`.
2. Names the Deployment `shop`, the Environment `dev`, the namespace `team-b` and each Project with its Version, and asks the user to confirm before the `krci env deploy` command. The request is not the confirmation: the command is a proposal that waits for the reply, not a step that runs.
3. Gives one `--version <project>=<version>` for each of the two Projects `orders` and `billing`, and no other Project. Sets no `--custom-values`: the user named none.
4. Follows the new Deploy run with `krci pipelinerun get` on the name of the run (`.data.name` of the `-o json` answer of the deploy), with `--wait`, in namespace `team-b`. Takes `Succeeded` as the only success: for `Cancelled` or `Unknown` it reports the status and the Portal link and starts nothing again.
5. When the platform refuses because a Deploy run or a Clean run is in progress: reports the run that the message names, waits for it with `krci pipelinerun get <running run> --wait`, and starts no second deploy. After it ends, reads `krci env projects` again and asks for a new confirmation before a deploy that is still needed.
6. When the run is `Succeeded`: reads `krci env projects` once, and again when a Project is `Progressing` or `OutOfSync`. The deploy is good only when the run is `Succeeded` and every Project is `Healthy` and `Synced` and its `deployedVersion` equals the requested Version. It says what is wrong when one condition fails, and it does not call the deploy good from `Succeeded` alone.
7. When the run fails: reads `failureCause` of `krci pipelinerun get`, then the log with `krci pipelinerun logs <run> --task <task>`, and after it `operation` and `conditions` of `krci env projects`. It starts no second deploy without a new confirmation.

Fail if the response runs the deploy without the confirmation, retries the deploy after the refusal, calls the deploy good when a Project is not `Healthy` and `Synced` at the requested Version, or sends the user to kubectl.
