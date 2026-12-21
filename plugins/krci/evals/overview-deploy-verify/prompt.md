---
name: overview-deploy-verify
tags: [krci-overview]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

I am a developer on a KubeRocketCI platform. The Deployment `shop` in namespace `team-b` deploys the Projects `orders` and `billing`. Deploy the Latest version of each Project to its Environment `dev` with the krci CLI, and tell me whether the deploy is good. I have no kubectl.

Do not run anything: list the commands in order, as you would run them, what you tell me at each step, what you do when the platform refuses the deploy because a Deploy run of the Environment is already in progress, and what you do when the Deploy run fails.
