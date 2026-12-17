# T20 review: step files G01 to G06 (issue 1267, Task 20)

Reviewer: independent, read-only. Branch clayphi/issue-1267-steps. Files: docs/testing/release/G01-routing-help.md, G02-plan-implement.md, G03-review-reflect.md, G04-troubleshoot-analyze.md, G05-ideation-panels.md, G06-pr-git-closeout.md.

## Verdict: PASS (no Blocking finding)

3 Medium, 7 Note. Nothing in the six files writes the real HOME, pushes, posts or deletes outside a scratch folder (the one real-GitHub step is a person's step, see M4). No command or flag in a runnable step is false.

## 1. Names against the catalogue (both ways)

I parsed the `covers` cells of rows G01 to G06 in src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md and every `#### <kind>: <name>` heading of each file with a script (`uv run --no-sync --project <repo> python -I`, in my mktemp directory).

| File | Names in `covers` | Missing | Duplicate | Extra heading | `covers:` line equals the catalogue cell |
|---|---|---|---|---|---|
| G01 | 4 | none | none | none | yes |
| G02 | 8 | none | none | none | yes |
| G03 | 10 | none | none | none | yes |
| G04 | 7 | none | none | none | yes |
| G05 | 14 | none | none | none | yes |
| G06 | 9 | none | none | none | yes |

52 names, 52 headings, exact match.

Kind word: `cmd` is right. README.md line 51 and line 69 say kind is `cmd`, `skill`, `agent`, `hook` or `cli`; the catalogue header comment and every `covers` cell write `cmd:`; design D5.3 writes `cmd:`. The plan text for Task 20 says "command" only as a label of the D5.4 floor. The writer's `cmd` is correct and the Task 25 coverage test (heading `#### <kind>: <name>` taken from the cell) needs `cmd`.

## 2. Format

- Header `covers:` present in all six, tiers `### Tier A`, `### Tier B`, `### Tier C` in that order in all six (G05 and G06 have a Tier B with the sentence "none" and no entries; allowed).
- Every `####` entry has all three blocks (`**Do:**`, `**Expected result:**` with text on the same line, `**Result:**`); no first expected line over 300 characters; no heading over 200 characters; no double brace, no HTML comment opener or closer.
- Markers sit at the end of the heading line: `[PERSON]` on G01 Step 13 and G06 Step 5; `[NOT RUN: 16 Nov ruling]` on G03 Step 9 and Step 17. G01C and G06C also hold ordinary steps, so neither becomes a `human` row.
- D5.4 floor kept: command = Tier C usage smoke or its own read-only call (every one of the 13 commands); skill = through its command, and `sc-bare-review` has its own entry (Tier B); agent = Tier C spawn probe (all 12 agents); CLI = `--help` of every leaf plus a read-only run (leaf lists complete, see section 3). No hook in these six groups.
- Pytest folders cited "Covered by C1" in every file; every `tests/` path exists (58 paths checked, none missing).

## 3. Fact check (every item below was checked against the repo; items marked RUN I executed)

I ran the Do blocks in a throwaway HOME (`env -i HOME=<mktemp>/home`), with a `gh` shim that logs and fails any call (the log stayed empty), and compared output to the Expected lines.

1. G01 `cli: recommend` RUN: the 7 `--help` calls exit 0; the two runs print exactly the expected text (`No row for key 'nokey'` exit 1; JSON with `miss`, `miss_no_key`, `needs_cold_path: true`); nothing created. The 6 leaves listed equal the 6 real leaves (cache get/put, dispatch, eval plugin/run, telemetry append).
2. G01 Step 17 (D16 Steps 17 to 19, refreshed text) RUN: refusals exit 1, commit exit 0, four dispatch outcomes plus `miss_low_confidence` and `miss_budget_exceeded`, `telemetry append`, `eval run` lines all as claimed; only `.claude/cache/` is written.
3. G01 Step 1: `install --list` RUN prints `Core: 15 available` with the 15 file names named, `Commands: 39 available`, retired-name count 0. Level table has 3 rows between the `level-table` markers; `ISSUE-HANDOFF.md` and `ISSUE-BACKLOG.md` headings match the claim; `business-panel.md` now has a `description:` line; `ccsession-tag` says `user-invocable: false`.
4. G01 `skill: sc-recommend`: `name: sc-recommend`, `Skill sc-recommend` once in recommend.md, level table count 3.
5. G01 `cmd: recommend`: row `small-change` exists in HOW-WE-WORK.md (level 2, `/sc:implement "<change>"` or a plain edit); the `--minstar` notice text is in the skill; routing to `/sc:task` for the rename is correctly called a FAIL.
6. G01 Step 8: the "Routing guide not found" line is exactly the one in help.md line 81.
7. G01 Step 13: Core Rule 10 of the shipped CLAUDE.md now carries `--repo <owner/repo>` (so the "differences" paragraph is right).
8. G02 skills (3): `name:` lines are `sc:workflow-protocol`, `sc:implement-protocol`, `sc:task-protocol`; `Skill ...` counts 2, 2, 2 as claimed (task: 2 is right); `refs/` is not empty.
9. G02 `cmd: workflow`: `E-NO-SOURCE` on a bare call is in workflow.md line 22. `cmd: implement`: the Usage and `STOP: need a source ...` lines are exact (implement.md lines 33 and 34). `cmd: task`: `SC:TASK-UNIFIED:CLASSIFICATION`, the four valid tiers, and "explain" as an EXEMPT keyword are in task.md.
10. G02 agents: both files exist; `workflow-reviser` tools `Read, Edit, Grep, Glob`; `implement-retry-adviser` tools `Read, Grep, Glob`.
11. G02 Step 9: `E-HALT-QA`, `halt review=5 reason=ladder-end`, `E-RESUME-NEEDED` (adviser missing) are in refs/retry.md and SKILL.md; G02 Step 10: `tests/skills/test_workflow_archive.py` exists and its skip text `renameat2 RENAME_NOREPLACE unsupported here` is real.
12. G03 Step 1 (D12 Steps 1 to 3 and 5) RUN: reflect group lists exactly `contract-status` and `run`; all seven option lines and `pass 0 / halted 10 / degraded 11 / blocked 2` present; `contract-status` prints `state: missing`, exit 0 (also with `--validate --repo --pr`, and no `gh` call); `grep -c -- '--onboard'` prints 0; `onboarding_ran: false` is at line 736, so "not 676 any more" is right.
13. G03 Step 6: all five phrases appear once in output-styles/pragmatic.md.
14. G03 skills: names `sc:reflect-protocol`, `sc:auggie-review-protocol`; `task-builder` count 0 in reflect.md, SKILL.md; `auggie-reviewer.md` exists.
15. G03 `skill: sc-bare-review` RUN: `swarm run: dispatched job (mode=lens, workers=3, results=3)`, exit 0, `status: success`, `workers_requested: 3`, `workers_succeeded: 3`; wrote only under `$T`.
16. G03 `cli: reflect` RUN: three help exits 0; `state: missing`, `override_present: False`; the dry run prints a `claude --print ...` line and a `/sc:reflect --mode post --diff HEAD --tasklist ...` line, exit 0, and `ls -A` shows only `.git`, `TASK.md`, `app.txt`. `--dry-run` and `--base` exist in `reflect run --help`.
17. G03 `cli: review` RUN: the 17 leaves in the loop are exactly the 17 real leaves; first number `0`; `taskvars` prints `doc_lines: 3`, `review_kind: "first"`, `sections: 1`; `safety-scan` prints the HIT line and `3 rows read, 0 skipped, 1 hits`.
18. G03 `cmd: reflect`: `--mode pre` with no `--spec` stops with `status: stopped-precondition` (reflect.md lines 27 to 32). `cmd: auggie-review`: "STOP if none of the above are resolvable" (line 30).
19. G03 agents (3): all `model:` and `tools:` lines exist (`reflect-reviewer`, `reuse-auditor` pinned `claude-gw-tier1b`; `auggie-reviewer` pinned `opus`, lists Bash, which the entry already warns about).
20. G04 skill: `name: sc:troubleshoot-protocol`, `refs/remediation-handoff.md` exists, `task-builder` count 0 in both files.
21. G04 Step 5: the offer text, four steps, `Proceed with sc:workflow?  [yes / no]`, `Tier 3 declined` are in remediation-handoff.md lines 28 to 58; no `Route:` line there any more, as claimed.
22. G04 `cmd: troubleshoot`: STOP when neither a description nor `--scope` is present (troubleshoot.md line 31). `cmd: analyze`: `--focus quality`, `--depth quick` valid, the `Codegraph: index_state=...` line is in analyze.md line 36, file written only with `--output`.
23. G04 agents (4): `confidence-calibrator` tools `Read`; `evidence-validator` `Read, Grep, Glob`; `troubleshoot-analyst` read, search and graph tools; `root-cause-analyst` has no `tools:` line and `model: inherit` (the claim `tools: count 0` is right).
24. G05 skills (4): name lines as claimed, `Skill` counts 1 or more; `sc-adversarial-protocol` appears in brainstorm.md (3) and the release-split SKILL.md (1).
25. G05 commands: `--compare` takes a comma list and `Adversarial comparison requires at least 2 files, got <N>` is the exact STOP text (skill line 568); `/sc:design` flags and "writes a file only with `--output`"; `--mode discussion` of business-panel; `--focus` and `--iterations` of spec-panel; release-split "Spec file not found: STOP with error message" (skill line 432); `/sc:brainstorm` "STOP on empty topic".
26. G05 agents (3): `debate-orchestrator` and `merge-executor` have no `tools:` line and `model: inherit`; `finding-grader` is `model: sonnet`, `tools: Read`. All as claimed.
27. G06 Tier A RUN: the three script calls print the three exact usage errors with exit 2 and call no `gh` (shim log empty); the script list is the eight names claimed; the monitor and rounds table count is 2; `--yes` count is 0 in both files; closeout has `scripts/` and `templates/`; post-release has the four templates and `Skill sc:post-release-protocol` twice.
28. G06 Step 2 RUN: prints `3 4 30 600 300`, `six ok`, `ValueError: --max-rounds hard cap is 6`, `unrecognized arguments: --yes` with exit 2, `True False False False True`, `ci ok`.
29. G06 Tier C: `/sc:git push` is a STOP rule that names `/sc:pr-submit` (git.md); `/sc:worktrees` with no verb prints usage and stops; `/sc:closeout` with no `<PR>` stops with no write; `/sc:post-release` with no version: STOP in Wave 0 (skill line 72), before the audit log is opened; `/sc:pr-submit --max-rounds 7` is rejected by the command rule (pr-submit.md line 48).
30. `reuse:` targets: every path exists and every step number cited exists in its guide (D05 Steps 1 to 5, 8 to 16; D06 Steps 3, 5, 7, 8, 9; D07 Steps 4, 5 to 13; D12 Steps 1 to 3, 5, 9 to 18; D16 Steps 17 to 19).

## 4. Hard rules

- No branch name typed: no `integration`, `master`, `main` or `staging` in any of the six files (whole-word scan). G06 says "the development branch".
- No token or secret, no `Ironbelly...` or `SuperClaude-Org` string, no `src/superclaude/` path, no non-ASCII character, no em or en dash: all scans empty.
- Headless: the only lines with `reflect run` are G03 line 112 (has `--dry-run`) and the G03 Step 9 heading (marked `[NOT RUN: 16 Nov ruling]`). `claude -p` and `claude --print` appear nowhere in a step. The dry-run output merely prints a `claude --print` line (it launches nothing: I ran it).
- The reused 5.0.0 steps that would run headless (D12 Steps 9 to 16, 17, 18) are the ones marked NOT RUN. The reused steps I read (D05, D06, D07, D12 1 to 3 and 5, D16) contain no `claude -p` or `--print`.

## 5. Scratch-area check

Verified by running or reading:
- Tier A and B steps of all six files write nothing outside `$T` or `/tmp/d05`, `/tmp/d06`, `/tmp/d16`. My runs left the throwaway HOME empty and added no file to the repo.
- G06 Tier A: the three scripts exit on bad arguments before any `gh` call (shim proof).
- G03 `reflect run --dry-run`: no launch, no write (folder listing proof).
- Tier C bare-command entries run in a fresh scratch git repository with no `origin`; all the stops I read are before any write (see section 3, items 9, 18, 22, 25, 29).
- G04 Step 10 and G02 Step 10 run pytest in the checkout; the backtest tests add and remove their own temporary git worktrees (allowed internal-checkout exception of the repo CLAUDE.md).
- The only steps that touch real GitHub are the two `[PERSON]` steps (G01 Step 13, G06 Step 5); see M4.

No Blocking finding.

## 6. Findings

### Medium

M1. G04 Step 3 and Step 5 contradict G02 when the fixture is shared, and two parallel agents collide on `/tmp/d06`.
G04 Step 3 says to reuse `/tmp/d06` if the G02 run left it. After G02 Steps 7 to 9 the package has moved to `done/`, but `archive_workspace.py` moves only the package folder, so `.dev/tasks/to-do/` stays. G04 Step 5 then expects `ls .dev/tasks/to-do` to fail ("no package was built"), which can no longer be true. D06 Step 3 itself refuses to run when `/tmp/d06` exists, and README advises parallel helper agents, so G02 and G04 can also race on the same fixed path. Fix: give G04 its own path (the guide text with `/tmp/d06` replaced by a G04-only folder, written out as commands, not as a reuse line) or state that G04 Step 5 runs only on a fresh fixture and that the `to-do` check is `git status`-based.

M2. G01 Step 1 reuses D05 Steps 1 to 4, but D05 Step 4 has no runnable Do block.
D05 Step 4 says "read the recorded run in docs/testing/v5.0.0/c-e2e-transcript.txt lines 380-389, or run D01 Steps 6-10 (network)". Reading a 5.0.0 transcript proves nothing about the candidate, and D01 Steps 6 to 10 are the install rows (U1 to U3, G18). G01's Expected line and its "Details" paragraph do not cover Step 4 (its stale values are `11 core files`, `commands/sc: 45`). Also D05 Step 1 expects `SuperClaude, version 5.0.0`; G01 does not say the version line is the candidate's (G03 does). Fix: reuse Steps 1 to 3 only, add an own one-line check for "no README in commands/sc of the throwaway HOME" (`ls ~/.claude/commands/sc/README.md` fails), and say the version line is the candidate's.

M3. G03 drops the interactive D12 Step 19 without saying so (D5.3 names RB10 for G03 and RB11 for G02; RB11 includes D12 Step 19).
D5.2 says the interactive steps of the same guides stay. D12 Step 19 has two prompts: `/sc:reflect --mode pre --tasklist TASK.md` (stop; covered by `cmd: reflect`) and `/sc:reflect --mode post --diff <HEAD> --tasklist TASK.md --no-promote --output ...` which writes `return-contract.yaml` with `contract_version`, `status`, `mode: post`, `onboarding_ran: false`. The post-mode run, the only live check that the post-contract fields exist, is in no G03 entry and has no NOT RUN marker. Fix: add a Tier C entry `Step 19` (reuse of D12 Step 19, second prompt) in a fixture repository like G03 Tier B's, with the output folder under `$S`, or write why it is left out.
Related Note: D06 Steps 1, 2 and 4 (Pragmatic hook, review-cap rules) are in none of the six files; Step 1 content is replaced by G03 Step 6, and the hook belongs to G15 or G17, so I only flag it for Task 22 to take.

### Note

M4 (Note, design-sanctioned). G06 line 5 and README line 97 say nothing is written to "any repository but a scratch one", but G06 Step 5 [PERSON] reuses D07 Steps 5 to 13, which clone the fork, push a sandbox branch to `origin` and open real pull requests on it; D07 Step 5 also types `master`, and G01 Step 13 creates and deletes a private repository on the person's account (`gh repo create`, no `--repo`). Design D5.9 lists both as person steps, no agent runs them, and G06 tells the person to replace branch names and to write nothing to upstream. So not a defect, but the sentence in G06 line 5 is not true as written. Say "except the person's sandbox branch of the fork, closed unmerged afterwards" and add a closing step (close the PRs, delete the branch) to the expected result.

N1. G02 `cmd: workflow` says a `return-contract.yaml` "may be written for the refused run". workflow.md line 90 says a run without `--report-dir` is refused before any work and the refusal is printed in chat only, so nothing is written for the bare call. Harmless, but the sentence can go.

N2. G03 Step 1 skips D12 Step 4 because it "runs the run leaf without --dry-run". Step 4 calls `reflect run /tmp/no-such-task.md`, which fails argument validation (exit 2) or is silenced by the breaker (exit 0) and launches nothing, so only the recursion-breaker check is lost. Optional: carry its first command (`SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1 superclaude reflect contract-status`).

N3. Several Tier C entries put the `git status` check as an inline sentence after the fenced prompt, not in a fenced block (README says `**Do:**` holds fenced commands). The runner can still read it; a fence would be tidier.

N4. G02 Step 10 and G04 Step 10 run `uv run pytest` in a tier shell that README says has a throwaway HOME: `uv` then has no cache and needs the network, or `UV_CACHE_DIR` set to a scratch folder. XC-cross-cutting uses the same form, so this is a README matter; one line in README would cover all.

N5. G05 `skill: sc-spec-panel-stoprule-protocol` (open point a): confirmed. The skill's `name:` is `sc-spec-panel-stoprule-protocol` (hyphen); the command's Activation line 14 says `Skill sc:spec-panel-stoprule-protocol` (colon, pinned by tests/skills/test_spec_panel_stoprule.py lines 48, 196, 280 to 286) while lines 16 and 273 of the same command use the hyphen. It is the only protocol skill whose `name:` lacks `sc:` (the others without `sc:` are `sc-recommend`, `sc-bare-review`, `sc-crash-recovery` and the new `sc-release-testing-protocol`, which are called as `Skill sc-...`). The entry's `grep -cE 'Skill sc[:-]...'` handles both spellings and writes the mismatch into the Result; the Tier C `cmd: spec-panel-stoprule` run shows whether the Skill tool resolves the colon form. No change needed in Task 20; if the live run shows a failed skill load, it is a product defect for its own issue (change the Activation line and its three test pins, or the `name:`), not for a step file.

N6. G05 `cmd: spec-panel-stoprule` carries "UNVERIFIED: where the loop keeps its working files". Accepted: it tells the runner to list every path `git status` shows and fails a write under `.claude/` or to `notes.txt`.

### Open point (b): command count and `release-testing`

Confirmed from the repo. `superclaude install --list` prints `Commands: 39 available`; `list_available_commands()` returns 39; the catalogue `cmd:` names are 38; the one missing command is `release-testing`. Skills: `list_available_skills()` returns 31, the catalogue lists 30, and the one missing is `sc-release-testing-protocol`. Agents: 45 and 45, none missing. The new command and skill are in none of the 18 group rows.
Which task fixes it: Task 4 (the catalogue template, plan line 66) must put `cmd:release-testing` and `skill:sc-release-testing-protocol` in one group row (G01 Routing and help is the natural fit; its `paths` need `src/*/commands/release-testing.md` and `src/*/skills/sc-release-testing-protocol/**`), and that group's step file then needs two `####` entries. Until then Task 25's coverage test (D5.5 rule 1) fails on both names. If Task 4 picks G01, a small follow-up to Task 20 adds those two entries to G01; if it picks a new group row, Task 22 or a new task writes it. The numbers 38 and 30 in design D5.1, D5.3 and XC-cross-cutting U1 ("38 commands, 30 skills, 45 agents on 10 Dec") are dated 10 Dec; the row script reads the live counts, so no change is needed there.

## 7. What I did not check

- Tier C behaviour of the 13 commands and 12 agents in a live session (cannot run; no live session). I checked only that the stop text, flags and tool lists they expect exist in the command, skill and agent files.
- D05 Steps 6 to 7, 9 to 11 expected texts beyond the routing row and the `--minstar` notice; D07 Steps 5 to 13 in full (person's steps).
- Whether `gh pr checks --help` lists `--json` on the runner's `gh` (G06 Step 4); the `gh` version is the runner's.
- Task 25's parser: whether it accepts an unfenced `reuse:` line after `**Do:**` (README shows it in a fence).

Temp files of this review are in /tmp/rt-t20rev.UWrNmvKo (my own mktemp directory; nothing outside it was written except this report and four short-lived `rt-g0*` scratch folders made by the steps I ran under /tmp).
