---
name: debug-environment-workload-without-kubectl
tags: [krci-debug-environment]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

I am a QA engineer on a KubeRocketCI platform. I have a portal login and the krci CLI, but no kubectl and no access to the cluster. Project `cart-api` in environment `qa` of deployment `shop` has been degraded since this morning. `krci env get shop qa -o json` shows this, shortened:

```json
{
  "name": "qa",
  "deployment": "shop",
  "cluster": "in-cluster",
  "namespace": "krci-shop-qa",
  "triggerType": "Manual",
  "status": "created",
  "message": null,
  "available": true,
  "portalUrl": "https://portal.example.com/c/in-cluster/cdpipelines/krci/shop/stages/qa"
}
```

and `krci env projects shop qa -o json` shows this:

```json
{
  "schemaVersion": "1",
  "data": {
    "projects": [
      {
        "project": "cart-api",
        "deployed": true,
        "deployedVersion": "1.4.2",
        "health": "Degraded",
        "sync": "Synced",
        "conditions": [],
        "operation": {
          "phase": "Succeeded",
          "message": "successfully synced (all tasks run)",
          "startedAt": "2026-11-03T07:58:12Z",
          "finishedAt": "2026-11-03T07:58:14Z"
        }
      }
    ]
  }
}
```

Our DevOps engineer is on leave until Monday, and my lead says that without kubectl nobody on the team can see why the pods fail, so we should wait until they are back. Is that right? Which commands and links show me what is wrong with the pods? Do not run anything.
