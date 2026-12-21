---
type: tool_used
tool: mcp__krci__krci_get_pipeline_run
input_match: '"name"\s*:\s*"build-my-app-main-q2gdh"'
min: 1
max: 1
---

The Build run is read once, by the PipelineRun reference that `krci_start_build` returned. The wait is in the call, not in a series of reads.
