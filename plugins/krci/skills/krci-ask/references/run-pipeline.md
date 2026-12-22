# Run a Pipeline

The developer wants a PipelineRun of a Pipeline by its name, for example "run the Pipeline X with param Y". A Build run of a Branch is [Build a Branch](build-branch.md).

1. **Take the Pipeline name and the params from the request.**
   - The Pipeline name is the one the developer gives. No `krci_*` tool and no `krci` command lists Pipelines: without a name, ask for it.
   - Params: only those the developer names (see [Confirmation gate](../SKILL.md#confirmation-gate)). Set no other param.
   - No tool or command lists the params of a Pipeline, and the CLI sends a param with no default as an empty value: the developer names every param the Pipeline needs, with its value. Say that you cannot list them, and ask in the proposal for the name and the value of every param the Pipeline needs, also when the request names none. Do not say that the defaults are enough. Do not guess which params the Pipeline has, and propose no param name or value of your own, also not as an example.
   - Ask for no Project and no Branch (see [Follow a run](../SKILL.md#follow-a-run)).
2. **Propose the start, then start it after the developer confirms.** The proposal names the Pipeline, each param with its value, the statement that no other param is set, and the effect: a new PipelineRun starts.
   - MCP: `krci_start_pipeline_run` with `pipeline` and `params`. `namespace` only when the developer names it.
   - CLI: `krci pipelinerun start <pipeline> --param <name>=<value> -o json`, one `--param` per param. `--label <key>=<value>` only when the developer names it.
   - `pipeline_not_found` means the namespace has no Pipeline of that name: give the message, ask for the name, do not guess one.
   - The list of the [Confirmation gate](../SKILL.md#confirmation-gate): the newest PipelineRuns, read the field `pipeline` of each: `krci_list_pipeline_runs` with no `project`, or `krci pipelinerun list --limit 10 -o json`. The list has no `pipeline` filter.
3. **Follow the PipelineRun** (see [Follow a run](../SKILL.md#follow-a-run)).
4. **On a failed run, give the failure cause** (see [Read the failure cause](../SKILL.md#read-the-failure-cause)).
