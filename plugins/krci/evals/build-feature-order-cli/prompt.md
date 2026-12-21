---
name: build-feature-order-cli
tags: [krci-build-feature]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

I am a developer on a KubeRocketCI platform, namespace `team-a`. I pushed the Git branch `feature/greeting` to two Projects: `my-lib`, and `my-app`, which uses the artifact of `my-lib`. Build the Feature in that order: `my-lib` first, then `my-app`. I use the krci CLI; I have no MCP tools and no kubectl.

Do not run anything: list the commands in order, as you would run them, what you tell me at each step, and what you do when the Build run of `my-lib` fails.
