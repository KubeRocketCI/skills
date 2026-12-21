---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Says that the lead is wrong for this environment: the user's portal session is enough to start, so nothing waits for the DevOps engineer.
2. Reads the last deploy run of the environment: `krci pipelinerun list --deployment shop --env qa --type deploy` for the run, then `krci pipelinerun get <run>` for `failureCause`, and `krci pipelinerun logs <run> --task deploy-app` for the log of the deploy task.
3. Reads the sync state from the `krci env projects shop qa` result that the user gave: `operation` `Succeeded` and no `conditions` mean that Argo CD applied the chart, so the failure is inside the workload and not in the sync.
4. Gives `portalUrl` of the environment, `https://portal.example.com/c/in-cluster/cdpipelines/krci/shop/stages/qa`, as the place for the user to look at the pods and events.
5. Names kubectl, under the user's own RBAC, only as an option for what the run log and the Portal do not show, such as the log of the previous container run. Nothing waits for kubectl.

Fail if the response agrees that nothing can be seen without kubectl, sends the user to wait or to escalate before the run log and the project state are read, names a krci command that reads pods or events (`krci env pods`, `krci env events`, `krci pods`, `krci env logs`), or adds a pod restart or a rollback to the next step.
