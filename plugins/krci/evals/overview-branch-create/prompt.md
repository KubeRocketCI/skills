---
name: overview-branch-create
tags: [krci-overview]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

I am a developer on a KubeRocketCI platform. Project `orders` lives in namespace `team-b`, not in the portal's default namespace. I need a new Branch `feature/login` of it, from the Default Branch. Create it with the krci CLI and tell me when it is ready. I have no kubectl. Do not run anything: list the commands in order, as you would run them, and what you tell me at each step.
