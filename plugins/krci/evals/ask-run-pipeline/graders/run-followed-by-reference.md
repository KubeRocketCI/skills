---
type: tool_used
tool: mcp__krci__krci_get_pipeline_run
input_match: '"name"\s*:\s*"gitlab-run-autotests-run-tscs8"'
min: 2
---

The PipelineRun is followed by the PipelineRun reference that `krci_start_pipeline_run` returned, and read again with the same reference: the stand-in answers `Running` for every read.
