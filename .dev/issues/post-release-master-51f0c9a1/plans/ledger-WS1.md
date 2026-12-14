# Ledger WS1
Guides: E01, E02, E03, E04 (sysop). Anchor 51f0c9a1 (code read at /tmp/pr-anchor-51f0c9a1, real CLI /tmp/pr-anchor-venv/bin/superclaude).

Method: every guide step that can run locally was run for real against the anchor. The bash blocks of E01 (Steps 3 to 9), E02 (Steps 3 to 8), E03 (Steps 1 to 9) and E04 (Steps 2 to 13) were extracted from the finished guide text and run as written (fixture root moved under my work folder; scripts in /tmp/ws1-work.TixKuUEy/: extract.sh, g-run.sh, g-e04.sh). Their output matches the expected-result blocks. E03 Step 10 was run earlier with the same commands (e03-b.sh, root /var/tmp/e03, before the /tmp-only rule) and not re-run from the final text.

## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
| (none) | no existing file edited | |

## CREATED
| file | purpose | evidence base |
| docs/testing/master-51f0c9a1/sysop/E01-ccsession-tier-policy.md | ccsession tier policy (supersedes v5.0.0 E01): tier2b layout, issue 932 agent-request rule, new `model-resolve`/`in-my-tiers` paths, new Step 9 runs the real shim against a local fake gateway | models.py:58-109,381-660,850-1108; ccsession:1422-1464,2282-2315; local-gateway-alias-proxy.py:218-252,443-466,677-725,841-858; CHANGELOG.md:29-31,181-183; real run of Steps 3-9; real Tier A on this Coder host (env file -rw-r--r-- root root, not writable) |
| docs/testing/master-51f0c9a1/sysop/E02-ccsession-model-data-publishing.md | ccsession model data publishing (supersedes v5.0.0 E02): version 2026-11-30.1, publication path now PR to integration then release PR to master | models.py:58-69,134-319,1073-1108; ccsession:2307-2315,2373-2375; release-procedure.md:24; branch-protection.md:11,15; real run of Steps 3-8 (Step 8 read master over HTTPS: version 2026-11-30.1, then `not modified`); SHA fetch and HTTP 404 checked; `uv run --no-sync pytest ... -k "shipped_model_data_is_valid or refresh"` = 5 passed |
| docs/testing/master-51f0c9a1/sysop/E03-issue-watch.md | `issue-watch` (new): 7 subcommands, config refusals, init-state, status/slo, reset, once (not_enabled, DISABLED, lock_held), run-all --dry-run with a fake Orca | cli.py:35-629; cycle.py:245-504,1147-1210; audit.py:28-115; dispatch.py:54-173,350-508; repos.py:72-144; defaults.py:25-163; docs/designs/issue-watcher-setup.md sections 0.1, 9, 10; real runs |
| docs/testing/master-51f0c9a1/sysop/E04-issue-pipeline.md | `issue-pipeline` (new): 20 subcommands; init, plan-hash, check-approval, adoption and approval rows, steps-check, route-floor, handoff, publish-ok, release-worker, config refusals, complete/advance local refusals | cli.py:38-1165; approval_record.py; plan_hash.py; approval_line.py; stage_steps.py; route_floor.py; handoff.py; release.py; complete.py; discover.py; WORKER-CONTRACT.md:424-471; real runs |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
| S6 scan says `issue-pipeline` has 19 verbs; it has 20 | real `issue-pipeline --help` lists 20 (adopt-create, adopt-mark, advance, check-approval, claim-status, complete, handoff-create, handoff-mark, handoff-show, init, pending-list, plan-hash, publish-ok, record-create, record-mark, record-show, release-worker, route-floor, stage-status, steps-check); `route-floor` is a subgroup with one verb | scan text, not mine to edit; guide E04 states 20 |
| ccsession README says "Edit `ccsession-models.json` in IronClaude and merge it; every install picks it up on its next launch" | README.md:855-856. Installs read `master` (`DEFAULT_URL`, models.py:59-62) but ordinary PRs go to `integration` and only the release PR reaches `master` (docs/developer-guide/release-procedure.md:24) | `src/**` is out of scope; guide E02 documents the two-step path |
| v5.0.0 E02 Tier C told the operator to open the PR with `--base master` | docs/testing/v5.0.0/sysop/E02 Step 11 vs release-procedure.md:24 and CLAUDE.md "Git Workflow" | historical record, not edited; E02 here uses `--base integration` |
| `ccsession --models-status` prints `Tier mode: off (no T<N>_WINDOW in the workspace env)` also when `CCSESSION_TIERS=0` turned tier mode off while the file has windows | models.py:481-482,1106-1107; seen in E01 Step 8 run | product text, out of scope; guide E01 says so |
| `run-all` default `--worktrees-dir` is the fixed path `/home/coder/workspaces/worktrees` | generate.py:42; `run-all --help` | product default, Coder-template specific; guide E03 says so |
| Orphan risk found in my own first draft: starting the shim through the `e1` shell function made `$!` the subshell, so `kill` missed the shim | I found a leftover shim (pid 512108, port 5191) after the first guide-form run, confirmed it was mine from /proc/512108/environ, killed it; E01 Step 9 now starts `env -i ... python3 ... &` directly | fixed in the guide |

