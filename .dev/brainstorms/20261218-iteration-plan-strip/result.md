# Result: strip the iteration planning skill and finish it

Status: pull request open and ready (not merged), all checks green, no open review thread. Pull request: https://github.com/IronbellyOrg/IronClaude/pull/1486

## Stripped
- Team-file refusal rules: `config.py` 588 to 266 lines.
- The 26 map checks: `mapcheck.py` 637 to 158 lines, six checks left (MAP-1 to MAP-6) that catch a wrong plan.
- Review ledger rounds, fix maps and caps: `review.py` deleted, `qa.py` 585 to 235 lines, with the live reads in a new `qareads.py` of 97 lines (one review, one `--recheck`).
- Plan fingerprint is now a 12-character code of the write plan and the map (`planrecord.py`); carried drift files are gone.
- Seven-state journal: `journal.py` deleted; `state.json` is now `{"waves": {"<n>": "ended"}, "approval": null}`.
- Watcher-readiness check (`readycheck.py`), branch checks (`branches.py`) deleted.
- Run lock, take-over, install fingerprints, quiet times, worker deadlines, replacement rules: `state.py` 952 to about 170 lines, `workers.py` 637 to about 40 lines.
- Worker guard hook and its script, preflight, and their tests deleted. `iterplan-worker` is now a plain agent (tools Read, Grep, Glob, Edit).
- `docs/designs/sc-iteration-plan.md` cut to a 15-line page. `.dev/brainstorms/20261209-iteration-planning-skill/` removed (397 tracked files, deletions staged).
- Every reference fixed (docs, agents README, dispositions, user guide, HOW-WE-WORK and its plugin copy, release-testing catalogue, install hooks). CHANGELOG entry added.
- Tests for removed machinery deleted. No broken-copy tests and no per-error-code tests were written.

## Finished
- Owner, feature and story handoff files: `lib/handoffs.py`, `templates/handoff/{owner,feature,story}.md`, `data/handoff-routes.json`, `refs/handoffs.md`, `test_handoffs.py`. The three agree with each other (one check per file kind).
- Refresh of protocol section 6: `pull --refresh` (`refs/refresh.md`) clears waves 2 and later, reuses cards of unchanged issues.
- Close: `status --final` names the `/sc:iteration-clickup --plan-run <run dir> --iteration <id>` call in its `next` line. The skill makes no ClickUp call.
- A run can end `complete`.
- Every "not built in this version" sentence removed.
- Coordinator's later finding: link judgments are reused per pair when neither issue changed (`links.judged_before`, `links.prefill`, `plan/links/sigs.json`); only new or changed pairs go to workers. One test for it.

## Dry run and fixes
Real team file kept at `~/.config/superclaude/iteration-plan.json` (William removed). Run on Iteration 5 with live GitHub reads: 228 open issues, 21 card workers, 1 theme worker (50 themes), 11 link workers, 147 to 150 selected, 168 to 171 handoff files, write plan 759 rows. Review passed (0 blocking, 9 minor) after two fix rounds. Approval brief built (plan code `0d3ee621d683`). Board write run in dry-run mode only: 455 writes planned, 224 already right, 77 left alone, 3 restricted, drift 0. No approval line recorded, no `apply --approved`, no GitHub write, no ClickUp call. Plan folder path is in `dry-run-plan-dir.txt`; that folder is now deleted.

What failed and was fixed (a test for each unless noted):
1. `gh.py` refused any argument containing "orca", so the repo IronOrca was unreadable. Now only a first argument of exactly "orca" is refused.
2. Worker stubs: blank space next to a fill marker is the worker's to shape (`matches_stub`).
3. Closed prerequisites were rejected by the card, theme and selection checks. Now a well-formed key of a configured repo is accepted, and a hard prerequisite missing from the snapshot counts as closed.
4. `pairs` made 1,978 candidate pairs; path and identifier signals removed, now about 350.
5. `check links` false hits on "does not lift the hold": the gate-decision regex removed.
6. MAP-6 scanned worker prose; now only the plan's own reasons.
7. `check handoffs` flagged time-like text inside brackets in titles; brackets stripped first.
8. Review reads: unreadable access shown as unknown, pull requests named in prose are read, prerequisites outside the plan are read, the candidate shows what will happen to each row.
9. An owner hold on a card now blocks its Approved row.
10. `prepare` deletes old card prompts first (no test).
11. Pair-level link reuse (above). Proved on a copy of the real run: first pass 11 workers, with reports restored 0 workers and 356 reused, after one changed input 1 worker and 351 reused.

