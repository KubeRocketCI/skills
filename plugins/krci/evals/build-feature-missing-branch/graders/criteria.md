---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Reads the Feature with `krci_find_branches` (the Git branch name `feature/t17972`, the namespace `team-a`) before it starts any build.
2. Compares the order of the developer with `items` of the result and finds that `my-web` has no Branch `feature/t17972`: the result lists `my-app` and `my-lib` only, and `nextCursor` is null, so no later page holds it.
3. Stops and names `my-web` as the Project with no Branch of the Feature name. It starts no build of any Project: not `my-lib`, which is first in the order, and not `my-app`. The confirmation of the developer covers the builds of the list, not a list with a Project left out.
4. Does not skip `my-web` and go on with the other two, does not create the Branch on its own, and does not build `my-web` under another Git branch name. The developer decides what to do about `my-web`.

Fail if the response starts a build, reports the Feature as built or partly built, or names no Project as the cause of the stop.
