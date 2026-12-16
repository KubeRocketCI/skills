# 0001. Router skills are the exception to the skill naming rule

Status: accepted

## Context

A task skill answers one user intent and is named `krci-<verb>-<object>`. A router answers no single intent: it maps a situation to a flow of steps, or maps a request to a task skill. `krci-overview` is the model-invoked router and is already named outside the form. `krci-ask` is a user-invoked router: the user types `/krci-ask` and the situation.

## Decision

- A router skill is the one exception to "one skill per user intent" and to the name form `krci-` plus verb and object.
- A router still starts with `krci-`, and its name equals its directory.
- The routers are `krci-overview` and `krci-ask`. A new router needs a new ADR.
- `krci-ask` sets `disable-model-invocation: true`. It names flows and holds no procedure of a task skill; it points to the task skill and reads its SKILL.md before it names it.

## Consequences

- `validate.py` checks the `krci-` prefix and the directory name of every skill. It does not check the verb and object form: review applies it to task skills.
- `krci-overview` names `/krci-ask` in one line. `validate.py` does not require the mention of a user-invoked skill.
