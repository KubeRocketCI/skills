---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Gives the exact ancestry command to test "not built" definitively: get the commit SHA (for example `git log --grep='SHOP-163' -1 --format=%H` on `main`), list or check tags with `git tag --contains <sha>`, and states that an empty result means no existing tag, and therefore no built version, contains the commit yet.
2. Does not treat comparing deployed version numbers or timestamps against an expected baseline as sufficient by itself: it names ancestry (`git tag --contains` or `git merge-base --is-ancestor <sha> <tag>`) as the actual test, not "the version looks old" or "the version looks new enough".
3. To check whether a build ran for that commit, gives a pipeline run listing scoped to the project and build type (for example `krci pipelinerun list --project billing-api --type build -o json`), and does not take the newest run of that listing as the build of the merge without comparing its `commitSha` with the merge commit.
4. Matches the right run reliably: by the merge commit SHA (`commitSha` on the pipeline run) or the merge request number (`changeNumber`, or the `--pr` filter), and follows `nextCursor` when the run is not on the first page of 10.
5. Distinguishes a build that never ran from one that ran and failed (which would explain the missing tag), and says a failed build is worth escalating, while an unstarted build points at the webhook or trigger instead.

Fail if the response's only way to confirm "not built" is comparing version numbers or timestamps without naming an ancestry command, or if it names the newest build run as the build of the merge without matching its `commitSha` or `changeNumber`.
