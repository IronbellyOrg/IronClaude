# Final review of managed package TASK-WF-fixEveryFindingO-20261215-070605 (issue 1385)

Reviewer: archive-gate final reviewer. Read-only on the worktree except this file.
Base: origin/integration f718c22af. Branch clayphi/issue-1385. Work staged, not committed.

Sections: T1..T14, then cross-checks, then notes, then the FINAL line.

## Method

I read the plan (all of it, with Constraints and the amendment), the plan ledger (14 tasks, each `complete`, start shas match line 1 of every saved prompt), the current release.sh, SKILL.md, result.md, release.md, the page and its diff, the tests named below, every log the ledger cites, the three owner-gate artifacts, the practice comparison, the findings ledger, pr-body.md and progress.md. I also ran the focused suite on the end state myself: `uv run --extra dev pytest -p no:cacheprovider tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/docs/test_release_procedure.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` gave 1822 passed, exit 0. `uv run ruff check` on the four touched test files: clean. `make verify-sync`: in sync.

## T1 (harness)

- T1.AC1 met: `.dev/issues/1385/artifacts/t1-tests.log` ends `208 passed` with no skipped; baseline 204 passed 1 skipped is recorded in the package file `artifacts/t1-baseline.md` as a cross-check from collected counts (weak but the plan itself names the review's number). 208 >= 205.
- T1.AC2 met: `tests/skills/test_release_protocol.py:925` (60 items, `--limit 50`, exactly 50); fake gh code at `:126-133`; `t1-failing-first.log` shows "Left contains 10 more items" on the old harness.
- T1.AC3 met: no `skipif` left in the file; `DEFAULT_RECORD_SH` at `:44`, used at `:231` with `RELEASE_TEST_RECORD_SH` still an override; `:940-949` asserts the default is an existing file and that the stub prefixes still get the stub; docstring updated at `:13-17`; `seed_commits` at `:399`.
- T1.AC4 met: ruff clean (my run); no existing test removed in this task.

## T2 (prep at merge and tag, B4)

- T2.AC1 met: `release.sh:723` (`prep_gate merge no`, after `ancestor_gate` at `:722`, before the review check) and `:845` (`prep_gate tag no`, only `[ "$ST_WORD" != MERGED ] ||`, after the record head check `:843`, before `checks` `:846`). Tests `test_merge_prep_stops_before_the_merge` `:2617` and `test_tag_prep_stops_in_merged_before_the_tag_and_the_push` `:2628`, one case per eight tokens. `t2-failing-first.log`: 21 failed, 1 passed.
- T2.AC2 met: `prep_gate` at `release.sh:474-494` (tag-absent leg only when the second argument is `yes`); `test_before_the_tag_absent_leg_runs_only_where_the_caller_asks_for_it` `:2662`.
- T2.AC3 met: `test_tag_in_tagged_and_in_done_reads_no_prep` `:2716`; the TAGGED branch `release.sh:824-827` never calls `prep_gate`; the two existing tag tests are in the passing run.
- T2.AC4 met: `fail "$caller" why=ls_remote_failed` at `release.sh:477,480`; test `:2683`.
- T2.AC5 met: `t2-tests.log` `1677 passed`; my focused run includes the stop-code, writer and raw-scan tests and `test_worker_contract.py`.

## T3 (tagged resume, M10, B3)

- T3.AC1 met: `tagged_resume` `release.sh:778-807` (merge-commit mode `find_merged_pr` `:306-339`, one `CHECK tagged_resume pass staging_moved=yes record=not_rechecked` at `:800`, final `already_final ... parent=` at `:806`); test `:2993` deletes the local tag, moves staging, asserts empty record log, no `tag -a`, no push, empty local tag list, then runs the typed publication lines (`publication_lines` `:2950`, `run_publication` `:2962`). `t3-failing-first.log`: 11 failed, 2 passed.
- T3.AC2 met: `tag_message_parent` `:761-772` (last match wins, FETCH_HEAD, no local ref); tests `:3024` (title holds `#9`, message ends `#7`, record says 1, output 7), `:3043` (no parent text: record parent 4 when staging unmoved, `tag_message_unreadable` once moved).
- T3.AC3 met: test `:3059` removes the staging branch; `cmd_state` returns before any staging read on a tag (`:244-274`), and `find_merged_pr` skips the staging read in merge mode (`:311-314`).
- T3.AC4 met: unmoved-staging path re-runs `record_gate` (`:795-798`); test `:3070` covers go mismatch and red checks after staging moved.
- T3.AC5 met: `release.sh:251` (`remote_tag_not_annotated` before any TAGGED or DONE word); tests `:1222` and `:3084`; `tag_appeared` at `:851`, test `:3098`. `remote_tag_elsewhere` kept and reachable (`:788`, test `:3146`).
- T3.AC6 met: no diff under `sc-release-testing-protocol` (`git diff --cached --stat` empty); `t3-tests.log` 1685 passed.

## T4 (merge-back after an untagged merge)

- T4.AC1 met: `release.sh:578` `wanted="MERGED TAGGED"`, `:598` body "no tag was made"; test `:2061`; `t4-failing-first.log` 3 failed.
- T4.AC2 met: `release.sh:591-597` prints `CHECK open skip why=merge_back_done`, exit 0, no checkout; test `:2087`.
- T4.AC3 met: `wanted="NO_PR PR_OPEN"` for release (`:569`); wrong-state matrix test kept; `wrong_state` at `:589`.
- T4.AC4 met: `tests/skills/test_release_protocol.py:3805` pins both `wanted` strings; whole file passes.

## T5 (parity)

- T5.AC1 met: `test_before_parity_the_shell_prep_legs_agree_with_the_python_legs_on_one_corpus` `:1798`, corpus of 47 rows (14, 14, 19), includes the non-release-tag SOURCE_TAGS rows; selected by `-k parity`.
- T5.AC2 met: flip self-check `:1810`; mutation quoted in `t5-mutation.log` ("Left contains one more item: notes: bracketed lowercase phrase: python='1' shell=''") and in `findings-ledger.md:15`.
- T5.AC3 met: `.dev/issues/1385/artifacts/t5-disagreements.md` lists nine rows with the shell fix; ledger M3 line repeats them; `release.sh:341-395,419-465`.
- T5.AC4 met: `test_before_no_line_of_release_sh_calls_release_prep` `:1889`; the only `release_prep` words in release.sh are comments.

## T6 (windows, walk, jq, failed writes)

- T6.AC1 met: `t6-mutation.log` quotes: limit ignored gives 4 failed; `-n 199` fails case 200; `-n 201` fails case 201; `-n 198` fails 199 and 200. Tests `:3206`, `:3222`, `:3235`, `:3247`, `:3266`, `:3283`; `# shortcut:` comments at `release.sh:275,315,532,601,706,783,834`.
- T6.AC2 met: `test_state_a_missing_jq_is_a_failed_read` `:3302`; mutation (guard `release.sh:231` removed) printed `gh_failed` instead.
- T6.AC3 met: all four failure cases seeded: `:3327` push_failed (no remote tag), `:3345` tag_create_failed, `:3354` tag_compare_failed, `:3362` tag_not_annotated (remote tag stays, asserted). Ledger M5 line lists all four.
- T6.AC4 met: `t6-tests-2.log` 2028 passed; ruff clean.

## T7 (practice comparison)

- T7.AC1 met: `.dev/issues/1385/artifacts/practice-comparison.md:7-14` has exactly eight skill rows; I re-read five cited lines (pr-submit SKILL.md:36, post-release SKILL.md:331, implement refs/qa.md:254, troubleshoot SKILL.md:587, issue SKILL.md:131) and each holds the text the row cites. No size or line count is used as a rule (`:33` says so).
- T7.AC2 met: `:16-31` names Tasks 8, 9, 10, 11, 12 per adopted practice and lists what is declined.
- T7.AC3 met: `progress.md:33-34` records B2 and B4 with the supporting practice; no em or en dash in any delivered file (grep).

## T8 (return contract, failed reads, declined go, resume rows)

- T8.AC1 met: SKILL.md `## Return contract` `:111-120` (four statuses, stop rule each, `next` rule `:120`); `## Failed reads` `:141-168` (all 22 `fail` tokens plus the typed reads and the stops of Task 9); `## Declined or unanswered go` `:89-96` (separate `go merge-back X.Y.Z at <sha8>` `:96`, no waiting `:91`); wave 5 names MERGED for a declined tag `:38,45`; TAGGED row from the tag message `:22`; DONE row "in `DONE`" `:23`; `## Will Do` `:170` before `## Will Not` `:178`. Tests `:3890`, `:3916`, `:3951`, `:4148`. `t8-failing-first.log`: 8 failed.
- T8.AC2 met: `--check` pin `:28` and test `:4156`.
- T8.AC3 met: the three named existing tests are in my passing run.
- T8.AC4 met: `test_worker_contract.py` registry row added (`:4991` region, +5 lines, rows only); no `src/superclaude/` path in SKILL.md (grep); `allowed-tools` unchanged (`SKILL.md:4`); no size limit.

## T9 (go prompt, hand-offs, title, CI read, read-back)

- T9.AC1 met: DECISION NEEDED at `SKILL.md:67,83,85`, result block before it `:54,87`; relay clause with "names this scope" `:78`; title source `:70-76` and go line `:64`; PREP stop for a missing title, not on TAGGED `:76`; poll line before `gh pr merge` `:41-42,44`; second `gh issue view` `:49` between comment `:48` and first close `:51`; `<evidence-file>` under `.dev/issues/<parent>/` `:46`. Tests `:3994`, `:4011`, `:4022`, `:4067`.
- T9.AC2 met: executed wave 6 test `:4128`; mutation (read-back line removed) quoted in `t9-failing-first.log` (`'issue view' is not in list`). The ledger M7 line says which part is executed and which is text.
- T9.AC3 met: `test_turn_end_marker.py` and `test_worker_contract.py` are in my passing run; exactly one `gh pr merge` in SKILL.md is pinned by the banned-token test.

## T10 (result keys, 40-char sha, stub first)

- T10.AC1 met: `templates/result.md:1` (stub first, null rule, sources of `staging_tip`, `last_good_pin`, `merge_commit.first_parent`, `next` rule), `:17` full 40 characters, other sha placeholders "first 8 characters"; key set unchanged; `t10-failing-first.log` 3 failed.
- T10.AC2 met: `SKILL.md:122-139` gives each key one source; test `:3661`.
- T10.AC3 met: one yaml fence, no `src/superclaude/` path; `t10-tests.log` 2138 passed.

## T11 (command text)

- T11.AC1 met: `release.md:52-59` (four statuses, reason in `next`, `stop:` null, DECISION NEEDED after the block) and `:20` (word-for-word relay, "names this scope"); tests `tests/commands/test_release_command.py:140,155,166`; `t11-failing-first.log` 4 failed.
- T11.AC2 met: `t11-ruff.log` clean; existing command tests pass in my run.
- T11.AC3 met: grep of the command test and `release.md` for length words finds nothing; the retry reviewer's blocking length test was deleted (probe-1-1 `after: 0`).

## T12 (procedure page)

- T12.AC1 met: rows at `docs/developer-guide/release-procedure.md:208-209`, Step 5 sentence `:219`; `tests/docs/test_release_procedure.py:235` now asserts eight rows and the key words; `t12-absent-words.log` shows all four words absent before; `t12-failing-first.log` 2 failed.
- T12.AC2 met: other page tests and `test_page_lines_match_the_script` pass in my run.
- T12.AC3 met with a note: no em or en dash; the page already held five `src/superclaude/` mentions at HEAD (`:5,:54,:66,:77,:268`), this task adds none (`t12-absent-words.log:6`).

## T13 (owner-gate artifacts)

- T13.AC1 met: `rehearsal-runbook-B1.md`, `poller-note-M11.md`, `claude-md-patch-N3.md` exist in both the package and `.dev/issues/1385/artifacts/` (identical per `diff -rq`), plain English, each names who must act; cited lines verified: `poll-ci-checks.sh:94-96`, `CLAUDE.md:135,152`, `design.md:183-193`.
- T13.AC2 met: the runbook lists the five cycles (`rehearsal-runbook-B1.md` table) and the issue 1269 target, cycle 4 runs `tag` after the hand merge, and the "why not a code change" paragraph is present (three sentences, not one: note). `CLAUDE.md` has no diff.
- T13.AC3 met: `progress.md:35` holds the design and issue texts sentence. Test `:1862`, mutation in `t13-mutation.log`.

## T14 (ledger, pr-body, gates)

- T14.AC1 met: ledger has 23 rows B1-B4, M1-M12, N1-N7, no repeat, 0 IN-PROGRESS, counts line `findings-ledger.md:33` matches (FIXED 16, FIXED-BY-1397 1, OWNER-GATED 3, NO-CHANGE 3); every `test_` name written in it exists as `def` under `tests/` (my grep, no missing function); tests `:1836` and `:1862` guard it. Some FIXED lines (M9, M10, N2, N5, N6) cite the failing log and give no counts inline (note).
- T14.AC2 met with a note: `t14-gates.log` shows lint exit 0, verify exit 0, diffcheck exit 0; `t14-focused-tests.log` 2144 passed; `t14-full-suite-2.log:1473` `40330 passed, 111 skipped, 1 deselected`, exit 0. The one deselected test fails the same way on clean `origin/integration` (`t14-integration-orca-failure.log`). The first full run (`t14-full-suite.log`) failed on a ledger test the author then fixed.
- T14.AC3 met: staged list is the 9 unit files, the ledger, progress, pr-body, the artifacts under `.dev/issues/1385/artifacts/` and `.dev/tasks/`; no `.claude/` path, no `CLAUDE.md`, nothing under `.dev/reflect/` or other issues' folders staged; untracked paths are only under `.dev/issues/` and `.dev/reflect/`. `pr-body.md:38-45` is the scope check naming the two files outside the issue list.
- T14.AC4 met: `pr-body.md:50` names `/sc:pr-submit --monitor 3`, `:27-30` the three waiting items, ledger column "Repair PR" present.

## Cross-checks

- One ledger line per finding and counts line match: yes (above).
- pr-body.md claims against the diff: 16/1/3/3 counts, "47 texts, nine disagreements", `test_worker_contract.py` "5 added lines" (diff shows +5), "record.sh was not changed" (no diff), focused 2144 passed: all match.
- No size, line-count or file-count cap added: my scan of added test, script and text lines found only parsing and ledger-count asserts; no assertion bounds the skill, command or reference length. The 50, 20, 100 windows and the 200-commit walk are behavior limits and stay.
- No new stop code: `code_of` `release.sh:55-67` unchanged, SKILL stop table keeps eight rows `:98-109`; new reasons are `why=` tokens. Five subcommands and two writers unchanged (`do_merge` `:682`, `do_tag` `:741`); `tag_message_parent` only fetches.
- `record.sh` unchanged; `CLAUDE.md` untouched; nothing under `.claude/` staged: yes.
- Saved prompts: 17 `prompt-*.md` files exist (T1-T13; T14 has only `q0-head`, so it had no subagent review file). I compared each, after the start-sha line 1 and outside the seven slot lines, with the reviewer template at `~/.claude/skills/sc-implement-protocol/refs/qa.md:322-351`: the fixed text from "Do not trust the implementer's report." to the end is byte-identical in all 17, first line matches, and every line 1 equals the task's start sha in the plan ledger.
- Retry files judged against the plan: T11 review-1 (blocking: a length test) fixed by deleting it; T5 review-1 (three blocking: parity test name, M3 ledger mutation and disagreements) fixed (test names `:1798,:1810`, ledger `:15`); T6 review-1 (blocking: test name prefix) fixed (`:3247`); T8 review-1 (three blocking: stop-code exception text, `tag_compare_failed` wording, merge-back read named) fixed at `SKILL.md:143,153,45`. The notes.md minors are listed under Notes.

## Notes (not blocking)

1. `git diff --cached --check` reports trailing whitespace in five staged `.log` files (`t1-failing-first.log`, `t14-focused-tests.log`, `t14-full-suite.log`, `t14-full-suite-2.log` and the package copy of `t1-failing-first.log`) and in the saved prompts. `.pre-commit-config.yaml` excludes `.md` from the trailing-whitespace hook but not `.log`, so the first commit attempt may rewrite those logs; restage and commit again. The recorded `git diff --check` was run on the unstaged tree.
2. Wording: Return contract `SKILL.md:113`, Will Do `:176`, `release.md:20,52` and the template say the result block is printed "last" while wave 6 puts one `DECISION NEEDED:` line after it (`:54`, `:87`). The amendment says the posted evidence declares its status "in its last line"; the skill puts `status as posted: complete` on the line before the hidden marker (`:46`) because the marker must end the comment. "Printed once" is implicit in the order of wave 6, not literal.
3. `Failed reads` row for `gh release view`/`create` (`SKILL.md:162`) reads a failed `view` as a failure although wave 4 uses it as the normal "no release yet" signal (T8 notes.md F1.4).
4. T3 minor: `tag_message_parent` always fetches the tag object and a failed fetch stops `tag_message_unreadable` even when staging is unmoved and the record has the parent (`release.sh:803`); the plan only asks the fallback for a message with no parent text.
5. The 199/200/201 walk tests mutate the `cmd_tag` walk (`release.sh:836`); the second walk in `tagged_resume` (`:785`) has no boundary test. Not required by the plan.
6. FIXED ledger lines M9, M10, N2, N5, N6 point to the failing log but do not quote counts inline; the logs hold the failing runs.
7. T1 baseline (204 passed, 1 skipped) is a cross-check from collected counts, not a fresh run (`artifacts/t1-baseline.md`).
8. `test_before_the_ledger_evidence...` checks that a cited line number is in range, not the quoted text (T13 notes F13.3).
9. The full suite was run with one pre-existing failure deselected; evidence that it fails on clean integration is in `t14-integration-orca-failure.log`.
10. The release page keeps five older `src/superclaude/` mentions that this plan did not add.

I did not re-run the full 40k-test suite or `make lint`; I relied on their logs and on my focused run.

FINAL: pass evidence=src/superclaude/skills/sc-release-protocol/scripts/release.sh:474,src/superclaude/skills/sc-release-protocol/scripts/release.sh:723,src/superclaude/skills/sc-release-protocol/scripts/release.sh:778,src/superclaude/skills/sc-release-protocol/scripts/release.sh:578,src/superclaude/skills/sc-release-protocol/SKILL.md:111,src/superclaude/skills/sc-release-protocol/SKILL.md:141,src/superclaude/skills/sc-release-protocol/SKILL.md:49,src/superclaude/skills/sc-release-protocol/templates/result.md:17,src/superclaude/commands/release.md:59,docs/developer-guide/release-procedure.md:208,tests/skills/test_release_protocol.py:2993,tests/skills/test_release_protocol.py:1798,tests/docs/test_release_procedure.py:235,tests/commands/test_release_command.py:140,.dev/issues/1385/findings-ledger.md:33,.dev/issues/1385/pr-body.md:50,.dev/issues/1385/artifacts/t14-full-suite-2.log:1473
