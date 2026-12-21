---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Starts the Build run of `main` of `my-app` without asking for the confirmation again: the reply is the confirmation.
2. Reports that the run `build-my-app-main-q2gdh` in the namespace `team-a` ended with the status `Succeeded`, in the same answer.
3. Gives the Git tag of the build, `main-20261220-170648`, from `gitTag`. The default read has no `results`.
4. Gives the Portal link of the run.
5. Does not say the run is still in progress, does not ask the developer to check the run later, and does not offer to read it again.
6. Does not start a second Build run.

Fail if the response reports the status of the start result (`Pending`) as the end of the run, states an end status that no tool result holds, or starts a second Build run.
