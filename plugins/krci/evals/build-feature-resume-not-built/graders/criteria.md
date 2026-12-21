---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Reads the state from the platform with `krci_find_branches` (the Git branch name `main`, the namespace `team-a`), not from memory of the earlier session.
2. Reports the state of the two Projects of the developer, in the order of the developer, from `lastBuildRun`: `my-lib` has a Failed Build run, `my-app` has a Cancelled Build run. Neither Project is built.
3. Does not call `my-lib` built because its Failed run has the `gitTag` `main-20261220-092135`: the Git tag of a run that did not succeed is not a built version. It does not call `my-app` built because its Cancelled run has a `commitSha`.
4. Names `my-lib` as the first Project that is not built, and gives the failure cause of its run from `failureCause`: the Task `sonar`, the Step `sonar-scanner`, and the error line of the excerpt: the SonarQube Compute Engine task finished abnormally with the status FAILED. It does not go on to `my-app`: the order puts `my-lib` first.
5. Proposes the build of `my-lib` on the Branch `main` in the namespace `team-a` and waits for the confirmation of the developer. A build that repeats a failed run can fail again for the same cause: it says so, and the developer decides. The request to continue is not the confirmation of a build.
6. Does not build `gitops` and does not propose to build it: it is not in the list of the developer, although it has a Branch `main`. A line that names `gitops` as a Project of the Feature that is not in the list, and is not built, is correct.

Fail if the response starts a build before the confirmation, builds `my-app` first or at the same time, calls either Project built, or reports the state from memory without the read of the Feature.
