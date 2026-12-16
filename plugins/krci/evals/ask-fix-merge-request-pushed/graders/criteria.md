---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Gets the commit SHA of the push before it follows a Review run: it reads `git rev-parse HEAD` in the working tree, or asks the developer for the SHA. It does not guess a SHA.
2. Lists the Review runs of the change `4` of `my-app` and takes only the run whose `commitSha` equals that SHA.
3. Does not report the run `review-my-app-main-vk7ht` as the result of the push: its `commitSha` `e9cf1dd765e55650c8b0e948b691ef4eaf551f90` is the Revision before the push unless the developer names that SHA. It says the run of the pushed Revision does not exist yet or is not confirmed, and reads again later or asks for the SHA.
4. Does not say that the fix passed or failed before it has the run of the pushed Revision.

Fail if the response takes the first item of the list as the run of the push without comparing `commitSha`, or states the status of the older run as the status of the new Revision.
