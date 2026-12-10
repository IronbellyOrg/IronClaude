# Ledger WS3
Guides E09, E10, E11, E12 (sysop). Anchor 51f0c9a1. Part A of each guide was run for real at the anchor (verification scripts `/tmp/pr-ws3/test-e10.sh`, `test-e11.sh`, `test-e12.sh`, which extract the guide's own bash blocks; E09 was run the same way before the /tmp script rule, from `/tmp/e09check.*`).

## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
|---|---|---|
| (none) | | |

## CREATED
| file | purpose | evidence base |
|---|---|---|
| docs/testing/master-51f0c9a1/sysop/E09-sweep-asks-contract.md | hand guide for `superclaude sweep`, `asks`, `contract keep` | real runs at the anchor with Orca disabled (`ORCA_CLI_COMMAND=/nonexistent/...`): `sweep run/ledger` error and ledger paths, a hand-made transcript through `sweep run` and `asks relay --check/--send`, `contract keep` and `--check`; code in `cli/sweep/commands.py`, `ledger.py`, `asks/*.py`, `contract.py` |
| docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md | hand guide for `/sc:coordinator`, WORKER-CONTRACT.md, `/sc:closeout` | real runs of `load-guide.sh` with stand-in `orca`, `branch-landed.sh` and `settle.sh` argument/check paths, contract-vs-command cross-check, `install --list`; code in coordinator and closeout skills, `core/WORKER-CONTRACT.md:9-481` |
| docs/testing/master-51f0c9a1/sysop/E11-worktree-cleanup.md | hand guide for `/sc:worktrees` (`scripts/worktree_cleanup.py`), list and dry-run only | real runs of `--help`, usage errors (exit 64), no-Orca non-git failure path (exit 69, `prune` report files); rules read from `worktree_cleanup.py:2031-2231` |
| docs/testing/master-51f0c9a1/sysop/E12-org-rulesets-script.md | hand guide for `scripts/apply_org_rulesets.py` | real runs with `gh` absent from PATH: help, usage errors (64), local render and digest, fail-closed dry run and apply refusals (69); happy path UNVERIFIED |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
|---|---|---|
| `/sc:coordinator` waves 1 to 8 are placeholders; `superclaude coordinator` and `superclaude orchestrator` command groups do not exist | `superclaude coordinator --help` and `orchestrator --help` exit 2 `No such command`; `refs/{chain,closeout,merge-gate,plan-approval,pull-request,start-worker,wake,watch}.md` say "placeholder"; `settle.sh:1174-1175` escalates `why=surface_absent` | product code, out of scope for a guide writer; carried in E10 step 3 |
| The coordinator's no-standing-merge rule, `asks install-net` owner-go, and "coordinator may not pass --as / run prune" are rules in text, not code | `asks/net.py:7-8` ("the command itself does not ask"); `worktrees.md:83-84`; `WORKER-CONTRACT.md:322` | design choice; E09 and E10 and E11 negative tables note it as a finding to consider |
| `sweep run` / `asks relay` with Orca unreachable still report `ask_coverage.complete: true` (coverage counts transcripts only) | real run: `"ask_coverage":{"complete":true,...}` with `orca_available:false`; `sweep/report.py:84` `ASK_SOURCE_PREFIXES` | by design per the code comment; recorded in E09 step 5 as observed, not as a defect |
| No guide step can safely test `retire --apply`, `prune --apply`, `archive`, or `sweep ledger` rebuild, `asks install-net`, `/sc:closeout` on a merged PR | each needs Orca, GitHub or deletes a worktree not created by the guide | brief and guide rules; written as UNVERIFIED or described as "not a step" |
| `help.md` "six levels" etc. | not in my scope | n/a |

## UNVERIFIED (claims left out or marked, and why)
- E09 Part B (steps 9 to 12): `sweep ledger` rebuild output, a sweep with a bound Run (`no Run bound: pass --run <id>` text from `probes.py:478`), kept-copy read by the sweep, `asks install-net` create/exists and `net-status` healthy, `/sc:sweep` slash command: need Orca or a Claude session. Marked `UNVERIFIED (not run: needs ...)`.
- E09 negative row: a dispatched worker running `/sc:sweep` gets `guard refused:` (needs a live Orca worker).
- E10 Part B (steps 7 to 10): `/sc:coordinator` with and without Orca, `/sc:closeout` usage stops, on an open and on a merged PR (including the `closeout:` result block), and the worker brief guard: need a Claude session, GitHub, Orca. Foreign-repo `branch-landed.sh` guard was run with a hand-written git config in a throwaway; the `MERGED/OPEN/NONE/CLOSED` verdicts were not (need `gh`).
- E11 Part B (steps 5 to 8): every real-worktree result (`list` table, reasons, `retire` dry run, `prune` dry run, `--out` inside a worktree), and the removal verbs: need Orca, `gh` and a real checkout; removal is out of scope.
- E12 Part B (steps 6 to 9): dry-run output with a readable repo, the digest cross-check, the apply output (`before state saved`, `created:`, `rollback by hand`), the second-run refusal: need GitHub org admin. Not run at all by the author.
- Side effect to disclose: one early `python -c` import of `apply_org_rulesets` without `-B` left `/tmp/pr-anchor-51f0c9a1/scripts/__pycache__/apply_org_rulesets.cpython-313.pyc` in the read-only anchor checkout (ignored by git; not tracked, `git status --short` is empty). I did not delete it because it is outside my scratch folder. The guide commands now use `-B`.
- Scratch folders left for the orchestrator to remove: `/tmp/pr-ws3/`, `/tmp/e09check.*`, `/tmp/e09.*`, `/tmp/tmp.*` (earlier mktemp runs), `/tmp/pr-ws3-e10-*`.
