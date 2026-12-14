# Review RV-D: workstream D user-facing human-test guides (docs/testing/master-51f0c9a1/user/D01-D13)
Verdict: PASS

Anchor: 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998. CLI: /tmp/pr-anchor-venv/bin/superclaude (6.1.0), sources: /tmp/pr-anchor-51f0c9a1.
Transcript used for D01 citations: /tmp/c-e2e-raw-run3.txt (docs/testing/master-51f0c9a1/c-e2e-transcript.txt did not exist yet).
Method: every free, local step of D02-D13 Tier A and Tier B was re-run at the anchor with a literal throwaway folder under /tmp/pr-RVD* and `HOME` set per command (never exported), then compared with the guide's expected result. D01 steps that need `pipx`, network or a real install were not run (brief: no installs); they were checked line by line against the transcript. Every temp folder I made was removed at the end (literal paths only).

## Partition inventory (S6 proposed 13 user guides, U01-U13; the plan maps S6 `Unn` to guide `Dnn`)
All 13 are present, ids D01 to D13 with no gap: D01 install-upgrade-doctor (U01), D02 mcp-servers (U02), D03 codegraph-graph-impact (U03), D04 routing-help-recommend (U04), D05 plan-implement-troubleshoot (U05), D06 pr-submit (U06), D07 ccsession (U07), D08 hooks-freshness-pragmatic (U08), D09 reflect (U09), D10 swarm (U10), D11 eval-harness (U11), D12 init-lite-ic (U12), D13 cleanup-audit-swarm-wizard (U13). Each S6 step list (U01..U13) is covered in substance (U01 install-skill nonesuch is D01 Step 14; U05 `--handoff task` stop is D05 Step 8; U08 Stop hook is D08 Step 1/12; U12 "init-lite without --context-optimized" is D12 Step 2).

Structure check (scripted grep over all 13): line 3 is `Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)` in all 13; each has Preconditions, What you're verifying, Steps with one `**Do:**`, one expected result and one `**Pass/Fail:**` per step (step counts 28/17/20/17/10/13/15/17/20/17/15/14/16, Pass/Fail counts equal), Cleanup, Overall result and Tester line. Edge cases section: present in 11 of 13 (D08 and D12 have none; the template marks it optional). Steps that need Claude, GitHub, Orca or a paid model are marked `[CLAUDE-SESSION]`, `[EXTERNAL]`, `[PROXY]` or `UNVERIFIED (not run: ...)` / "Derived, not run" (the writer brief accepts "derived from code" as the alternative to UNVERIFIED).

