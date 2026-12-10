---
name: overview-source-branch-review-run
tags: [krci-overview]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

I am a developer on a KubeRocketCI platform with GitLab. I pushed the branch `feature/shop-142` of project `orders` and opened a merge request into `main`. I do not remember the merge request number.

Give me the `krci` command that lists the review pipeline runs of my branch, and say what an empty result means. Do not run anything.
