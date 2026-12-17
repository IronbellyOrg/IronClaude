# Ledger WS2
Writer WS2 of /sc:post-release master-51f0c9a1 (anchor 51f0c9a1). Guides E05 to E08. No git writes, no GitHub, no Orca, no model call.
Real runs used the anchor at `/tmp/pr-anchor-51f0c9a1` and `/tmp/pr-anchor-venv/bin/superclaude` with throwaway homes; stand-in `orca` and `superclaude` scripts under `/tmp` replaced the real programs for the hook runs.

## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
|---|---|---|
| (none) | WS2 edits no existing file | n/a |

## CREATED
| file | purpose | evidence base |
|---|---|---|
| `docs/testing/master-51f0c9a1/sysop/E05-sc-issue-claim-create-criteria.md` | Hand guide for `/sc:issue` claim, create, prepare and the acceptance-criteria script; Tier A (12 steps) run for real, Tier B (STOP rules) derived from the command file, Tier C live steps marked UNVERIFIED | `issue_criteria.py` extract/append/verify runs (exit 0/2/3/4, hashes, neutralised IDs); `origin_repo.py` 8-case matrix; `issue_prepare.py` 7 validation refusals (exit 2); `orca_worktree.py prompt` runs; `commands/issue.md:12-120`; `refs/claim.md:17-212`; `refs/create.md`; `refs/prepare.md` |
| `docs/testing/master-51f0c9a1/sysop/E06-launch-level-guard.md` | Hand guide for the L1 guard, L2 pre-push hook and job identity script, 15 steps; 14 run with fixtures in throwaway homes | guard matrix at worktree, full, full-submit and a bad record (13 commands each); messages; approval (`.ok`) rules; binding through a real `orca_worktree.py pending` nonce; used-nonce degraded record; fail-closed cases; L2 hook inside supervised jobs (`launch-job-identity.sh execute`) for ordinary, worktree, full-submit, malformed and no-data-file cases; identity `identify` and `hook` outputs; version stamps 5 and 3 |
| `docs/testing/master-51f0c9a1/sysop/E07-orca-worker-hooks.md` | Hand guide for `require-orca-worktree-agent.sh`, `worker-stop-guard.sh`, `run-ledger-record.sh`, `estimate-agent-guard.sh`; 7 steps, 6 run with fixtures and stand-ins | 14-command matrix for the worktree gate; 17 stop-guard cases with a stand-in `orca` (mode file, env, payload filters, identity reasons); 10 ledger cases with a stand-in `superclaude`; 23 estimator-guard cases with a pointer file and 18-line `guard.log`; registrations from `hooks.json:105-114,191-200`, `install_hooks.py:85-104`, `agents/issue-estimator.md:7-12` |
| `docs/testing/master-51f0c9a1/sysop/E08-observe.md` | Hand guide for `superclaude observe`, including the `--fixture` path; 10 steps, 8 run for real | `observe --help`; `--fixture base --once --snapshot` (87 lines, snapshot mode 600, keys, 80 rows); width/ascii/colour runs; sweep age ok/stale/refused; 10 other fixtures; 7 refusals; stand-in `orca` log stayed empty; pty drive of `j j Enter Esc m e q` produced a 600 export file |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
|---|---|---|
| `require-orca-worktree-agent.sh` does not block `orca-ide worktree create` (only the command word `orca`) | real run: `orca-ide worktree create --name foo` gives exit 0; script header `:30-31` says command word is `orca`; the ledger hook and the sweep treat `orca-ide` as the default Orca CLI name (`run-ledger-record.sh:35-37`); not in the script's known-ceilings list (`:39-61`) | product script (`src/superclaude/hooks/**`) is out of scope for editing; guide E07 step 2 documents the observed result |
| L1 guard and identity script disagree on an unreadable level record | guard reads a record that is not a level word as `worktree` with a note (`launch-level-guard.sh:385`); `launch-job-identity.sh hook` with the record `bogus` exits 2 `governed Bash call cannot be wrapped safely` (`:178-194,508-510`); real run | product behaviour; not necessarily a defect, documented in E06 step 13 |
| Installed hooks on the writer's host are stale | `~/.claude/hooks/launch-level-guard.sh:10` says `launch-level-guard-version: 2` and the pre-push says `2` (anchor needs 5 and 3); `worker-stop-guard.sh` and `estimate-agent-guard.sh` are not in `~/.claude/hooks/`; a claim on that host would fail the guard preflight (`orca_worktree.py:1168-1170`) | host state, not a repository file; guide E06 step 1 tells the tester to compare the stamps |
| `observe --fixture <v> --run <id>` is accepted but the replay keeps the fixture's scope | real run: `--fixture base --once --run run-b` prints `scope=all` and 87 lines | source path not traced; E08 step 9 states only the observed result |
| `docs/user-guide/observer.md` and the command help agree with the anchor on keys and files | checked: keys `view.py:1643-1702`, export path `export.py:251-259`, snapshot name `export.py:21` | no gap; noted so WA2a need not re-check |

## UNVERIFIED (claims left out or marked, and why)
- E05 Tier B (STOP rules, step 13): expected text read from `commands/issue.md:54-70`, needs a Claude Code session (model use). Tier C steps 14 to 20 (claim, re-claim, worktree, create, prepare): expected results derived from `refs/claim.md`, `refs/create.md`, `refs/prepare.md`; need a sandbox GitHub repository, Orca and a model. `orca_worktree.py preflight`, `worktree`, `enforce` and `launch` were not run (they call Orca or write into a repository's hooks folder).
- E05 step 1: the exact body hash is true only for the pasted fixture text.
- E06: installed `settings.json` shape after an anchor install (step 1; install forbidden); fail-closed message with no `jq` on `PATH` (step 11); step 15 live governed session (the design document itself lists the live L2 refusal as not yet observed, `refs/claim.md:194`); `launch-job-identity.sh prepare` and `run` verbs and `orca_worktree.py enforce` were not run.
- E07: the live shape of Orca's `worker-list` row (`dispatchStatus: dispatched`) is taken from the script's own comment (`worker-stop-guard.sh:136-138`), not seen against Orca; real `superclaude sweep ledger --add` (needs a bound Run); a real estimator agent run; missing-tool paths (`jq`, `awk`, `realpath`, `find`, `timeout` absent) read but not run.
- E08: live mode and live `--questions`; the eight `golden-*` fixtures; interactive keys `d`, `u`, `/`, `h`, `n`, `p`, `r`, `w`, `x` (derived from `view.py:1643-1702`; only `j j Enter Esc m e q` were driven through a pseudo terminal).
- Not used from the S6 block: S6 step 5 for E06 said the bad record `F\n` note was "real"; confirmed and used. S6 step "full gave same exit codes (header not captured)": captured here (`at level full.`).

## Housekeeping
Scratch folders left under `/tmp` for the orchestrator to remove: `ws2-e05.*`, `ws2-e05b.*`, `e06-ws2.*`, `e06b-ws2.*`, `e06c-ws2.*`, `e06d-ws2.*`, `e06d-repo.*`, `e06.*`, `e06b.*`, `ws2-e07rl`, `ws2-e07ws`, `ws2-e07eg`, `ws2-e07v`, `ws2-e08`, plus a few `mktemp` folders named `tmp.*`. One stray `mkdir -p /tmp/x` / failed `rmdir /tmp/x` happened in an early command (nothing was deleted; the folder may have existed before). Two Bash calls were refused by the permission layer and re-run as script files under `/tmp/ws2-*` as the coordinator asked.
