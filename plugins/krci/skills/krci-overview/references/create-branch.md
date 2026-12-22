# Create a Branch

Without the command, or with `portal has no endpoint for this command (…)`, tell the user to update, do not work around it. Pass the `--namespace` of the Project to every command below.

1. Check the Project with `krci project get <project>`. On `project_not_found`, stop and ask the user for the Project name and namespace.
2. Before the create, state the Project, the Branch name, the namespace, and the start point, then wait for the user's confirmation. The start point is the Default Branch unless the user names a Git branch or a commit. The Branch name is the Git branch name, such as `feature/login`. A Branch create changes the platform: the [safety contract](../SKILL.md#safety-contract) applies, and the request is not the confirmation.
3. Run `krci branch create <project> <name>`. Add `--from-commit <ref>` for another start point: a Git branch name or a full commit hash of 40 hexadecimal characters; a short hash ends with `status` `failed`. Add `--build-pipeline` or `--review-pipeline` only when the user names the pipeline. The Branch is never a release Branch.
4. The command does not wait: the answer has `available` `false`. Read the Branch with `krci branch get <project> <name> -o json` every 5 seconds, at most 60 reads. Stop when `available` is `true` or `status` is `failed`; a krci failure also stops the loop.
5. Report the Project, the Branch, and `available` `true`. For `failed`, report `status` and `message`: a `--from-commit` that the Git repository does not have is one cause. After 60 reads, report the last `status` and the `krci branch get` command.

The create is not idempotent. `branch_exists` means the Project already has a Branch with that Git branch name: do not retry. Read it with `krci branch get <project> <name>`, report it, and let the user decide.

- `permission_denied`: report the missing permission.
- `invalid_input`: the message names the field; ask the user for a valid name.
- With `-o json`, key a script on `.error.reason` of the envelope on standard output, not on `message`. The envelope is printed only after the flags and arguments are validated, and `reason` is omitted when the portal sends none.