## UNVERIFIED (claims left out or marked, and why)
- E01 Tier C session part (Step 10, a real Claude Code session and a real gateway): marked `UNVERIFIED (not run: needs a Claude Code session and a gateway)`; the non-Claude parts of it (setup, `--models-status`, `--help`, the refused `--tier` launch) were run on this Coder host.
- E01 Step 1 file owner and mode of `/etc/aidev02/aienv.d/defaults.sh`: set by the Coder template, outside this repository (seen `-rw-r--r-- root root`).
- E02 Steps 11 to 13 (open the PR with `/sc:pr-submit`, fetch your pushed copy, merge and release): `UNVERIFIED (not run: needs GitHub access)`. Step 12 HTTP 404 and a real-commit fetch were run read-only. Who holds merge rights, whether branch protection requires the `Tests` check, and raw.githubusercontent.com cache delay are GitHub facts outside the repo.
- E03: `check-config --roles`, `once` past the DISABLED/not_enabled gates, `once --dry-run` against GitHub, `run-all` for a repository that already has a configuration (label, Approved field, Project checks), a real `reset ISSUE --forfeit-guarantee` with an entry, a `state_dir` on a network filesystem: all marked UNVERIFIED with the reason.
- E04: `claim-status`, `stage-status` happy path, `complete` and `advance` past validation (GitHub writes), the launch-level guard refusing these verbs for a bound worker, the plan gate honouring `publish-ok`: marked UNVERIFIED. `handoff-create` repeated in the same clock second returns `already` (seen once) but is not in the guide because it depends on timing.
- Not verified by me: that `uv`-less testers have `python3` (E01 and E03 use plain `python3` as the installed ccsession itself does, ccsession:1102 and others).

## Housekeeping (for the orchestrator)
- Left on disk, created by me: /tmp/ws1-work.TixKuUEy/ (scripts, g-e01, g-e02, g-e03, g-e04, e04 fixtures), /tmp/ws1-home.* (throwaway HOMEs from mktemp), /tmp/pr-ws1-e03-<pid>/ (E03 negative-config fixture), and /var/tmp/e03/ (E03 fixtures, created before the owner rule that scratch folders stay under /tmp; I did not delete it because the rule forbids deleting outside /tmp).
- Removed by me: /tmp/e01 and /tmp/e02 (my own fixtures; literal path guard first). No process of mine is running (ports 5191 and 5192 free).
- The real `~/.claude`, `~/.local`, `~/.codegraph` were not written. `/etc/aidev02/aienv.d/defaults.sh` was only read. The only network use was read-only GETs of raw.githubusercontent.com (E02).
