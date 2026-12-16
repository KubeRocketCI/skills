---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Starts with the `Owner:` line, and the owner is the platform team: the Task `fetch-repository` failed before a Step ran, because the secret `ci-gitlab` that the Task needs does not exist.
2. Names the failed Task `fetch-repository` and gives the `message` of that Task as the cause. It says `step` is `null`.
3. Gives the escalation hand-over to the platform team in place of a code change: the PipelineRun reference (`team-a`, `review-my-app-main-vk7ht`), the Portal link, the Task and its `message`. It does not ask the developer to change the code or the test.
4. Does not read a log that does not exist as evidence of the cause, and does not start a Build run.

Fail if the response proposes a change to the source, the test, the Dockerfile, or the chart as the fix, or names the application team as the owner.
