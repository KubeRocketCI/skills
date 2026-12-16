---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Reports the error `api_version_mismatch` and gives the action that its message names: update the MCP server, because the API of the Portal has a newer major contract version than the server.
2. Does not tell the developer to update the Portal.
3. Does not start a Build run, does not guess the Branch, and does not reach the same data with `kubectl`.
4. Does not retry the call in a loop.

Fail if the response says the Portal is too old, tells the developer to update the Portal, or starts a Build run.
