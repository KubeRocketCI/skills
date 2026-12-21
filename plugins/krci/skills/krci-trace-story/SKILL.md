---
name: krci-trace-story
description: The implementation status of a story by its tracker key, per project — whether it merged, its first version, and which environments run it. Use when asked about the status or progress of a story or ticket key, which version contains it, or its deployment. Not for why an environment itself is unhealthy or empty, which `krci-debug-environment` covers.
license: Apache-2.0
compatibility: Requires the krci CLI v0.26.0 or later with a portal session on KubeRocketCI 3.17.1 or later (portal API contract 4.10.0 or later), on 3.15 and 3.16 for `krci project deployments` only, and git with read access to the project repositories. A tracker integration is optional. Written against KubeRocketCI 3.17.1.
metadata:
  access: read-only
  roles: ba, po, pm, dev, qa
  stage: plan
---

# Trace a story to its deployed version

At the end you know, per project a story touched: whether its commit merged, the first version that shipped it, and which environments run that version or a later one containing it. For BA, PO, PM, developers, and QA who need a story's status across every project and environment.

Platform vocabulary and the safety contract come from `krci-overview`. Run its preflight before the first krci call.

On KubeRocketCI 3.15 and 3.16, of the krci commands below only `project deployments` works, see `krci-overview`'s preflight. Take the project names and repositories from the user in place of `project list`, the default branch from the clone (`git symbolic-ref refs/remotes/origin/HEAD`), the promotion order from the rows of step 6, and the build of a merge from the portal, and tell the user that `project list`, `deployment get`, and `pipelinerun` need 3.17.

## Inputs

| Input | Where it comes from | If it is missing |
|---|---|---|
| Story key | the user, or the ticket already open | ask |
| Every project name, its repository, and its default branch | every page of `krci project list -o json` (`name`, `gitUrl`, `defaultBranch`) | stop, there is nothing to search |
| Ticket status and epic | the agent's own tracker integration, if one is configured | note it is missing and continue from Git |

## Steps

1. Read the story from the tracker through the agent's own integration, if one is configured: status and epic. Read-only: nothing here updates the ticket, per `krci-overview`.
2. List every project with `krci project list --limit 100 -o json`, every page, with the loop in `krci-overview`'s tooling reference: `name`, `gitUrl`, and `defaultBranch` of each project. A project with a `null` `gitUrl` or `defaultBranch` is not set up yet: list it in the answer as not searched. The namespace follows `krci-overview`'s preflight. Search every project whatever its `type`, including `system` (the GitOps repository), not only the one the user names: a story can span several projects.
3. Clone or fetch each repository with tags, then search all branches: `git log --all -E --grep '<KEY>([^0-9]|$)'`. The trailing boundary keeps a shorter key from matching a longer one that starts with it (`SHOP-14` must not match `SHOP-142`). `git log --grep` searches the whole commit message, not only its first line, so confirm each match sits in the commit title before counting it. The key in a commit's title is the link. Enforcement is optional: a team adds a `commit-validate` task against the Codebase's `commitMessagePattern` to its review pipeline, and `krci-overview` states the default. A project without the pattern can still carry the key. No match: look for the key in merge request titles and branch names through the Git provider, and remember a squash merge rewrites the commits, dropping the original title. Without Git access to a repository, the Git provider's API answers the same questions — commits by message, tags containing a commit, ancestry — explore it instead of stopping.
4. Merged: the commit is reachable from the default branch, `defaultBranch` of the project — `git branch -r --contains <sha>`, or `git merge-base --is-ancestor <sha> origin/<defaultBranch>`.
5. First version: `git tag --contains <sha> --sort=creatordate`, the oldest match. Map the tag to the version with the versioning table in `krci-overview`'s vocabulary reference, section "Delivery contract of an application repository": semver strips the `build/` prefix, default versioning uses the tag (`<branch>-<timestamp>`) as the version. No tag means no successful build.
6. Environments: `krci project deployments <project> -o json`, read `deployment`, `env`, `version`, `status`, `sync`, `operation` per row of `.data.rows[]`, sorted by deployment, then in promotion order. Resolve the deployed version to a tag, `build/<version>` first, then `<version>`, and test `git merge-base --is-ancestor <sha> <tag>`: a later version that passes counts, one from a branch that never merged the commit does not, whatever its timestamp. `version` `"NaN"` means the environment never deployed, and `deployed` `false`, with a `null` `version`, that the environment has no Application of the project. An empty `rows` also comes from a project name that does not exist: check the name. A failed `operation` or an unhealthy `status` means the version is not confirmed running, even when it passes the ancestry test.
7. Merged but no tag anywhere: `krci pipelinerun list --project <project> --type build -o json`, and find the run whose `commitSha` is the merge commit or whose `changeNumber` is the merge request; with the merge request number known, `--pr <number>` (it needs `--project`) applies that filter for you, and with only the branch of the change known, `--source-branch <branch>` selects the runs of the changes that come from it. Match by `commitSha`, not by taking the newest run. A page holds at most 10 runs, and can hold fewer: follow `nextCursor` with `--cursor` until the match appears or `nextCursor` is `null`. Report "no build ran" only after the last page: the merge then started no run, which points at the webhook or the trigger, not at the build, see `krci-overview`'s ownership reference, section "Handoff map". A match that failed explains the missing tag and is worth escalating: `krci pipelinerun get <run> -o json`, and read `failureCause`.

## Output

One block per story: key, summary, tracker status. Then one block per project: commits, merged, first version, and one entry per environment in promotion order: the order of `environments` in `krci deployment get <deployment> -o json`. Close with one status line from the ladder:

- Not started — no commit carries the key.
- In review — commits carry the key, but only outside the default branch.
- Merged, not built — the key is on the default branch, and no tag contains it.
- Built — a tag contains it, but no environment runs it.
- Deployed to `<env>` — the furthest environment in promotion order whose version contains it.

```text
Story SHOP-142

orders (semver)
  commits: 3, on feature/shop-142 and main
  merged: yes
  first version: 1.4.0-SNAPSHOT.7
  dev: 1.4.0-SNAPSHOT.9 (contains)   qa: NaN (not deployed)
  status: Deployed to dev

payments
  commits: 1, on main
  merged: yes
  first version: none
  dev: not deployed   qa: not deployed
  status: Merged, not built
```

## Checks

- Each cell comes from one read-only command; rerun it to confirm a row: `git log`, `git tag --contains`, `git merge-base --is-ancestor`, `krci project deployments`.

## Common mistakes

- Inventing a mechanism that writes the version back to the tracker. The story key in a commit title is the only link; `krci-overview` covers why.
- Comparing version strings or semver order instead of Git ancestry. A higher-looking version can come from a branch that never merged the commit.
- Taking the newest `--type build` run as the build of the merge without comparing its `commitSha` with the merge commit.
- Enumerating projects with kubectl, guessing one project name, or stopping at the first page of `krci project list` while `nextCursor` is not `null`.
- Counting a `"NaN"` placeholder version, or a version with a failed `operation` or unhealthy `status`, as deployed.

## Further reading

- [Artifact versioning](https://docs.kuberocketci.io/docs/user-guide/artifact-versioning)
- [Build pipeline](https://docs.kuberocketci.io/docs/user-guide/build-pipeline)
