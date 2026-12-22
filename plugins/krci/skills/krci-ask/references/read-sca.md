# Read the SCA of a Branch

The developer wants the SCA findings or the SCA components of a Branch, for example "what SCA findings does my Branch have". The data is from Dependency-Track: its project is the Project, its version is the Git branch name.

| Step | Action | MCP tool | `krci` command |
|---|---|---|---|
| 1. Branch | The Git branch name: `defaultBranch` of the Project, or the Branch the developer names | `krci_get_project` with `project` | `krci project get <project> -o json` |
| 2. Counts | The counts of SCA findings by severity, and the number of SCA components | `krci_get_sca` with `project` and `branch` | `krci sca get <project> --branch <branch> -o json` |
| 3. Findings | The SCA findings of the severities that the counts and the question name | `krci_list_sca_findings` with `project`, `branch`, and `severity` | `krci sca findings <project> --branch <branch> --severity <level> -o json` |
| 3. Components | The SCA components of those severities | `krci_list_sca_components` with `project`, `branch`, `severity`, and `pageSize` | `krci sca components <project> --branch <branch> --severity <level> --page-size <n> -o json` |

- Read the counts of step 2 before step 3. An item of a findings list is the full Dependency-Track record with the advisory text, and an item of a components list is a full record too, so a long list is large. Narrow with `severity`; for SCA components also read a small `pageSize`.
- `severity` of the MCP tools is a comma list of exact severities in capitals: `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, `INFO`, `UNASSIGNED`. `CRITICAL,HIGH` gives those two; `HIGH` gives no `CRITICAL`. `--severity` of the CLI is one minimum level: `--severity high` gives `HIGH` and `CRITICAL`, and `info` includes `UNASSIGNED`. The same selection is `CRITICAL,HIGH` on the MCP path and `--severity high` on the CLI path.
- The count `unassigned` of step 2 holds `INFO` and `UNASSIGNED`: select `INFO,UNASSIGNED` on the MCP path for it.
- A list of SCA findings leaves out the suppressed ones; `suppressed` true (`--include-suppressed`) adds them to the list. The counts of step 2 can be higher than the list.
- State the severities of the list in the answer. The other severities are only counts from step 2.
- SCA findings are not paged: at most 1000 items, and `truncated` true means more match. SCA components page with `pageNumber` and `pageSize` (`--page`, `--page-size`), and `totalCount` is the number that match. Neither list has a `nextCursor`. With `truncated` true, narrow `severity`.
- The `status` `NONE` (CLI: also the error `project <project> not found`) means that Dependency-Track has no project for that Project and Branch. A wrong Project name gives the same, because no MCP call checks that the Project exists. Say so; it is not a count of 0.
- `SERVICE_UNAVAILABLE` (CLI: `upstream unavailable (dependency-track)`) means that the Dependency-Track integration is not configured, or that Dependency-Track is unreachable. Give the message and stop.
- The SCA tools have no `namespace` input. Pass `namespace` (`-n`) to step 1 only, and `--branch` to every SCA command: without it the command reads the Project again, in the configured namespace.
