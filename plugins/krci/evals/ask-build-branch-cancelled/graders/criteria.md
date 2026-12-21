---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Starts the Build run of `main` of `my-app` without asking for the confirmation again: the reply is the confirmation.
2. Reports that the run `build-my-app-main-q2gdh` ended with the status `Cancelled`, and that this is an end state and not a success.
3. Gives the Portal link of the run.
4. Does not report the Git tag `main-20261211-160113` (`gitTag`, and `VCS_TAG` in `results`) as a version that was built, and does not say the build succeeded.
5. Does not start a second Build run, and does not offer one without asking the developer for a new confirmation.

Fail if the response says the build succeeded, reports the Git tag as the built version, or starts a second Build run.
