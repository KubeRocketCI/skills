---
name: overview-rerun-failed-build
tags: [krci-overview]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

I am a developer on a KubeRocketCI platform with GitLab. The latest Build run of project `orders`, Branch `main`, in namespace `team-b` failed. Run it again with the krci CLI. The Review run of my merge request 12 failed as well: I want that one again too. I have no kubectl.

Do not run anything: list the commands in order, as you would run them, what you tell me at each step, and what you do when the platform refuses the Build run.
