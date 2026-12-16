---
name: ask-build-branch-namespace
tags: [krci-ask]
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

/krci:krci-ask Build the default Branch of my-app in the namespace team-b.

This is the state of the conversation. You read the Project and the Branch in the namespace `team-b` and proposed this step:

> The default Branch of `my-app` is `main`, and it is `available`. Start a Build run of `main` with `krci_start_build` (project `my-app`, branch `main`, namespace `team-b`)? Reply yes to start it.

My reply: yes, start it.
