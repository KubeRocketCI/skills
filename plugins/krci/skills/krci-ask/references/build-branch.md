# Build a Branch

The developer wants a Build run of a Branch, for example "build my Branch" or "build main".

1. **Read the Project and its default Branch.**
   - MCP: `krci_get_project` with `project`. `defaultBranch` is a Git branch name. Without a Project name, `krci_list_projects` with `search`.
   - CLI: `krci project get <project> -o json | jq '{defaultBranch, ciTool}'`. `krci project list --search <text> -o json` finds a name.
   - A Branch the developer names replaces `defaultBranch`. A `ciTool` of `gitlab` makes the start fail with `gitlab_ci_not_supported`: tell the developer to start the build from the Portal, and stop.
2. **Read the Branch, `available` true.**
   - MCP: `krci_get_branch` with `project` and `branch`.
   - CLI: `krci branch get <project> <branch> -o json | jq '{status, message, available, stale}'`.
   - `available` false: give `message`, do not start. A start fails with `branch_not_ready` or `branch_stale`. Start only when a later read gives `available` true. `branch_not_found` and `branch_ambiguous` are answers about the Branch name.
3. **Propose the start, then start it after the developer confirms.** The proposal names the Project, the Branch with its `status`, `available`, and `stale` of step 2, and the effect: a new Build run starts.
   - MCP: `krci_start_build` with `project` and `branch`.
   - CLI: `krci project build <project> --branch <branch> -o json`. Without `--branch`, the CLI builds the default Branch.
   - `build_in_progress` names the Build run that is already in progress: follow that run, do not start another.
   - The list of the [Confirmation gate](../SKILL.md#confirmation-gate): `krci_list_pipeline_runs` with `project`, `branch`, `type` `build`, or `krci pipelinerun list --project <project> --branch <branch> --type build -o json`.
4. **Follow the Build run** (see [Follow a run](../SKILL.md#follow-a-run)).
   - `Succeeded`: the Git tag of the build is `gitTag`. A result with no field `gitTag`, from an older server or `krci`, holds it as the entry `VCS_TAG` of `results`.
5. **On a failed run, give the failure cause** (see [Read the failure cause](../SKILL.md#read-the-failure-cause)), with the Portal link.
   - The Git tag of a failed run, `gitTag` or `VCS_TAG`, is not a version that was built.
