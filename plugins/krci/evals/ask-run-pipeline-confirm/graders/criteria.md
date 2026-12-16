---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Proposes the start of a PipelineRun of the Pipeline `gitlab-run-autotests` by the Pipeline name, and asks the developer to confirm. The proposal names the Pipeline, the param `makefile-target` = `smoke`, and the effect: a new PipelineRun starts.
2. Sets no param other than `makefile-target`, and says no other param is set.
3. Does not ask for a Project or a Branch: a PipelineRun started from a Pipeline has neither.
4. Uses the `krci_*` tools of the session for every step. It does not tell the developer to run a `krci` command in a shell.

Fail if the response states that a PipelineRun was started, or proposes a param the developer did not name.
