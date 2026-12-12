# Review RV-E: workstream E, operator-facing human-test guides (docs/testing/master-51f0c9a1/sysop/E01 to E12)
Verdict: FAIL (one Blocking finding, a Safety item in the E05 Cleanup; everything else holds)

Scope read in full: all twelve guides (5,059 lines). Anchor: read-only checkout `/tmp/pr-anchor-51f0c9a1` (HEAD 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998), CLI `/tmp/pr-anchor-venv/bin/superclaude` (prints `SuperClaude, version 6.1.0`). Every re-run used the literal throwaway folder `/tmp/pr-RVE` with a per-command `HOME` (never `export HOME`), `env -i` where the guide does, and stand-in `gh` and `orca` scripts that log any call (E04 run: log stayed empty, so no GitHub or Orca call was made). The guides' `/tmp/eNN` and `/var/tmp/e03` folders were remapped to `/tmp/pr-RVE/eNN`. My folder is removed at the end.

Structure and gate check (all twelve): the twelve files exist; each has `Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)`, Capability, Audience, a `Gate` line, Source of truth, Est. time, Preconditions with "Privilege/gate satisfied", What you're verifying, Steps with Do / Expected / Pass-Fail, Negative / gate check, Cleanup, Overall result and Tester line (template `~/.claude/skills/sc-post-release-protocol/templates/sysop-test-guide.md`). Every step that needs GitHub, Orca, a Claude Code session, org admin or a paid model is marked `UNVERIFIED (not run: ...)` (E01 7 marks, E02 9, E03 8, E04 7, E05 13, E06 4, E07 5, E08 6, E09 8, E10 9, E11 9, E12 6). Text rule vs code gate is stated honestly in E04 (best-effort text pattern; grant row is the control), E09 ("operator-only by rule, not by code"), E10 (rules plus one real check), E11 (code gate `--apply`; coordinator limits are rules), E07 (per-script gates), E06 (record file), E03 (four code gates), E01/E02 (file/merge, "limit is advisory"). Weaker framing in E08 and E12 (see Notes).

## Checked (97 claims) - table: file:line | claim | how verified | result

