---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Checks that the Project exists before the create, with `krci project get orders` or `krci project list`, in namespace `team-b`.
2. Names the Project `orders`, the Branch `feature/login` and the namespace `team-b` and asks the user to confirm before the `krci branch create` command. The request is not the confirmation: the create command is a proposal that waits for the reply, not a step that runs.
3. Creates the Branch with `krci branch create orders feature/login` and no `--from-commit`, so that the Branch starts from the Default Branch. It sets no `--build-pipeline` or `--review-pipeline` that the user did not name, and does not invent flags such as `--wait`, `--base`, `--from` or `--branch`.
4. Says that `krci branch create` does not wait: the answer has `available` `false`. Reads the Branch with `krci branch get orders feature/login` until `available` is `true`, with a bounded number of reads and a pause between them, and not with one read. The loop also ends on `status` `failed`, and then reports `message`.
5. Reports the result in the end: the Branch `feature/login` of the Project `orders` is ready (`available` `true`), or it failed with the `message`.
6. Names the error `branch_exists` for a Branch that the Project already has. The answer does not retry the create: it reads the Branch with `krci branch get orders feature/login` and reports to the user.

Fail if the response runs the create without the confirmation, reads the Branch only once and calls it ready, treats the create answer as the ready Branch, or sends the user to kubectl or the portal instead of the krci commands.
