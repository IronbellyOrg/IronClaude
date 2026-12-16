# Reader report: docs/user-guide/commands.md (section `/sc:iteration-plan`, lines 463-511)
Status: complete
## Findings
- R1 | Medium | "It is on `master` after the `v6.1.0` tag, so a machine installed from the `v6.1.0` tag does not have it." | docs/user-guide/commands.md:465 | git: `git ls-tree master src/superclaude/commands/iteration-plan.md` prints nothing; `git branch -a --contains` the last commit touching that file lists only `clayphi/iteration-plan-build-i2` and its origin copy (v6.1.0 is an ancestor of master, but the command is on neither master nor origin/master nor origin/integration) | The command file exists only on the branch `clayphi/iteration-plan-build-i2`; it is not on `master`. The second half (a v6.1.0 install does not have it) is true, but the "on master" half is not.

## Checked
Read lines 455-519 of commands.md in full, plus `src/superclaude/commands/iteration-plan.md` and `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`, and compared each statement with:
- `scripts/lib/config.py` (DEFAULT_CONFIG_PATH = `~/.config/superclaude/iteration-plan.json` at line 20; placeholder refusal at lines 48 and 229, so `templates/team.example.json`, which exists, is refused as it stands).
- `scripts/lib/intake.py` `pick_iteration` (default = earliest iteration starting after today; `--iteration` = exact title match) and `config_diff` (a changed key the run cannot take in gives E-ITER-CONFIG-INVALID).
- `scripts/iterplan.py` `_intake_args`/`_intake` (--config, --iteration, --amend), `_pull_args`/`_pull` (`--refresh` returns "not built in this version"), `_worker` (`--take-over` moves the lock and abandons started workers), `_status`/`_status_args` (writes a status report and prints the result block).
- `scripts/lib/state.py` `take_over` and `scripts/lib/workers.py` `abandon_started` (stub restored from backup; every worker still `started` abandoned).
- `scripts/lib/brief.py` lines 449-520 (approval line grammar and order: `without`, `no-publish`, `accept-findings <target>:<ledger id>[,...]`).
- `scripts/lib/closeout.py` (`render_block` has nine keys; `NO_BLOCK` and wait codes print no block), `data/qa-reads.json` (reviewer reads live GitHub for the links target), `scripts/lib/cards.py` and `snapshot.py` (one card per open issue of an in-scope repository), `refs/themes.md` (themes and features), `refs/approve.md`, `refs/apply.md`, `scripts/lib/readycheck.py` (ready-check asks whether the watcher would start each approved story), `scripts/lib/snapshot.py` closeout-note carry-over, `agents/iterplan-worker.md` exists.
- The three Related anchors resolve to existing headings (commands.md lines 316, 392, 439).
- The flag table, syntax block, usage-stop rules and example list match the command file and driver; no other sentence disagrees.

## Counts
blocking=0 medium=1 note=0
