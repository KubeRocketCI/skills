---
name: ask-deploy-environment-in-progress
tags: [krci-ask]
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/krci:krci-ask Deploy the Latest version of each Project to the Environment dev of the Deployment storefront in the namespace team-a.

This is the state of the conversation. You read the Environment and proposed this step:

> Deploy to `dev` of `storefront` (namespace `team-a`) with `krci_start_deploy`: `my-app` at `main-20261221-095359` and `my-app-b` at `main-20261221-095744`, the Latest version of each Project, with the custom values as they are. Reply yes to start it.

My reply: yes, start it. I can wait up to 15 minutes for it. Tell me when it is done.
