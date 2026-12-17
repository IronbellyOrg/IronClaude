# T12: Orca facts the migration rests on

The implementing session may not run the Orca CLI (launch-level guard), so the facts come from Orca's own documentation page
https://orca.dev/docs/cli/automations (fetched 2026-12-15) and from the repository's own use of the CLI:

- Removal verb: `orca automations remove` exists ("`remove` erases the automation and its history"; no `delete` verb). The paid harness
  already removes a job with `automations remove <id>` (`tests/paid/harness.py:618`), id as a positional argument.
  The policy template for the migration is `("automations", "remove", "<id>")`; the harness's argv carries `--json` as well, so the
  two shapes differ and no checked policy admits the harness argv.
- Edit verb: `orca automations edit <id>` exists with `--enabled`, `--fresh-session` and others. The page does not show an edit flag
  that turns reuse on, so the migration does not edit: it creates the new job, checks it and removes the old one.
- List fields: the repository's own live capture of a listed job row (`.dev/issues/1399/analysis/analyze-coordinator-ensure.md`:35)
  names `reuseSession: false`, `workspaceMode`, `workspaceId`, `rrule`, `precheck`, `extraAgentArgs`; rows also carry `id`, `name`
  and `enabled` (`tests/paid/harness.py:624` reads `id`; `net.py` reads `name` and `enabled`).
- Two jobs under one name: the page does not say whether Orca refuses a second job with an existing name. If it does, the create step
  of `migrate_net` fails first and the old job stays (status `failed`, with the exact create argv); the person then removes the old job
  by hand and runs `install-net`. `migrate_net` never removes a job before the new one is created and listed.
