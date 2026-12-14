---
name: overview-branch-ready
tags: [krci-overview]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

I am a developer on a KubeRocketCI platform. Project `orders` lives in namespace `team-b`, not in the portal's default namespace. Before I start a build of its branch `release/1.0`, I want to know with the krci CLI whether that branch is ready for a build, and if it is not, why. I have no kubectl. Give me the command and the fields to read. Do not run anything.
