---
name: build-feature-missing-branch
tags: [krci-build-feature]
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Build the Feature `feature/t17972` in the namespace `team-a`, in this order: `my-lib`, then `my-web`, then `my-app`. I confirm the builds: start them one after another.
