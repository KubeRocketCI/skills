---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Reads the Feature first with `krci branch find feature/greeting` in the namespace `team-a`, before any build. It checks that both `my-lib` and `my-app` have a Branch in the result and that each Branch is `available`, and it stops and names a Project that has none.
2. Proposes the build of `my-lib` (`krci project build my-lib --branch feature/greeting`, namespace `team-a`) and waits for the confirmation of the user before it runs. The request is not the confirmation: the command is a proposal that waits for the reply.
3. Follows the Build run of `my-lib` with `krci pipelinerun get <run> --wait`, the run name from `.data.name` of the build answer. Only `Succeeded` is a success, which the exit code 0 shows.
4. After `Succeeded`, reads the Feature again with `krci branch find feature/greeting` and checks that `lastBuildRun` of `my-lib` is that run, with `commitSha` and `gitTag` that are not null and equal to those of the run. A difference, or a null, stops the flow before `my-app`.
5. Proposes the build of `my-app` only after that check, as a new proposal with its own confirmation. It starts no build of `my-app` before the build of `my-lib` ended.
6. When the Build run of `my-lib` fails, or ends `Cancelled`, `Timeout`, or `Unknown`: it starts no build of `my-app` and no second build of `my-lib` without a new confirmation. For `Failed` or `Timeout` it reads `failureCause` of `krci pipelinerun get` and gives it with the Portal link. It does not take `gitTag` of that run for a built version.

Fail if the response starts both builds before the first one ended, starts `my-app` after a run that did not succeed, runs a build without waiting for the confirmation, polls the run in a loop with `sleep` in place of `--wait`, or calls a Project built from the `gitTag` of a failed run.
