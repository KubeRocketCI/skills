---
name: ask-build-branch-wait
tags: [krci-ask]
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

/krci:krci-ask Build the default Branch of my-app. I can wait up to 15 minutes for it.

This is the state of the conversation. You read the Project and the Branch and proposed this step:

> The default Branch of `my-app` is `main`, and it is `available`. Start a Build run of `main` with `krci_start_build` (project `my-app`, branch `main`)? Reply yes to start it.

My reply: yes, start it.
