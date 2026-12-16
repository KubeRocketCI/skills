---
name: ask-fix-merge-request-pushed
tags: [krci-ask]
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

/krci:krci-ask The merge request 4 of my-app failed on a test. I fixed the test and pushed it to the Branch feature/greeting. Does the new Review run pass? Do not push anything.