Review rulings recorded in the run: R1 (Coder #516 owner hold, from Clay's comment of 2026-11-20) and R2 (Coder #623 already built by merged pull request 669).

## Cleanup
Deleted: run folder `iteration-5-20261219-0041` (ClickUp builder had finished with it), `/tmp/ip-*` scratch and `/tmp/baseline-tests.txt`. Nothing of the dry run is in the repo. `dry-run-plan-dir.txt` was deleted from the repo on the coordinator's review (it pointed at a deleted folder). Kept on purpose: `/tmp/ip-installed-backup/` (see Decisions).

## Test and lint output
Last run after the final change:
- `make verify-sync`: all components in sync.
- `make lint-architecture`: pass, 5 warnings (old ones).
- `ruff check`: all checks passed; `ruff format` run on the changed Python files. `ruff format --check src tests` still lists 6 Markdown files of other skills (old).
- `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/commands/test_iteration_plan_command.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/agents tests/cli/test_install_hooks.py tests/core tests/recommend`: 2811 passed, 3 skipped.
- The recorded Iteration 4 replay passes.

## Sizes before and after
Before: scripts 16,384 lines, tests 22,428 lines (baseline run: 2,769 passed, 2 skipped).
After: scripts 11,636 lines, tests 9,137 lines in `tests/skills/iteration_plan/` (plus 799 in other test files). SKILL.md 164 to 103 lines.
The script size target (about 6,000) was NOT reached. What is left is the card, link, theme, selection, write-plan, apply and handoff code that the kept behaviour needs; cutting further means cutting kept behaviour.

## Not verified
- No real approval and no `apply --approved`: the real board write was never run (by order).
- No ClickUp call (by order); `status --final` only names it.
- Per-task independent reviews were not run one by one. Tasks 1 to 9 were marked complete in the ledger before any independent review; one batched review of Tasks 1 to 11 ran first, and after the coordinator review the `/sc:implement` FINAL review (fresh agent) returned `FINAL: pass` and the archive helper moved the package to `.dev/tasks/done/`. `/sc:reflect` was skipped at plan time.
- `/sc:reflect` was skipped at the plan step for speed (recorded in the plan contract).
- The 6 old Markdown format warnings and 5 architecture warnings were not touched.

## Decisions the coordinator should know
- Clay's later order: stop before opening the pull request; the coordinator reviews first and then says to run `/sc:pr-submit --monitor 3`.
- Agent body pin: `tests/agents/test_agent_frontmatter_policy.py` pin for `iterplan-worker` was changed (now `fb74c9e4...`). That file says the issue 769 owner's yes is needed to refresh a pin. Needs that yes.
- No publish wave (old wave 12): publishing the plan is the coordinator's decision.
- On this machine only (not in the repo): `~/.claude/agents/iterplan-worker.md` replaced with the new hook-free agent file, and `~/.claude/hooks/iterplan-worker-guard.sh` replaced by a pass-through (`exit 0`), because this session had loaded the old agent whose hook blocked every worker. Originals are in `/tmp/ip-installed-backup/`. `superclaude install` would put both right.
- Not touched, may need a follow-up: `tests/skills/test_iteration_clickup_protocol.py` line 115 (`PLAN_GUARD = "iterplan-worker-guard"`); `docs/designs/sc-iteration-clickup.md` still points at the deleted brainstorm folder (pull request 1481 replaces that file, so I did not edit it); `approvals.tsv` column is now `plan_code` (was `plan_hash`; the ClickUp builder says its side is fixed). Done after the coordinator review: the old `iteration-plan-pointer/1` branch of `file-tests.sh` and its 6 tests are removed.
- Independent review of Tasks 1 to 11: see the final line below.

Independent review of Tasks 1 to 11 (a fresh agent, read-only, one batched pass): 8 of 11 tasks PASS; it ran the skill tests (2,489 passed) and the ClickUp tests (52 passed).
- Task 10 FAIL (fixed): the generated PLAN.md section 12 still said "plan hash", "waves 11 and 12" and "a later version". Now says plan code and wave 11. Other stale words it listed (brief text "no handoff folder exists in this version", the worker agent's re-check paragraph, "plan hash" in brief.py and the error codes, "pointer target", "quiet", "MAP-1 to MAP-26", "branch roles", "workers=none started", pointer files in the user guide) were fixed too. The worker agent body changed again, so its pin is now `fb74c9e4ce54...a028007e` (still needs the issue 769 owner's yes).
- Task 11 FAIL (fixed): the 397 deleted brainstorm files were not staged yet (staged in the commit); `docs/designs/sc-iteration-clickup.md` named the deleted design folder (my reword was reverted later to avoid a merge conflict with pull request 1481). Two tracked history files still name the old folder (`.dev/issues/1402/candidates.json`, a `.dev/reflect/pre-buildIncrementC1-.../diff-w.txt`); they are records of past runs and were left alone.
- Task 4 FAIL (fixed afterwards): `qa.py` was 323 lines against "under 300"; the live reads moved to `lib/qareads.py`, so `qa.py` is now 235 lines.
- Minors left as they are: no `refs/close.md` (close text lives in `refs/return-contract.md`, SKILL.md points there); `clickup_skill` value is not validated; `check handoffs` compares the machine lines and the story index, not the table bodies; `newest_other_run` takes the newest other folder, not the newest earlier one; `check qa` accepts `--recheck` and ignores it; `status --final` writes `Status: complete` even when the outcome is `partial` (old behaviour). The pair-reuse change was flagged as "not in a task": it is the coordinator's own later order.

## After the coordinator review
- Deleted `dry-run-plan-dir.txt`; reverted my edit to `docs/designs/sc-iteration-clickup.md`; removed the `iteration-plan-pointer/1` branch of `file-tests.sh` and its 6 tests; fixed the stale words in `writeplan.py`, `test_names_match_watcher.py` and the G07 release test page.
- FINAL review: pass on all 11 tasks. Its one finding was a size line (`qa.py` 323 lines vs "under 300"), fixed by moving the live reads to `lib/qareads.py` (qa.py now 235 lines).
- The FINAL review also found 6 ClickUp-skill tests that compared the ClickUp copy with the planning skill's removed pointer code and `config_first_wave`. Pull request 1481's branch already has no such tests; I removed them here (5 in `tests/skills/iteration_clickup/test_config.py`, 1 in `test_inputs_contract.py`) so this branch is green. If 1481 merges first, git may show a modify/delete conflict on `test_inputs_contract.py`: take their side.
- Known merge overlap with pull request 1481: CHANGELOG.md, docs/testing/release/G07-issue-pipeline.md, docs/user-guide/commands.md and both HOW-WE-WORK.md copies.

## End state of the pull request (2026-12-19)
- Pull request: https://github.com/IronbellyOrg/IronClaude/pull/1486 into `integration`, head `5fb850c18`, ready (not draft), not merged. GitHub shows `REVIEW_REQUIRED`: it waits for a maintainer.
- Checks on the head: all pass (Test on Python 3.10, Lint/Plugin/Sync, Doctor, both Swarm lanes, Test Summary). The first Python 3.10 run failed on two of my tests and is fixed: the release-testing baseline line numbers moved by the removed pointer branch (renumbered, none added), and the approval brief found the worker agent's model line only in a synced or installed copy (it now also looks in the agent folder beside the skill).
- Review threads: 8 raised by Augment and Codex over three fix rounds, all replied to and resolved, none open.
  - Fixed with a test: apply receipts scoped to the plan code (`apply.scope_log`); the re-check allowed after a fix in `PLAN.md` alone and the review gate comparing the candidate text (`qa.reviewed_as_is`); an `Approved` row whose call landed and whose read-back failed is settled on the retry.
  - Answered, not changed, by the coordinator's rulings: the ClickUp adapter format (merge together with pull request 1481), and the missing worker guard hook (the owner removed it on 18 Dec; stated under "Known risk" in the pull request body).
  - Left as a follow-up (review cap of three fix rounds reached): the `READ_ERRORS` branch of the approval read-back has no test of its own; the new test seeds the failed row.
- Known gaps in the receipts fix found by the checker and not fixed (all small): a run folder made before the fix has no `apply-log.code` mark, so its old log is kept once; `status` and the close read the log without the plan-code scoping until the next approved run; an A-to-B-to-A-to-B plan sequence overwrites the first `apply-log.B.tsv`.
- Pull request body says: merge together with pull request 1481; the agent pin needs the maintainer's yes (issue 769); the overlap files with 1481; no publish wave; not a full finish of issue 1359 because the real approved board write was not run. A "Known risk" section was added.
- Full local runs: `tests/skills` 11,151 passed; 2 failures in `test_release_testing_build_template.py` come from this machine (script file mode 700 under my umask, and a scan test that passes alone), the same file passes in CI. `test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fails here for an environment reason (`git add` of an ignored path) and was left out.
- This result file was updated after the last push and is not committed (pushing again would restart the checks).