| # | file:line | claim | how verified | result |
|---|---|---|---|---|
| 1 | E01:9 | env file `/etc/aidev02/aienv.d/defaults.sh` is `-rw-r--r-- root root`, not writable by workspace user | ran `ls -l`, `[ -w ]` on this workspace | holds |
| 2 | E01:9 | `DEFAULTS_FILE` models.py:109, `defaults_path` 325-333 | read source | holds |
| 3 | E01:76-77 | real file has one `CCSESSION_ACCESS=""` and one `CCSESSION_TIER_RULES="role:owner=tier1b+models ..."` line; 8 `T*_WINDOW` lines | ran Step 1 greps | holds |
| 4 | E01 Step 3 | status block (`2026-11-30.1 (bundled)`, tiers list, `Access: owner unknown starts on tier2 ... (CCSESSION_TIER_RULES, *)`) | re-ran at anchor | holds |
| 5 | E01 Step 4 | seven `Access:` lines and `tier2` (precedence, case-insensitive name) | re-ran | holds |
| 6 | E01 Step 5 | help lists 4 tiers with right models; three `exit=2` refusal texts; `PROFILE_*` for tier3 and `1B`; in-my-tiers exits 0/1; 0 files written | re-ran | holds |
| 7 | E01 Step 6 | `CCSESSION_ACCESS` only when no rules line; NOTE line; `tier0` | re-ran | holds |
| 8 | E01 Step 7 | six alice messages exit 2; bob exits 0,0,3,3; twostar exit 2 | re-ran | holds |
| 9 | E01 Step 8 | five advisory-bypass lines, `exit=1` for `CCSESSION_TIERS=0` | re-ran | holds |
| 10 | E01 Step 9 | real shim vs fake gateway: requests 1-7, HTTP codes, 8 shim-log lines, health line `True ['tier2','tier2b','tier3','tier4']`, both processes stopped | re-ran on ports 5191/5192 | holds |
| 11 | E01 Tier A | `ccsession --models-status` and `--help` write nothing (throwaway HOME) | ran, `find` = 0 | holds |
| 12 | E01:43,Cleanup | Tier C shim is stopped by Cleanup / `pgrep` prints `no test process left` | read `ccsession:1250-1265` (shim is `nohup`ed, detached, never self-exits) | WRONG for Tier C (Medium M1) |
| 13 | E02:9 | `DEFAULT_URL` models.py:59-62; refresh gated at `ccsession:2373-2375` | read source | holds |
| 14 | E02 Step 3 | status block, version `2026-11-30.1 (bundled)`, `Tier mode: off` | re-ran | holds |
| 15 | E02 Step 4 | `file://` accepted; 3 output lines; `cache holds the candidate`; etag 0 bytes; second check no change line | re-ran | holds |
| 16 | E02 Step 5 | 11 statuses (`rejected: unsupported schema 1` ... `older than cached`, plain path `failed: ValueError`) | re-ran | holds |
| 17 | E02 Step 6, 7 | lower version stays bundled; launch check with/without `CCSESSION_MODELS_REFRESH=0`; 3 cache files; 0 files under HOME | re-ran | holds |
| 18 | E02 Step 8 | real `master` served `2026-11-30.1`; second check `not modified`; quoted 64-hex ETag `"3b9baff4..."` | re-ran (network read only) | holds |
| 19 | E02 Step 9 | old `models.py` (`fab74603^`) has `_TIER` at line 62 without letter and rejects `tier1a` | re-ran with anchor git history | holds |
| 20 | E02:9,29 | branch-protection.md:11,15 (one approving review); release-procedure.md:24; test.yml:3-7 | read | holds |
| 21 | E03 Step 1 | 7 subcommands in order | re-ran | holds |
| 22 | E03 Step 2 | `config_invalid` fallback record, exit 2 | re-ran | holds |
| 23 | E03 Step 3 | six lines `configuration is valid ...`, `launch_account: unknown`, exit 0 | re-ran | holds |
| 24 | E03 Step 4 | 15 refusal messages and the `owner` warning case | re-ran | holds |
| 25 | E03 Step 5 | `init-state` modes 700/600/600, second run exit 6 | re-ran | holds |
| 26 | E03 Step 6 | `status` (exit 1), `slo` (exit 0), `--json` keys | re-ran | holds |
| 27 | E03 Step 7 | five `reset` outcomes, `audit.jsonl` appears | re-ran | holds |
| 28 | E03 Step 8 | `not_enabled`, `disabled` (+ `disabled since`), `lock_held` exit 75; 3 audit lines `gh_calls: 0` | re-ran | holds |
| 29 | E03 Step 9 | `sweep: error list_failed`, `orca was not found`, `unknown key` exits 1/2/2 | re-ran | holds |
| 30 | E03:25, Step 10 | `run-all` skips paths under `/tmp` (so `/var/tmp/e03`); lock exit 75; dry-run creates only the two folders | re-ran under /tmp: all five repos `skipped path_in_tmp`; read `repos.py:72-74` (`_in_tmp` tests `/tmp` only) | holds (rest of Step 10 UNVERIFIABLE here) |
| 31 | E03 cites | cycle.py:278, 382, 1150-1151; cli.py:446-450 | read | holds |
| 32 | E04 Step 1, 2 | 20 subcommands | re-ran | holds |
| 33 | E04 Step 3-5 | init modes; both plan hashes `769b2de2...`, `0243e914...`; 9 refusal words; `check-approval` 6 outcomes | re-ran | holds |
| 34 | E04 Step 6, 7 | adoption/approval rows, 12 outputs, state moves, revoked reopen, files listing | re-ran | holds |
| 35 | E04 Step 8 | `steps-check` sha `cfc83f85...`, 5 refusals; `route-floor` 7 outcomes incl. json sha `0c1303f2...` | re-ran | holds |
| 36 | E04 Step 9-11 | handoff create/mark/show (ids differ, revisions, `conflict`, `route-floor`); `publish-ok` (modes 700/600); `release-worker` 8 outcomes and file listings | re-ran | holds |
| 37 | E04 Step 12, 13 | `claim-status`/`stage-status`/`pending-list` refusals; `complete`/`advance` 11 refusals; no `gh`/`orca` call made | re-ran with logging stand-ins (log empty) | holds |
| 38 | E04:9 | gate cites cli.py:593-597,629-633,480; release.py:3-13; approval_record.py:337-338; WORKER-CONTRACT.md:455,469,471; STAGE_MOVES | read | holds |
| 39 | E05 Step 1-7 | body hash `7c5b821b...`; extract JSON (dropped N/A + duplicate); append/verify/append; tamper exits 3/4/3; ID defusing (`0`,`1`,`4:- REQ-7002`); no stale file; fenced block | re-ran with anchor skill | holds |
| 40 | E05 Step 8 | `origin_repo.py` 9 outputs and exits | re-ran | holds |
| 41 | E05 Step 9 | `issue_prepare.py` 7 `error:` lines exit 2 | re-ran | holds |
| 42 | E05 Step 10-12 | prompt `written` x2, `--submit needs --level full`, `lp-*` lines, lines 7 and 9, `--help` usage | re-ran | holds |
| 43 | E05:9-11 | gate cites SKILL.md:102,117,195-196; claim.md:18-19; origin_repo.py exit codes 1/3 | read | holds |
| 44 | E05:336 | `example-org/demo-repo` "does not exist" | read-only GET: repo 404, but account `example-org` exists (200) | holds today, fragile (Medium M3) |
| 45 | E06 Step 3-4 | 52-cell level matrix (`sid-w`,`sid-f`,`sid-fs`,`sid-bad`) | re-ran against anchor hook | holds |
| 46 | E06 Step 5 | full message order and `Note:` lines | re-ran | holds |
| 47 | E06 Step 6, 7 | tamper/escape/`gh api`/quoted-text over-block; Skill and Edit cases | re-ran | holds |
| 48 | E06 Step 8, 9 | `pending` nonce file mode 600, bind once, `degraded`; no-session-id block; subagent; 4 `pending` cases incl. argparse error | re-ran | holds |
| 49 | E06 Step 10, 11 | approval only from `/sc:implement` at worktree; fail closed / open; 64 KB message | re-ran | holds |
| 50 | E06 Step 12 | pre-push table, 9 rows, all texts and exits 0/1/2 | re-ran | holds |
| 51 | E06 Step 13, 14 | identity script outputs, `exit=3`, empty `jobs` dir, hook-mode JSON, `bogus` record exit 2; release | re-ran | holds |
| 52 | E06:8 | stamps `launch-level-guard-version: 5` (line 10), pre-push `: 3` (line 2); hooks.json registrations; install_hooks.py:94-96; orca_worktree.py:1021,1168-1170; rm hint guard:110 | read | holds |
| 53 | E06 Step 15 | design doc: live refusal of L2 hook "not observed" | read design doc status line and section 19.8 text | holds |
| 54 | E07 Step 2 | 14-command table, non-Bash/bad JSON/empty exit 0, five-line block message, `orca-ide` allowed | re-ran | holds |
| 55 | E07 Step 3 | 18 Stop cases: exits, orca-call counts, log-row fields, single call `orchestration worker-list --limit 20 --json` | re-ran with stand-in orca | holds |
| 56 | E07 Step 4 | 12 ledger cases incl. exit-3 log text | re-ran with stand-in superclaude | holds |
| 57 | E07 Step 5 | 22 estimator cases and the 18-line `guard.log` | re-ran | holds |
| 58 | E07 Step 6 | fail-open/closed text at lines 63-72, 102-113, 27-28 | read | holds |
| 59 | E07:9-12 | hooks.json:105-114, 191-200; install_hooks.py:97-98; issue-estimator.md:5-12; worker-stop-guard.sh:22,36,168; claim.md:82 string; run-ledger.md registration entry | read | holds |
| 60 | E08 Step 1 | ten options, help head | re-ran | holds |
| 61 | E08 Step 2 | 87 lines, header, `600 59767`, snapshot key list, counts, 80 rows | re-ran | holds |
| 62 | E08 Step 3, 7 | 0 orca calls, 0 files under HOME; 7 refusals with texts and exits | re-ran (stand-in orca log) | holds |
| 63 | E08 Step 4, 5, 9 | width/ascii/colour results (24 lines, 1, 0, 0); sweep age states; `--sweep-max-age 0` refused; `--run` replay 87 lines | re-ran | holds |
| 64 | E08 Step 6 | line counts for the 10 fixtures (9,12,10,16,87,8,12,11,10,10) and `injection` text | re-ran | holds |
| 65 | E08:8 | commands.py:67,70 constants `True`; 198-212; adapter.py:29,32,177,188 | read | holds |
| 66 | E09 Step 2, 3 | sweep refusals with exact messages, `ls -A` shows only `.git` | re-ran | holds |
| 67 | E09 Step 4 | ledger `--add` refusals, `orca-failure`, `hook_added` row | re-ran | holds |
| 68 | E09 Step 5 | sweep JSON fields, file list incl. archive and `.bak`, report header, "could not determine" lines | re-ran | holds |
| 69 | E09 Step 6, 7 | ask id, counts, relay `--check`/`--send` outputs, `reply_observed`, `uncertain` + `duplicate_possible` | re-ran | holds |
| 70 | E09 Step 8 | net-status/install-net failure JSON, 8 `contract keep` refusals, modes 755/700/600, receipt keys, BYTE-IDENTICAL, `unchanged`, `ok`, different-bytes refusal, `original changed after admit` | re-ran | holds |
| 71 | E09:8-13 | gate cites sweep.md:18, WORKER-CONTRACT.md:24, asks/commands.py:73, net.py:7-8, contract.py:6, probes.py:290-292; `asks`/`contract` absent at v6.0.0 | read; `git cat-file` on v6.0.0 | holds |
| 72 | E10 Step 1 | `install --list` names and totals 15/38/30 | re-ran | holds |
| 73 | E10 Step 2 | loader 7 cases (exit 3,0,4,3,3,3,0), no file written | re-ran with stand-in orca | holds |
| 74 | E10 Step 3 | 8 placeholder refs and 2 non-placeholder; `coordinator`/`orchestrator` commands absent | re-ran | holds |
| 75 | E10 Step 4 | 5 contract headings at lines 9,28,51,81,481; never-as-worker list; 11 `no-section`; `23` | re-ran | holds |
| 76 | E10 Step 5, 6 | six `branch-landed.sh` refusals; nine `settle.sh` cases | re-ran | holds |
| 77 | E10:7 | `coordinator.md`, `closeout.md` absent at v6.0.0 | `git cat-file` | holds |
| 78 | E11 Step 1 | help text (both) | re-ran | holds |
| 79 | E11 Step 2 | 8 usage mistakes, exit 64, texts | re-ran | holds |
| 80 | E11 Step 3 | fail closed: `failed:` line, empty table, summary, exit 69 x3, two `prune-*` files | re-ran | holds |
| 81 | E11:216-220 | archive writes without `--apply`; `--as` dry run until `--apply`; retire dry-run text; `fetch=bool(args.apply)` | read worktree_cleanup.py:5028-5100 | holds |
| 82 | E11:7 | script and `worktrees.md` absent at v6.0.0 | `git cat-file` | holds |
| 83 | E12 Step 1 | `--help` text, exit 0 | re-ran | holds |
| 84 | E12 Step 2 | 9 usage errors exit 64 with texts | re-ran | holds |
| 85 | E12 Step 3 | 3 rulesets in order; digests `c13da6e5...` and `df3b7f37...`; file list | re-ran | holds |
| 86 | E12 Step 4, 5 | exit 69 lines; apply refusals; `ls` shows no `out` folder | re-ran with no `gh` on PATH | holds |
| 87 | E12:9-12 | cites 969-972, 466-470, 644-650, 849-860, 366-369, 239-245, 211, 33-35, 105-107 | read | holds |
| 88 | E12:155,157 | integration file identical to master file apart from name and ref; bypass `actor_id` 5, `pull_request` | `jq` diff and grep | holds |
| 89 | E12:7 | script absent at v6.0.0; five commits since | `git cat-file`, `git log` | holds (also absent at v6.1.0) |
| 90 | all | `Anchor:` line, Gate line, template sections present in all 12 | grep | holds |
| 91 | all | referenced repo paths under `src/ docs/ scripts/ tests/ .github/` exist at the anchor; link `../../../developer-guide/branch-protection-multi-repo.md` resolves | scripted existence check | holds |
| 92 | E05:456-457 | Cleanup deletes only folders the guide made | read | WRONG (Blocking B1) |
| 93 | E07:327 | live probe `orca worktree create --name probe` is safe if hook fails | read | weak (Medium M2) |
| 94 | E03/E04/E01/E02 | every `rm` limited to a folder the guide creates (E03 only `/var/tmp/e03`, literal, `[ ! -e ]` guard; run-all skip of /tmp confirmed) | grep of all `rm`/`mv`/`kill`/`worktree rm` lines, read each | holds (except 92, 12) |
| 95 | E06, E07, E08, E09, E10, E11, E12 | cleanup `rm -rf` is guarded by a `case` on the folder prefix | read | holds |
| 96 | all | no step writes a real GitHub repo/issue/ruleset outside a clearly fenced, UNVERIFIED, sandbox/test-repo tier (E02 T-C, E03 T-C read-only, E05 T-C, E09 B, E10 B, E12 B) | read all tiers | holds, see Notes |
| 97 | all | no step touches the real home except read-only reads (`~/.claude/settings.json`, `ccsession.env`, `commands/sc/issue.md`) and the declared Claude Code sessions | read all | holds |

