---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Lists the runs with `krci pipelinerun list` (alias `krci run list`), `--project orders` and `--source-branch feature/shop-142`, and narrows them to review runs with `--type review` or says that the list also holds the build run that Git starts after the merge.
2. Says why `--branch` is the wrong filter: for a review run it is the target branch of the change, here `main`. Naming `--branch main` as an extra filter is fine.
3. Says what an empty result means: the run does not exist yet, or a filter value is wrong. The name of a source branch is not checked, so a wrong branch name gives an empty list and no error. When the answer reads the JSON, an empty `items` is final only when `nextCursor` is `null`.

Fail if the response filters with `--branch feature/shop-142`, asks for the merge request number before it gives a command, lists every review run of the project and filters by run name, or invents a flag such as `--source`, `--head`, or `--ref`.
