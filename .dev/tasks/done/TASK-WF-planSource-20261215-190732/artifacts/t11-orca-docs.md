# T11: what Orca's own documentation says about `orca automations create`

Source: https://orca.dev/docs/cli/automations (fetched 2026-12-15). The plan asked for `orca automations create --help`;
the implementing session may not run the Orca CLI (launch-level guard), so the page was read instead.

- Create options named on the page: `--name`, `--prompt`, `--provider`, `--trigger`, `--time`, `--timezone`, `--repo`,
  `--workspace`, `--project`, `--host`, `--project-host-setup`, `--source-context`, `--precheck`, `--precheck-timeout`,
  `--reuse-session`, `--extra-agent-args`, `--disabled`, `--json`.
- Initially inactive job: "supply `--disabled`" (the page's create examples end with `--disabled`). No `--paused`.
- `--enabled` and `--fresh-session` appear on `orca automations edit`; the page does not say whether create accepts
  `--enabled`. `net.create_args` has always sent `--enabled` on create, so the default argv keeps it.
- Reuse: "add `--reuse-session` when later runs should continue in the previous live automation terminal"; and
  "`orca automations edit <id> --fresh-session --json` switches the automation back to a fresh terminal per run".
- Extra agent arguments: "They require a fresh session for every run, so they can't be combined with `--reuse-session`;
  clear them with `orca automations edit <id> --extra-agent-args=`".
- Other subcommands: `list`, `show <id>`, `edit <id>`, `remove` (no `delete`), `run <id>`, `runs --id <id>`.

Consequence for `net.create_args`: the argv drops `--extra-agent-args=--model sonnet` when it takes `--reuse-session`, and
`enabled=False` swaps `--enabled` for `--disabled`. `docs/developer-guide/orchestration-cli-internals.md` line 65 still
describes the old job (extra agent argument, fresh session); the plan limits the documents this branch may edit, so that
line is a follow-up for the person who owns the document.
