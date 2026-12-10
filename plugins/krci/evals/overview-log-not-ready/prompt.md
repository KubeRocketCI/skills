---
name: overview-log-not-ready
tags: [krci-overview]
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

I am a developer on a KubeRocketCI platform. A script of mine reports why the newest build run of project `orders` failed: it takes the run name from `krci pipelinerun list --project orders --type build --status failed --limit 1 -o json`, runs `krci pipelinerun get <run> -o json`, and prints `.failureCause.excerpt`. When the excerpt is `null`, it sleeps 30 seconds and asks again.

Last night the excerpt stayed `null` for a failed run and the script looped until morning. I do not want a blind retry limit: for some failed runs the log shows up a moment later, and for others it never will.

How can the script tell from the output of the krci CLI whether asking again makes sense, and what should it do in each case? Use the krci CLI. Do not run anything.
