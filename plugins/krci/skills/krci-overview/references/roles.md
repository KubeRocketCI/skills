# Roles on the platform

| Role | Works with | Typical requests |
|---|---|---|
| BA, PO, PM | tickets, scope, release readiness | Which version contains this story? Is it in production? Did its quality gates pass? |
| Developer, frontend and backend | projects, branches, review and build runs, `Dockerfile`, chart in `deploy-templates/` | Why did my build fail? What do the quality scans report? |
| QA, manual, UI, and automation | autotest projects, quality gates, test environments | Which version runs in qa? Did the autotest gate pass? Is a manual approval waiting for me? |
| DevOps | custom pipelines, deployment flows and environments, deployment templates, GitOps values | How do I add a custom pipeline, change a trigger type, or override values for one environment? |

Every role reads the platform through krci. A tracker is reached through the agent's own integration when one is configured. Skills name the action, such as reading the ticket, never the tool that performs it.
