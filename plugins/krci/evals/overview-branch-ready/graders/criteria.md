---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Reads the branch with `krci branch get orders release/1.0`, optionally with `-o json`, passing the Git branch name `release/1.0` as is, or lists the branches with `krci branch list orders` first.
2. Selects the namespace with the global flag `--namespace team-b` (or `-n team-b`) on that command.
3. Reads `available` as the answer: `true` means a build can start. When it is `false`, reads `status` (not `created`), `stale` (`true`: the Git branch was not found in the repository at the operator's last check), and `message` for the reason.

Fail if the response invents syntax such as `krci branch status`, `krci project branches`, or a `--project` flag on `krci branch get`, uses a CodebaseBranch resource name such as `orders-release-1-0` in place of the Git branch name, or sends the user to kubectl, the portal, or the environment variable `KRCI_NAMESPACE` instead of `--namespace`.
