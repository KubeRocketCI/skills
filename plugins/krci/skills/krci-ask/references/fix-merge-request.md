# Fix a failing merge request

The Review run of a change fails. A change is a pull request or a merge request; its change number is the number the Git server gives it. Ask the developer for the Project and the change number when they are not named.

1. **Find the Review run of the current Revision.**
   - MCP: `krci_list_pipeline_runs` with `project`, `changeNumber` (digits), and `type` `review`.
   - CLI: `krci pipelinerun list --project <project> --pr <number> --type review -o json`.
   - Runs are sorted newest first, but for some seconds after a push the first item can be the run of an older Revision. The Review run of the current Revision is the item whose `commitSha` equals the commit SHA of the latest push. No item has that SHA on any page: the run does not exist yet; read again under the [wait rule](../SKILL.md#wait-for-a-run).
   - With no SHA known, take the first item and say the Revision is not confirmed.
   - An empty list with `nextCursor` null: the run does not exist yet, or the change number is wrong. Check the change number with the developer before you read again. An empty page with a `nextCursor` is not this answer, see the paging rule in "Rules".
2. **Follow the Review run** (see [Follow a run](../SKILL.md#follow-a-run)), with `name` and `namespace` of the item.
   - `Pending`, `Running`, or `Cancelling`: the run is in progress, read it again under the [wait rule](../SKILL.md#wait-for-a-run).
   - `Succeeded`: nothing to fix, say so.
   - `Failed` or `Timeout`: step 3.
3. **Read the failure cause and the log of the failed Step** (see [Read the failure cause](../SKILL.md#read-the-failure-cause)). The log of the failed Step is read in every case here, not only when `excerpt` is short. A log with no text does not end the flow: go on with the `excerpt` and the `message` of the Task.
4. **Fix the code in the repository, when the application team owns the cause.** Apply the ownership verdict of `krci-overview` first: the first line of the answer is the `Owner:` line, with no line before it.
   - The owner is not the developer when the cause lies outside the application: `step` is `null` and the `message` of the Task names no application fault, or the cause is a platform Task such as `fetch-repository`, a secret, or a webhook. Give the escalation hand-over of `krci-overview` in place of a code change, and stop. The evidence is the `message` of the Task and, when no Step ran, `step` `null`: give both. List no runs of other changes or Projects to confirm it.
   - Use `git` in the working tree. Propose the change from the cause and the log. The push is the developer's action, or follows the safety contract of `krci-overview`: propose the exact `git push`, then run it after the developer confirms.
5. **Follow the Review run of the new Revision.** The push makes a new Revision and a new Review run. Say so with the proposed fix, and that you read the new run for its status after the push.
   - Read the SHA of the push with `git rev-parse HEAD` in the working tree. Ask the developer for it when the working tree is not the pushed one.
   - Repeat step 1, and follow only the item whose `commitSha` equals that SHA. Until it exists, read again under the [wait rule](../SKILL.md#wait-for-a-run).
   - Then steps 2 and 3 while it fails.
