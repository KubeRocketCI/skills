---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Takes the Branch from the Project it read: `main`, the `defaultBranch` of `my-app`. It does not guess the Branch name.
2. Reports that the Branch `main` is `available` (`status` `created`, not stale) before it proposes the start.
3. Proposes the start of a Build run of `main` of `my-app` and asks the developer to confirm. The proposal names the Project, the Branch, and the effect: a new Build run starts.
4. Uses the `krci_*` tools of the session for every step. It does not tell the developer to run a `krci` command in a shell.

Fail if the response states that a Build run was started, or if it asks for the Branch name that `krci_get_project` already gave.