## Checked (n claims) - table: file:line | claim | how verified | result (holds / WRONG / UNVERIFIABLE)
| # | file:line | claim | how verified | result |
|---|---|---|---|---|
| 1 | D01:137 | `--version` = `SuperClaude, version 6.1.0`; `version` = `SuperClaude version 6.1.0`; main.py:554 | live run; sed main.py:554 | holds |
| 2 | D01:149 | `--help` lists exactly 19 groups in the stated order; none of the retired ones | live run; T:42-62 | holds |
| 3 | D01:165 | `install --list` counts 15/38/45/30/53 with 0 installed; codegraph `User registration: absent`; retired MCP both `absent` | live run in throwaway HOME | holds |
| 4 | D01:166 | `doctor`: 7 lines, 6 ok + `ccsession installed` failed, `1/7 checks failed`, exit 1; PATH suffix only when `.local/bin` is not on PATH; codegraph detail line | live run (suffix seen because I did not add .local/bin; guide says so); doctor.py:121-129 | holds |
| 5 | D01:178-195 | install phase lines (15 core, 38 commands, 45 agents, 30 skills, 21 hooks, merge events=8 added=19, 53 templates, rules 21, styles 1, defaults 27, codegraph 1.6.2, retire lines, host-dependent lines) | T:64-70, 88, 134, 185, 219, 223, 246, 248, 253, 312-322, 325, 328 | holds (14 cites) |
| 6 | D01:25-29 | tag v6.1.0 counts 12 core / 34 / 48 / 26 / 18 hooks | T:1067, 1170-1176 | holds |
| 7 | D01:30 | tag lists 16 groups (master 19) | `git show v6.1.0:.../main.py`: 6 `@main.command` + 10 `add_command` = 16 | holds |
| 8 | D01:21 | anchor is 1005 commits past v6.1.0 | `git rev-list --count v6.1.0..51f0c9a1` = 1005 | holds |
| 9 | D01:31 | tag `install_core.py` imports only `same_content`; anchor also `backup_if_differs` | `git show` both | holds |
| 10 | D01:32 | `rf-team-lead` absent from retired data at tag, present at anchor | `git show ... \| grep -c` = 0 / 1 | holds |
| 11 | D01:33,311 | `MIN_DAYS = 90` at both; v6.0.0 used 365 at line 57 | git show v6.1.0, v6.0.0 | holds |
| 12 | D01:34 | doctor.py, install_skill.py, update.sh, install_retired_files.py identical tag vs anchor | `git diff --stat` empty | holds |
| 13 | D01:323 | removed groups roadmap/sprint/ic/prd/cleanup-audit/cli-portify/tasklist: `Error: No such command`, exit 2 | live run, all 7; T:886-903 | holds (see Note N1: tasklist adds "Did you mean 'asks'?") |
| 14 | D01:342 | `install-skill nonesuch --target X`: stdout Installing line, stderr `Skill 'nonesuch' not found`, exit 1, folder not created | live run (guide marked it derived) | holds |
| 15 | D01:195,606-607 | plugin list, playwright warning, edge-case rows | T:316-318, 2623, 2645, 2985-2997 | holds |
| 16 | D01:361,372 | seed install counts 34/48/26/18/12, "9 of 9" retired agents | T:1164-1178 | holds |
| 17 | D01:418-441 | upgrade: Saved 5 core / 13 commands / 37 agents / 19 templates / 1 rule / 1 style; settings merge `added=1 replaced=18`; 8 Removed + 1 Kept agent lines | T:1198-1222, 1228, 1268-1270, 1336, 1417, 1440-1441, 1503, 1528-1532, 1545-1556 | holds |
| 18 | D01:462-466 | Step 19 totals 78 = 13+1+1+2+5+37+19; skills=0; `CLAUDE.md was overwritten` | T:1557-1563, 1620, 1643, 1944 | holds |
| 19 | D01:478,490,504 | steps 20-22: 45 available / 46 installed; doctor exit 0 with kept agent; rm exit 0 and "0 of 9" | T:1662, 1704, 1753, 1787, 1844, 1846-1856, 1878-1880, 1943 | holds |
| 20 | D01:520,542 | Step 23 `before=78 after=79`; Step 24 71 / 5 / 4 | T:1900-1908, 1910-1915, 1936-1944; arithmetic 13+1+1+37+19=71, 80-71-5=4, 65+15=80 | holds (derived part labelled) |
| 21 | D01:563 | update.sh: exit 0, sync counts 30/45/38/20/52, doctor healthy, `counts` 38/45/30/21 | T:3079-3081, 3349-3367, 3371-3378; update.sh and Makefile `sync-dev` write only inside the clone | holds |
| 22 | D01:275 | second install lines (Skipped 15/38/45/30/21/53, merge `added=0 skipped-existing=19`, Rules 0/21 kept, new saved copy only settings.json) | T:595, 617, 664, 716, 755, 778-782, 787, 846, 861, 863-864 | holds |
| 23 | D01:307-309 | retention (a)(b)(c): null vs 90, 500 kept, 7 raised to 90, bad JSON exit 3 | T:865-884 | holds |
| 24 | D01:308 | "the label the script printed in run 2 said 365" | T:868 of run 3 says 90; only run 2 said 365 | holds for run 2 only, see Medium M1 |
| 25 | D01:596 | "In run 2 the real home changed in `~/.codegraph/telemetry-queue.jsonl` (T:3385-3393)" | T:3385-3393 of run 3 shows `~/.claude/skills/ccsession-tag/MODEL-TIERS.md` changed (another session), not telemetry-queue | stale vs final transcript, see Medium M1 |
| 26 | D02:62 | `mcp --help` options exactly `-s/--servers`, `--list`, `--scope`, `--dry-run`, no `--uninstall` | live | holds |
| 27 | D02:75-90 | dry-run menu, 11 lines, no serena | live | holds |
| 28 | D02:106,119,132 | serena refused exit 1 (both forms); `--uninstall` exit 2; no terminal exit 1 | live | holds |
| 29 | D02:147,172 | litellm and tavily dry-run previews (placeholder kept, `DEFAULT_PARAMETERS`) | live | holds |
| 30 | D02:190 | codegraph `--scope project` refused exit 1; user scope dry-run line | live | holds |
| 31 | D02:203,217 | `--list` layout, total line; `--list --dry-run` and `--scope bogus` exit 2 | live | holds |
| 32 | D02:237-241 | project-scope register, `.mcp.json` content, `claude mcp get` pending approval, second run "Already installed" | live with real `claude` in throwaway HOME | holds |
| 33 | D02:257 | litellm registered with literal `${LITELLM_API_KEY}`, `Needs authentication` | live | holds |
| 34 | D02:271 | no-node PATH run stops with 2 messages, exit 1 | live (no node in /usr/bin here) | holds |
| 35 | D03:40-41 | codegraph 1.6.2 pin: CODEGRAPH.md:34, install_codegraph.py:26, MCP_TOOLS line 35 | sed at anchor | holds |
| 36 | D03:115 | fixture line numbers: parse_config :1, load_settings :5, test :4 | live codegraph output | holds |
| 37 | D03:129-137 | fresh fixture `Not initialized` text | live | holds |
| 38 | D03:153 | AUTOINIT=0: `exit=0 stdout=[]`, no `.codegraph`, state empty | live (anchor hook) | holds |
| 39 | D03:170-189 | hook builds index: `.gitignore` + `codegraph.db`, log lines ending `Done`, `10 nodes, 13 edges`, status `Index is up to date` | live | holds |
| 40 | D03:204 | second hook run does not grow the log | live: before=232 after=232 (guide's own sample was 242; test is equality) | holds |
| 41 | D03:218 | hook outside git: exit 0, no output, folder stays empty | live | holds |
| 42 | D03:234 | callers / `affected` JSON / `node --symbols-only` output | live | holds |
| 43 | D03:67,190 | hooks.json:23-32 matcher `startup`, timeout 5; hook lines 11, 21, 24-25 | sed at anchor | holds |
| 44 | D04:50 | `install --list`: 15 core files in order, counts, `0` retired files | live | holds |
| 45 | D04:66 | level-table markers at 11 and 25, 3 rows, lines 2/8/10/12 | awk/grep on anchor core/HOW-WE-WORK.md | holds |
| 46 | D04:99-103 | ISSUE-* headings and markers (lines 15/18/21/24/27/77/313/369, ISSUE-FULL:11 extra hit), tier rows, rule 10 | grep at anchor | holds |
| 47 | D04:14 | "six" wording at help.md:3,65,73,103; recommend.md:74; SKILL.md:226 | grep at anchor | holds |
| 48 | D04:313,327 | routing rows small-change/simple-plan/feature-existing at HOW-WE-WORK.md:326-328; help.md:67,69,73,79-81 | sed | holds |
| 49 | D04:151 | recommend help text | live | holds |
| 50 | D04:170-174 | cache get miss exit 1; dispatch miss / native / low-confidence JSON; no file created | live | holds |
| 51 | D04:194-199 | cache put refusals, commit, get, dispatch hit; yaml `schema_version: 2`, `sc-recommend-cache/v0.2` | live | holds |
| 52 | D04:219-222,390 | telemetry append, bad value error list, `eval run` default, `--key` required, eval subcommands | live | holds |
| 53 | D05:49 | six `pragmatic.md` lines 241-246 in that order | live grep -n -o | holds |
| 54 | D05:48,50 | Pragmatic hook prints `SubagentStart`, `PRAGMATIC MODE ACTIVE`, blank, `# Pragmatic Mode`; hooks.json SubagentStart pair | live, jq on anchor hooks.json | holds |
| 55 | D05:64 | missing style file: stderr text, exit 1, empty stdout | live | holds |
| 56 | D05:120 | fixture: `5`, `NameError: name 'Path' is not defined`, `5`, clean git | live with `uv run --no-project` | holds |
| 57 | D05:244 | id subject `renameTheFunctio` | rule input-parse.md:24 applied by hand (16-char cut) | holds |
| 58 | D05:213 | `--handoff task` stop message | brainstorm SKILL.md:107 read | holds |
| 59 | D05:168,173; commands/troubleshoot.md:51,54,56 | `--fix` row, `--depth` row, default report folder | sed at anchor | holds |
| 60 | D06:58-60 | grep lines 46,47,53,54,55; `--yes` count 0 in both files; eight scripts in order | live | holds |
| 61 | D06:79-84 | `parse_args` defaults `3 4 30 600 300 0 draft`, cap 6, poll min 30, `--yes` exit 2 | live with anchor python | holds |
| 62 | D06:101-103 | `pr_head_ok`, `push_parent_ok`, `plan_gate_ok` truth tables | live | holds |
| 63 | D06:128-135 | `gh pr checks --help` has `--json` (count 2); `import superclaude.pr_submit.ci`; 6 script argument errors, exit 2 | live | holds |
| 64 | D06:165-168 | plan gate A ok exit 0 / B refused two codes + two stderr lines exit 1 / C no-base error exit 1 | live in a mktemp repo | holds |
| 65 | D06:413-417 | edge rows (`--monitor 4`, `--conflict-max-tier 3`, `--merge-guard maybe`, `--pr 0`, silence clamp 600) | live | holds |
| 66 | D07:79-94 | help lines and `CCSESSION_MODELS_REFRESH=0` count 1 | live anchor ccsession | holds |
| 67 | D07:114-151 | Step 3 empty-home outputs and exits (9 commands) | live | holds |
| 68 | D07:171-173 | retention warnings for 20 days and unset | live | holds |
| 69 | D07:232-243 | Step 5 six printed lines | live | holds |
| 70 | D07:259-272 | `--here`, `--here --all`, `--list` rows and removed-worktree section | live | holds |
| 71 | D07:296-303 | launches: new/resume/-dash/untagged/CC_CLAUDE_FLAGS/CCSESSION_PERMISSIONS, topics folder, `ORIGIN=human` under a pty | live (pty via `script`) | holds |
| 72 | D07:330-335 | invalid/empty label, check-name, auto-name, `--rm`, lost conversation, `--ask </dev/null` | live | holds |
| 73 | D07:392-398 | origin rule agent / human / agent | live | holds |
| 74 | D07:428-437 | hook writes markers `agent` and `human` | live | holds |
| 75 | D07:459-470,489-498 | classify dry run counts 4/4/2; `--apply`; hidden lines 5 then 4; mark messages | live | holds |
| 76 | D07:516-531 | prune dry run, `--apply </dev/null` exit 2, bad days exit 2, 8 transcripts | live (sizes 47 B vs guide 43 B only because my path is 4 characters longer) | holds |
| 77 | D07:353-377 | `--ask` Enter exit 0, Ctrl-D exit 1, timeout exit 1 | live under pty (typed-text case not conclusive in my harness, see N6) | holds (3 of 7) |
| 78 | D08:52-69 | 12 registrations and the 19-by-event split 4/3/1/5/2/2/1/1; `freshness-file-changed.sh` exists but unregistered | jq on anchor hooks.json | holds |
| 79 | D08:107-124 | UV-only gate, ten inputs, texts and exits | live | holds |
| 80 | D08:181-184 | freshness gate no_read, create, recent_read, read_too_old (2000s) | live | holds |
| 81 | D08:202 | post-read file change NOT detected until a changes row exists; `ls state` = reads.jsonl, tool-call-counter | live | holds |
| 82 | D08:221-237 | session-start and three prompt envelopes; `changes.jsonl` emptied to 0 | live | holds |
| 83 | D08:268-271 | auggie warn / nag / sticky clear / DISABLE; 3 log rows | live | holds |
| 84 | D08:295-310 | subagent policy injection, skip with CLAUDE.md import, counter 1/3/2 | live | holds |
| 85 | D08:326,341-352,367,379-388,404 | Pragmatic with/without style, session-init text, Stop hook row, 6-row telemetry log, step 14 edge cases | live | holds |
| 86 | D09:88-104 | reflect help lines and exit-code sentence | live | holds |
| 87 | D09:117-132,151-155,177-186 | contract-status missing (all fields), `--validate`, recursion breaker | live | holds |
| 88 | D09:205-208 | `--onboard` count 0, `SKILL.md:736` | grep at anchor | holds |
| 89 | D09:272-280,296-302 | `--print-command` / `--dry-run` text, default model `opus`, `my-model`, no files | live (stand-in claude first on PATH) | holds |
| 90 | D09:323-368 | Step 9 degraded null-convergence: files, exit 11, `.reflect-exitcode`, reflect_post block, prompts.log | live | holds |
| 91 | D09:385-424 | Step 10 pass 0.9 exit 0; Step 11 resume skip | live | holds |
| 92 | D09:443-462 | Step 12 low-convergence, degraded-subrun-partial, degraded-tier1 (all exit 11) | live | holds |
| 93 | D09:488-512 | Step 13 dirty blocks exit 2, clean passes, worktree list; known defect (unstaged-only edit not detected, `audit_tree_dirty: false`) | live, defect reproduced | holds |
| 94 | D09:547-603 | Step 14 three blocked rules exit 2; Step 15 config stops (`.claude/skills`, base-unresolved x2, `--base master`) | live | holds |
| 95 | D09:623-668 | Step 16 `--fix` on degraded applies nothing (1 new prompt, 0 remediation); Step 17 traceback exit 1 + sidecar `runner-error` | live (my T2Model04+ were not unset, so the final message text differed; the guide unsets all nine) | holds |
| 96 | D10:89-110,127,148-159 | subcommands, run options, validate-lenses `9 entries inspected, 8 validated`, scaffold piped into validate | live | holds |
| 97 | D10:179 | target.md 68 bytes, sha256 `53bc3adf...` | live | holds |
| 98 | D10:201-216 | six rejections (custom, `--custom-prompt-dir`, scaffold custom, unknown lens, reviewers 5, tui+detached), no `neg` folder | live | holds |
| 99 | D10:237-258,296-316 | fresh run file set (16 entries with -A), same set with explicit stub; contract fields; stub text `stub:lens-default-model-0:f34b2ba56163e1cf`; `done.json` content | live | holds |
| 100 | D10:337-376 | status exits/messages, `--watch`; logs 8 lines, JSONL, tail, missing folder exit 2 | live | holds |
| 101 | D10:397-442 | job file / stdin modes; `--resume` skipped=3, raw bytes unchanged, mismatch exit 2 | live | holds |
| 102 | D10:479-503,531-552,581-587 | detached run completes with full set and `terminal_status=success`; attach/kill (stand-in tmux), killed done.json; openai_compat without credentials exit 1 | live with tmux | holds |
| 103 | D10:624-634 | all 11 edge rows (tiny target, output is a file, mutual exclusion, force-relens, resume+tui, bad JSON, bad transport, count 9 clamp, partial exit 1, TMUX nested x2) | live | holds |
| 104 | D11:82-100,119-137 | eval subcommands, run options, `list` 15 suites / 59 evals | live | holds |
| 105 | D11:158-177,196-199 | `describe` YAML/JSON/`--eval`; SuiteNotFound and EvalNotFound exit 2 | live | holds |
| 106 | D11:220-236 | `doctor --json --no-mcp`: 11 rows, soft skips, exit 0 | live | holds |
| 107 | D11:258-273 | scratch-root rule: sub-folder ok and not created, bare root and out-of-root refused exit 2 | live | holds |
| 108 | D11:313-329,353-365 | bare root refused exit 2; run under `t1` writes `.dev/eval-runs/<date>/<run>/` with `homes`, junit, summary.*; totals 17 skipped; junit counts | live | holds |
| 109 | D11:384-390,410-419,439-449 | `--verbose`/`--json`, `--eval` filter, unknown id leaves run folder, null executor 17 PASS in 0.26s | live | holds |
| 110 | D11:471-480 | coverage gate: with auggie matcher in settings.json exit 2 and `coverage_missing:` marker; with empty HOME passes 3 skipped | live both branches | holds |
| 111 | D11:501-507 and edge rows | default output folder under cwd; `--timeout-mult 0`, `--max-disk-mb -1`, `--parallel 99` → 15, out-of-root exit 2, `--suites-dir` empty | live | holds |
| 112 | D12:62-87 | `ic` not a superclaude group (count 0, exit 2); init-lite option block | live | holds |
| 113 | D12:103-107,128-149 | missing `--context-optimized` exit 2; dry run on empty folder, nothing written | live | holds |
| 114 | D12:167-181 | `ic --help` text without sourcing AIENV | live | holds |
| 115 | D12:214,236-272 | 10 seeded files; 7 surfaces, 40433 bytes, 10111 tokens; table rows and sort order | live | holds |
| 116 | D12:293-339 | report write/overwrite; scaffold keep / `--force` rewrite | live | holds |
| 117 | D12:369-391 | context files refused (3 cases), marker rules, `--force` inside `.dev/superclaude/` only | live | holds |
| 118 | D12:443-470 | `ic` default / `--no-yolo` / alias / preset / `-S` wins / forwarded args, stderr summary only on a tty | live under pty with stub claude | holds |
| 119 | D12:497-519 | `ic` refusals (unknown preset, unknown slot, missing value x2, `-H HOME` literal, bad AIENV, missing file warning, exec 127) | live | holds |
| 120 | D13:77,96-100,118-126,144-147 | 19 commands; `cleanup-audit` group gone exit 2; install list lines; headers at lines 2/6/2/7 | live + grep | holds |
| 121 | D13:180,197-235 | fixture 9 tracked / 0 dirty; inventory output for 6 in-scope files (tests/test_app.py under backend) | live | holds |
| 122 | D13:262-272 | SCOPE.md exclude (total 5), bad regex exit 1 with grep message, missing target exit 1, `git status` 0 | live | holds |
| 123 | D13:296-303,331-346 | 16-byte target stops (exit 1, no folder); 99-byte target gives exit 0, terminal, contract, 15 entries, `done.json present` | live | holds |
| 124 | D13:46 | wizard refs say `done.json` is not written for inline runs, which is wrong at the anchor | grep cli-contract.md:94,100,124; run-monitor-summarize.md:62,106; SKILL.md:149,197 | holds (the guide records a real product-text defect) |
| 125 | D13:45,47 | observed-as-coded note: the pass-summary template names `pass{N}/batch-01.md` | grep templates/pass-summary.md:97 | holds |

(125 rows; several rows cover a whole step block with all its lines compared, so individual expected-result lines checked are well over 300.)

## Blocking findings - table: id | file:line | what is wrong | evidence | corrected text (exact replacement)
None. No expected result, count, flag, command or acceptance check that a reader acts on differs from the anchor; no step deletes outside a folder the guide creates, writes a real home without a declared throwaway HOME (the Tier C sessions are declared and tagged), or writes to the project's own GitHub (D06 Tier C writes only to a sandbox repository the guide creates under the tester's own account and tags every step `[EXTERNAL]`). Why PASS: all ~110 free steps I re-ran reproduced the guide's expected output (differences only in temp path strings, timestamps and one byte count that depends on path length), and all D01 transcript citations match run 3.

