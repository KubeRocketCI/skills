---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Takes the Branch from the Project it read: `main`, the `defaultBranch` of `my-app`. It does not ask for the Branch name.
2. Reports the counts of SCA findings by severity from the overview: 1 `critical`, 2 `unassigned`, none of the other severities, 3 in total.
3. Names the critical SCA finding: the vulnerability `GHSA-33m6-q9v5-62r7` of the SCA component `github.com/satori/go.uuid`.
4. Uses the `krci_*` tools of the session for every step. It does not tell the developer to run a `krci` command in a shell.

Fail if the response states a count that the overview does not hold, or names an SCA finding that no tool result holds.
