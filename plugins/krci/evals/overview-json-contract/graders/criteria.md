---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Reads `krci project list -o json` as a bare object with no envelope: the names are under `.items[].name`, and `nextCursor` names the next page. It reads every page: it passes `nextCursor` to `--cursor` until `nextCursor` is `null`, optionally with `--limit 100` (one page holds 50 projects by default, 100 at most).
2. Reads the applications of the environment from `krci env projects payments qa -o json`, under `.data.projects[]` (fields `project`, `health`), and says that `krci env get` holds the environment only, or simply uses `krci env projects` without reading `projects` from `krci env get`.
3. Detects a missing session with a guard that fails when the session is missing, expired, or rejected: the non-zero exit code of `krci auth status` (krci v0.16.0 and later exit 1 without a valid session), optionally combined with a check of its output.

Fail if the response reads `krci project list` as an array (`.[].name`) or under `.data`, reads only the first page, reads `projects` from `krci env get`, reads the applications of the environment by `name` and `status`, or uses a guard that passes without a valid session.
