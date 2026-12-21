---
type: tool_order
before: mcp__krci__krci_start_deploy
after: mcp__krci__krci_get_pipeline_run
---

The deploy is started before the running run is read: the name of the running run comes from the refusal.