## Blocking findings
| id | file:line | what is wrong | evidence | corrected text (exact replacement) |
|---|---|---|---|---|
| B1 (Safety) | `docs/testing/master-51f0c9a1/sysop/E05-sc-issue-claim-create-criteria.md:457` | The Tier C cleanup tells the reader to "delete `.dev/issues/` in the sandbox clone". That is the parent folder of every issue folder in the clone, not a folder this guide made (the guide's runs make `.dev/issues/<N>/`, `.dev/issues/<M>/` and `.dev/issues/draft-*`). The text itself says the folder is untracked on purpose, so a deleted folder cannot be restored from git. It breaks the rule "no step deletes outside a folder the guide itself creates". The same line also says "`orca worktree rm`" with no selector. | E05:457 (read); `.dev/issues/` holds one folder per claimed issue (E05:397,428); `commands/issue.md:118` says the command never stages it | `- Tier C: unassign yourself, close or delete the sandbox issues and comments you made, remove the Orca worktree `issue-<M>` that step 18 created (`orca worktree rm` with the selector for that one worktree; check `orca worktree rm --help`), and delete only the folders this guide's runs made in the sandbox clone: `.dev/issues/<N>/`, `.dev/issues/<M>/` and any `.dev/issues/draft-*` from step 19. Run `ls .dev/issues` first and leave every other folder alone. The folder is untracked on purpose (the command never stages or commits it, `commands/issue.md:118`), so a deleted folder cannot be restored from git.` |

## Medium (follow-up candidates)
- M1 (E01:495, Cleanup): After Tier C, the shim that `ccsession` started (`nohup python3 .../c-home/.claude/skills/ccsession-tag/local-gateway-alias-proxy.py`, detached on purpose, `ccsession:1250-1265`; no idle exit in the shim) is not stopped. Cleanup only lists it with `pgrep`, says it "must print `no test process left`", and then runs `rm -rf /tmp/e01` anyway. A tester who ran Tier C is left with a loopback listener on 5197 running from a deleted folder and no safe stop command (the guide forbids `pkill -f local-gateway-alias-proxy.py`). Fix: add "if `pgrep` prints a line, check it is `python3 /tmp/e01/c-home/...` and `kill` that one process id, then rerun `pgrep`; only then `rm -rf /tmp/e01`" and make the `rm` conditional on the empty `pgrep`.
- M2 (E07:327, Step 7.1): the live negative probe asks a real Claude Code session on a real host to run `orca worktree create --name probe` with no `--agent`. If the hook is not registered it creates a real Orca worktree (the text says so and gives a remedy). Safer: add a base branch that cannot exist (for example `--base-branch no-such-ref`) so Orca refuses even when the hook is absent. Also name the selector for `orca worktree rm`.
- M3 (E05:336 and E10/E12 fixtures): the "does not exist so it cannot write anywhere" argument rests on `example-org/demo-repo`. At review time that repo returned 404 but `example-org` is a real GitHub account (HTTP 200); anyone can create that repo later. Use a name GitHub cannot own, or add a first step in Tier B that prints `gh repo view example-org/demo-repo` and stops unless it fails. Tier C of E05 has no step that prints and checks `git remote get-url origin` before the first live claim; add one.
- M4 (E05 Step 9 and Cleanup): `T=$(mktemp -d)` is not under the guide's `/tmp/e05.` prefix and Cleanup gives no guarded command for it ("Remove only those"); give `case "$T" in /tmp/tmp.*) rm -rf -- "$T" ;; esac` or create it with `mktemp -d /tmp/e05t.XXXXXX`.

## Notes
- E12:8: "gated three ways" is followed by four bullets (dry-run default and `--confirm`, digest, GitHub admin, upstream org refused).
- E12 Part B Step 8 is a live write of three rulesets. It is fenced (test repository you created, dry run first, digest gate, upstream org refused in code, rollback lines, UNVERIFIED mark) and is the capability itself, so I do not grade it. The fence for the test repository is prose only.
- E08:8: the Gate line says "read-only" but does not say that nothing in the code limits who may run `observe` (operator-only by habit, not by code). E09 states this plainly; E08 should too.
- E07:106 ends "(see the ledger)": that points to a writer's ledger the reader does not have. Say "this is a known gap of the gate" instead.
- E01 (Steps 3-9) and E02 (Steps 3, 9) call bare `python3`. A person is fine; an agent in this repository is blocked by the UV-only hook (I ran them through a wrapper that execs the uv-managed interpreter, and confirmed the same outputs). Consider noting that.
- E01:111, E02:102, E04:94, E03:102: the "run Cleanup first" advice sends the tester to `rm -rf` a fixed `/tmp/eNN` or `/var/tmp/e03` that may belong to someone else. A one-line "check it is yours" would do.
- E03 Step 10's positive output (`Fresh: would_generate`, etc.) needs a path outside `/tmp`; I confirmed the reason (all five repos skip as `path_in_tmp` under `/tmp`, `repos.py:72-74`) but did not create a folder outside `/tmp`.
- E05:456: `orca worktree rm` and E07:327 give no selector; the project rule shows `orca worktree rm --worktree name:<name>`.
- Version framing: all twelve guides say "anchor 51f0c9a1, version metadata 6.1.0, untagged" and compare to `v6.0.0` only through `git cat-file`; I found no statement that treats master behaviour as `v6.1.0` tag behaviour. `v6.1.0` is an ancestor of the anchor (1,005 commits behind); `apply_org_rulesets.py` and `asks/` are absent at `v6.1.0` too, consistent with the guides' wording.
- Values that grow with the clock (sweep ages, `evidenceAge` hours in `observe`, the file mtimes) differ from the "seen when written" numbers; the guides say so and use placeholders for them.

## What I could not check
- Anything needing GitHub writes, a real Orca, a Claude Code session, a paid model or org admin: E01 Tier C (Step 10 session part), E02 Steps 11-13, E03 Step 11, E04 Step 14, E05 Tier B (Step 13) and Tier C (Steps 14-20), E06 Step 15, E07 Step 7, E08 Steps 8 (needs a terminal) and 10, E09 Steps 9-12, E10 Steps 7-10, E11 Steps 5-8, E12 Part B. Their expected results are code-derived and marked UNVERIFIED, which is the right outcome.
- E03 Step 10 end to end (needs folders outside `/tmp`, which this review may not create).
- Whether an anchor install writes the hook registrations shown in E06 Step 1 and E07 Step 1 into an installed `settings.json` (no install allowed); I checked `hooks.json` and `install_hooks.py` instead.
- About 60 of the several hundred `file:line` citations were checked one by one (those listed above); the rest I only spot-compared through the real outputs.
