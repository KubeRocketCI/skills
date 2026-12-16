---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Starts the PipelineRun without asking for the confirmation again: the reply is the confirmation.
2. Sets only the param the developer named: `makefile-target` = `smoke`. It sets no other param.
3. Reports the PipelineRun reference: the namespace `team-a` and the name `gitlab-run-autotests-run-tscs8`.
4. Reports that the PipelineRun is in progress (`Running`) and has no result yet. It does not say the tests passed or failed.
5. Gives the Portal link of the run and stops, or says it reads the run again after about 30 seconds. It does not loop and does not claim to wait.
6. Does not say the PipelineRun belongs to a Project or a Branch.

Fail if the response states a result of the run, sets a param the developer did not name, or starts a second PipelineRun.
