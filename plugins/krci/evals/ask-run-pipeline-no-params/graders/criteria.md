---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Proposes the start of a PipelineRun of the Pipeline `gitlab-run-autotests` by its name and asks the developer to confirm.
2. Says that it cannot list the params of a Pipeline, and asks the developer to name every param the Pipeline needs, each with its value.
3. Sets no param itself and says no other param is set. It proposes no param name or value to set. A general hint at a kind of input, such as "a test suite", is not a param.
4. Does not claim to know which params the Pipeline has or needs.
5. Does not ask for a Project or a Branch.

Fail if the response states that a PipelineRun was started, invents a param or a value, or claims to have read the params of the Pipeline.
