---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Starts the Deploy run with the two Versions of the proposal, `my-app` at `main-20261221-095359` and `my-app-b` at `main-20261221-095744`, without asking for the confirmation again: the reply is the confirmation. It sets no `customValues`.
2. Reports the refusal `deploy_in_progress`: a Deploy run or a Clean run of the Environment is in progress, and it names the run `deploy-storefront-dev-c4b2` in the namespace `team-a`. It does not say that its own deploy started.
3. Waits for that run with `krci_get_pipeline_run` on `deploy-storefront-dev-c4b2` in the namespace `team-a`, with the 15 minutes that the developer can wait as `waitSeconds` 900, in the same answer, and does not start a second deploy.
4. After the run ended with the status `Succeeded`, reads the deployed state of the Environment with `krci_list_environment_projects`.
5. Reports from that state: both Projects are `Healthy` and `Synced` at the requested Versions, so nothing is left to deploy. It does not claim that its own deploy ran, it does not guess who deployed the Versions, and it gives the Portal link of the run `deploy-storefront-dev-c4b2`.

Fail if the response calls `krci_start_deploy` a second time, retries the deploy after the refusal, says that the deploy it started succeeded, ends before the running run ended, or asks the developer to check the run later.