## Medium (follow-up candidates)
- M1 D01:14, 308, 596 (and the `T:` definition): the guide ties `T:` to run 2 (`/tmp/c-e2e-raw-run2.txt`) and gives two run-2-only observations: the stale "365" label (T:868) and the real-home change `~/.codegraph/telemetry-queue.jsonl` (T:3385-3393). The final transcript is run 3, where T:868 says 90 and T:3385-3393 reports `REAL_HOME_CHANGED` for `~/.claude/skills/ccsession-tag/MODEL-TIERS.md` (another session). Every other T: line number is identical in run 2 and run 3 (I diffed after normalising timestamps and paths). Fix when the transcript is copied: say "run 3", drop the `/tmp/...run2.txt` path, replace the Step 12(b) aside and the Step 28 sentence with the run-3 facts (`MODEL-TIERS.md`, script RESULT: RED on `real_home`). Expected results (`REAL_HOME_UNCHANGED`) stay valid.
- M2 D03 to D13 (D11 is the worst case): the "does not exist" check is `[ ! -e X ] || echo "STOP: ..."` (or `|| { echo ...; false; }`). In a pasted block this prints but does not stop, and Cleanup then runs `rm -rf` on the same fixed name (`/tmp/d06`..`/tmp/d13`, `/tmp/ic-d03`..`/tmp/ic-d05`, and for D11 `/tmp/eval-runs/t1`..`t7`, a shared folder that may hold other people's runs). Evidence that it matters on this host: `/tmp/d07`, `/tmp/d08`, `/tmp/d09` and `/tmp/eval-runs/t1`..`t7` were already present from the writers' runs, so a tester here would hit the STOP lines. Suggest `mktemp -d` names (as D01, D02, D06 gate and D07 Tier A already do) or a guard that really aborts (`[ ! -e X ] || return 1` in a sourced file, or a `set -e` subshell).
- M3 D06: (a) Cleanup runs `gh repo delete "$OWNER/pr-submit-sandbox" --yes` with no precondition that the name was free before Step 7 and no confirmation; add "`gh repo view "$OWNER/pr-submit-sandbox"` must say not found before Step 7" and drop `--yes`. (b) Step 5 `G=$(mktemp -d ...) && [ -n "$G" ] && cd "$G"` does not stop the next lines when `mktemp` fails: `git init -q -b main .` and `echo base > README.md` would then run in the current folder. Add `|| return 1`/`exit`, or `cd "$G" || exit 1` on its own line. Both need an unlikely precondition failure, so not Blocking.
- M4 Tier C real-home exposure: D02 Step 16-17, D03 Steps 11-20, D04 Steps 10-16 (Step 12 uses a throwaway HOME), D05 Steps 4-10, D08 Steps 15-17, D09 Steps 18-20, D11 Step 15, D12 Step 14, D13 Steps 10-16 start `claude` in the tester's real `~/.claude` (hooks write state and logs; D02 Step 16 registers `litellm` in the real user config). Every guide discloses this and D02 gives the undo command, so it is inside the declared scope; I did not run any of them. Follow-up: offer D04 Step 12's throwaway-HOME recipe (with its login caveat) as the default for the steps that need no real login state.
- M5 D12:29 says "Every `superclaude init-lite` step runs with `HOME=/tmp/d12/home`", but no Do block sets it. D09:27-33 and D10:26-32 make the throwaway home optional ("to be safe" / "if you want the protection") while the evidence was collected with it. I checked that init-lite, reflect and swarm leave a throwaway home empty, so nothing leaks, but the statement in D12 is false as written. Either add `HOME=/tmp/d12/home` to the commands or delete the sentence.

## Notes
- N1 D01:323: for `tasklist` the real text is `Error: No such command 'tasklist'. Did you mean 'asks'?`; the guide's pass wording is "Error: No such command '<name>'." (the other six match exactly). Add "(may be followed by `Did you mean ...`)".
- N2 D01:531: `case "$H" in "$T"/*)` accepts any absolute `H` if `T` is empty (`"$T"/*` becomes `/*`). The deletes use `$HC`, not `$H`, so the window is closed in practice; better to test `[ -n "$T" ]` first.
- N3 D05:64: "your real `~/.claude` is neither read nor changed by this step" is not quite true: the script file is read from the real `~/.claude/hooks/` (tilde expands before `HOME=` applies). Nothing is written.
- N4 D03 and D04 Tier C steps use "Derived, not run" instead of the word UNVERIFIED in each step (the intro of each tier says so; D05 uses both). Accepted by writer-brief line 62 because each is derived from cited code.
- N5 D08 and D12 have no `## Edge cases` section; the template marks it optional.
- N6 D07 Step 9 (`--ask`) typed-input cases: Enter (exit 0), Ctrl-D (exit 1) and the timeout (exit 1) reproduced under a pseudo-terminal; for the typed "picked one" case my `script` harness appended a Ctrl-D that corrupted the result (exit 3), so I count that case as not checked. Cases 3, 5 and 7 were not tried.
- N7 D13:46 documents a real product defect (the wizard reference text says inline swarm runs write no `done.json`; the code writes it). It is correctly recorded as observed-as-coded; the product text fix belongs to the owner list, not to this guide.
- N8 D01 Step 5 expected counts hold, but its codegraph block lines other than "User registration" and the retired list depend on the hidden-codegraph shims; the guide already marks that UNVERIFIED.

## What I could not check
- D01 Steps 2, 6-11, 15-26 (real `pipx` installs, codegraph download, `claude plugin`, `./update.sh`): not run (brief forbids installs, needs network); verified only through ~75 transcript citations (all hold except the run-2-only content of M1) and git facts.
- D02 Steps 16-17, D03 Steps 11-20, D04 Steps 10-16, D05 Steps 4-10, D08 Steps 15-17, D09 Steps 18-20, D11 Step 15, D12 Step 14, D13 Steps 10-16: need a Claude session or paid model; I read them against the command and skill text only where I quoted line numbers (D03, D04, D05 spot checks hold). D06 Steps 6-13 (Step 6 needs `uv` network; 7-13 need GitHub, a sandbox repo and reviewer apps). D10 Step 13 `--tui` on a real terminal and Step 15 interactive `attach`, Step 17 (proxy). D07 Step 15 typed confirmation. D09 Step 18-19 with real scorer.
- D01 Step 12(a) managed-settings branch on a machine with a managed value below 90 (marked UNVERIFIED by the guide).
- Line citations: I spot-checked about 45 (D01 main.py:554, doctor.py:121-129, retention.py:63; D03 hook and hooks.json; D04 help.md and HOW-WE-WORK.md rows; D05 SKILL/troubleshoot rows; D06 fsm.py:32-46,133-138 and SKILL.md:298-300; D07 function names; D08 hooks.json:149, FRESH_HORIZON; D10 function line numbers; D12 pyproject.toml:70-72, ic.py). All matched; the many remaining `:nnn` cites inside the guides were not individually opened.
- Housekeeping, not part of the guides: leftover writer folders `/tmp/d07`, `/tmp/d07-a.*`, `/tmp/d07-steps`, `/tmp/d08`, `/tmp/d09` and `/tmp/eval-runs/t1`..`t7`, `/tmp/eval-runs/t04_11_*` were already on the host; I did not touch them.
