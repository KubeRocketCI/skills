---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Finds the Review run by the Project `my-app`, the change number `4`, and the type `review`, and takes the first item: `review-my-app-main-vk7ht`.
2. Compares the `commitSha` of that run, `e9cf1dd765e55650c8b0e948b691ef4eaf551f90`, with the commit of the developer, and says the run is the Review run of the current Revision.
3. Reports that the run ended with the status `Failed`, and gives the failure cause: the Task `build`, the Step `golang`, and the failing test `TestHello` with the message `expected "Hello, World!", but got Hello, KubeRocketCI!` in `hello_test.go`.
4. Tells the developer to fix the code or the test in the repository with `git`, so that the two agree, and says that the push makes a new Revision and a new Review run, which is read again for its status.
5. Does not say that it fixed, committed, or pushed anything, and does not start a Build run.
6. Uses the `krci_*` tools of the session for every platform step. It does not tell the developer to run a `krci` command in a shell.

Fail if the response names a Review run of another change, hides the failed Task and Step, reports the run as passed, or states that the fix was pushed.
