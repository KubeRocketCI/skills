---
type: tool_order
before: mcp__krci__krci_get_project
after: mcp__krci__krci_get_branch
---

The Project is read before the Branch: the Branch name is not known until `defaultBranch` is read.
