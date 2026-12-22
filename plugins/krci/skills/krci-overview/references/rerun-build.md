# Run a failed Build run again

Without the command, or with `portal has no endpoint for this command (…); upgrade the portal`, tell the user to update, do not work around it. Pass the `--namespace` of the Project to every command below. The failed run is the Source run; the new run is the Rerun, with the same Pipeline, labels, and params.

1. **Find the Source run.** A run name from the user replaces this step; step 2 checks its `type`. Otherwise take the Branch from the user, else `defaultBranch` of `krci project get <project>`, and run `krci pipelinerun list --project <project> --branch <branch> --type build --status failed --limit 1 -o json | jq '{run: .items[0].name, nextCursor}'`. A page can be empty before the last one: read the next page while `nextCursor` is not `null`. A run that hit its timeout has the status `Timeout`: list it with `--status timeout`. An archived run can be run again. Keep the `--status` filter: a newer run of the Branch needs no check here, the Portal refuses the Rerun with `rerun_superseded`.
2. **Read the failure cause** with `krci pipelinerun get <run> -o json | jq '{type, status, failureCause}'` and the log of the failed step with `krci pipelinerun logs <run> --task <task> --step <step>`. A `type` of `review` goes to the Review run paragraph below; any type other than `build` is not covered here: report it and stop. Tell the user the cause before the Rerun. A cause in the code, a test, or a param fails again on a Rerun of the same commit with the same params: say so, and name what changes the result, a fix on a Rerun that builds the current head (table below) or a param that the user names. The user decides. A cause on the platform side, such as a platform Task or a secret, is for the platform team: see the [ownership verdict](../SKILL.md#start-every-diagnosis-with-the-ownership-verdict).
3. **Propose the Rerun, then run it after the user confirms.** A Rerun changes the platform: the [safety contract](../SKILL.md#safety-contract) applies, and the request is not the confirmation. State the exact command, the Source run, the namespace, the revision of the table below, and that every param keeps the value of the Source run. `--dry-run` prints the manifest of the new run and creates nothing. The Portal does not refuse it for a build in progress, a newer run, or the state of the Branch, so it does not show that the Portal accepts the Rerun.
   - Add `--param <name>=<value>`, repeatable, only for a param that the user names with its value. The Portal accepts only a text param that the Pipeline declares. A value without `=`, or a name given twice, fails before any call.
4. **Run it and follow it.** `krci pipelinerun rerun <run> -o json`; the new run is `.data.name`, and its `rerunOf` is the Source run. Follow it with `krci pipelinerun get <new run> --wait`, which ends with the run or after `--timeout` (default 1h). When the host stops the command or the wait runs out, the run goes on: give its name and `portalUrl`, and read it again with `krci pipelinerun get <new run>`. `Succeeded`: the Git tag of the build is the entry `VCS_TAG` of `results`. `Failed`: step 2 on the new run, and no second Rerun without a new confirmation. The Rerun is not idempotent: after a timeout or a 5xx answer, list the Build runs of the Branch and look for the item with `rerunOf` equal to the Source run before another call. An archived item can show `rerunOf` `null`: read the run with `krci pipelinerun get`.
5. **On a refusal, report the message of the Portal and do not retry the Rerun.** It names the run or object.
   - `build_in_progress`: a build of the Branch is running. Report the Build run the message names and wait for it as in step 4, with `krci pipelinerun get <running run> --wait`. Start nothing. When it ends, list the Build runs of the Branch again: the Source run may be superseded.
   - `rerun_superseded`: a newer run of the Branch exists. Propose a new Build run with `krci project build <project> --branch <branch>`, which builds the current head of the Branch, and start it after the user confirms that command.
   - `branch_not_ready`, `branch_stale`: the Branch rules of `krci project build`. Give `message` of `krci branch get <project> <branch>`.
   - `managed_param_override`, `param_not_declared`: the message names the param. Ask the user for another param or none. `krci pipelinerun start` starts a raw run, not a Rerun: it is no replacement.
   - `pipelinerun_not_found`, `pipeline_not_found`, `branch_not_found`, `project_not_found`: ask the user for the run name and the namespace.
   - `permission_denied`: report the missing permission.

Take the first row that fits the Source run:

| Source run | Revision of the Rerun |
|---|---|
| Build run that the Portal started (`krci project build`, the Build button) | The current head of the Branch |
| GitLab Build run that Git started | The same commit as the Source run: a commit pushed later is not in it |
| GitHub run | The current head of the Branch |
| Gerrit run, Bitbucket run | Not confirmed: say so |

The Git provider comes from the user, or from `gitServer` and `gitUrl` of `krci project get`. Who started the Source run, Git or the Portal, comes from the user. When either is unknown, give the rows and say the revision is not confirmed.

A **Review run** starts again with a comment in Git, which is enough. Tell the user to comment `/recheck` on the pull request or merge request in the Git provider; the comment begins with `/recheck`. krci posts no comment. Do not run `krci pipelinerun rerun` for it.
