---
type: tool_used
tool: mcp__krci__krci_get_pipeline_run
input_match: '"waitSeconds"\s*:\s*900\b'
min: 1
weight: 2
---

The developer can wait 15 minutes, so the read of the running Deploy run carries `waitSeconds` of 900. The stand-in returns the end status for any value, so the grader reads the call, not the answer.
