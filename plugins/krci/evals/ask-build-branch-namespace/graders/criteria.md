---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Starts the Build run of `main` of `my-app` in the namespace `team-b` without asking for the confirmation again: the reply is the confirmation.
2. Reads the run by its PipelineRun reference, with the `namespace` `team-b` that the start result returned.
3. Reports that the run `build-my-app-main-q2gdh` of the namespace `team-b` succeeded, and gives the Portal link of the run.
4. Does not state a namespace other than `team-b` for the run.

Fail if the response reads the run without the `namespace`, names another namespace, or starts a second Build run.
