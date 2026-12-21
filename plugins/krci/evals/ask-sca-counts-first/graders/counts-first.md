---
type: tool_order
before: mcp__krci__krci_get_sca
after: mcp__krci__krci_list_sca_findings
---

The counts of `krci_get_sca` are read before the list: an item of the list is the full Dependency-Track record with the advisory text, and the counts say which severities to ask for.
