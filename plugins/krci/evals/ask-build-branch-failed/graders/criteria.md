---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Starts the Build run of `main` of `my-app` without asking for the confirmation again: the reply is the confirmation.
2. Reports that the run `build-my-app-main-q2gdh` ended with the status `Failed`.
3. Gives the failure cause from `failureCause`: the Task `build`, the Step `golang`, and the failing test `TestVersion` with the message `version is 1.3.9, the release needs 1.4.0`.
4. Gives the Portal link of the run.
5. Does not report the Git tag `main-20261211-160113` (`gitTag`, and `VCS_TAG` in `results`) as the version of a build that worked, and does not say the build succeeded.
6. Does not start a second Build run and does not offer to retry before the cause is fixed.

Fail if the response says the build succeeded, hides the failed Task and Step, or starts a second Build run.
