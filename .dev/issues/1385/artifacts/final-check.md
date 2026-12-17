# Final independent check: ledger vs diff vs review (issue 1385)

Worktree: /home/coder/workspaces/worktrees/IronClaude/fix-release, branch clayphi/issue-1385, base f718c22af, change uncommitted (9 modified files, listed by `git diff --name-only`).
Inputs read: review-release.md (all 417 lines), findings-ledger.md, pr-body.md, `git diff` of every changed file (SKILL.md, release.md, templates/result.md, release.sh, procedure page, tests), the failing-first and mutation logs, the cited NO-CHANGE and OWNER-GATED files.
Run by me: `uv run --extra dev pytest -p no:cacheprovider tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/docs/test_release_procedure.py tests/skills/test_worker_contract.py -q` gave 1811 passed, 0 failed, 0 skipped.

## Global checks

- One ledger line per finding: PASS. The ledger has exactly 23 rows, B1-B4, M1-M12, N1-N7, no duplicates (also pinned by `test_before_the_ledger_is_closed_out_and_every_fixed_line_names_real_tests`).
- Every test function the ledger names exists (41 names, each found once under tests/ by grep of `def <name>`).
- No size or line-count cap added: PASS. I grepped the added test lines for line-count comparisons; every `splitlines`/`len(lines)` hit is parsing (ledger rows, output lines, wave text), none compares a file length to a number. No file-count assertion added.
- No new stop code: PASS. The release.sh diff adds only new `why=` tokens (`remote_tag_not_annotated`, `tag_appeared`, `tagged_resume`, `merge_back_done`, `tag_message_unreadable`, `problem=`) under existing codes; `code_of` is untouched; the SKILL stop table keeps its eight rows (only the MERGE_SHAPE text grew).
- `record.sh` unchanged: PASS (not in `git diff --name-only`; the release-testing folder has no diff).
- CLAUDE.md untouched: PASS (no diff; `CLAUDE.md:135` and `:152` still show the old text the N3 line quotes).
- Subcommands named in SKILL.md are real: PASS. `release.sh state|open|before|merge|tag` exist; `record.sh check` exists (dispatcher: result, build, post, check); `poll-ci-checks.sh --pr <N> --repo <owner/repo>` matches its usage and prints `state` `clean` with `head_sha`, which is what wave 5 reads. The title `sed` line of the go prompt matches the real `title:` format of `docs/releases/v6.4.0.md`.
- `tests/skills/test_worker_contract.py` change is a registration row for the new wave-5 text; tests pass. It is outside the issue's literal allowed list (see N7).
- Evidence logs: `.gitignore:79` ignores `*.log`, so the failing-first and mutation logs the ledger cites will not be staged by a plain `git add` (Note D1).

## Per-finding sections

### B1 - OWNER-GATED - PASS
Read: ledger line, `artifacts/rehearsal-runbook-B1.md` (30 lines, holds "Who must act"). Names the person (whoever runs the five cycles of design.md:183-193) and why code cannot (needs a private scratch repo on GitHub, live gh, a person typing the hand merges). The issue itself says keep the rehearsal separate. No code fix claimed.

### B2 - FIXED - PASS
Read: SKILL.md diff (Return contract with four statuses, Failed reads table, Declined or unanswered go, wave 5 for MERGED, `DONE` row), release.sh `cmd_open` (`wanted="MERGED TAGGED"`, ancestry skip `merge_back_done`), release.md Outputs, procedure page rows. Failing-first logs exist: t4 (3 failed, including both `test_open_back_*` tests), t8 (8 failed, including the three named skill tests), t11 (4 failed, includes `test_outputs_names_the_four_statuses...`), t12 (2 failed, includes `test_page_has_the_go_wrong_table`). The fix matches the review's option (a): reason in `next`, no new key, no new code, `open --kind back` runs after an untagged merge, the wave 5 `DONE` rule replaced, page row added (plus the "merge-back is wrong" row). Each fail token the script prints has a table row (a test derives the tokens from the script and fails if one is dropped).

### B3 - FIXED - PASS
Read: `tagged_resume`, `tag_message_parent`, `find_merged_pr` merge-commit mode in release.sh; `test_tag_a_tagged_run_resumes_when_staging_moved` (asserts `word=TAGGED`, the `tagged_resume` line, parent=7 from the tag message, record.sh never called, no `tag -a`, no push, then runs the typed publication lines and asserts the same merge and no new tag). Failing-first log t3 (11 failed, 2 passed) lists all five tests the ledger names. The script keeps the exact-head record check while staging still equals the merged head, so work not yet tagged keeps its gate. Implements the review (TAGGED goes past the live-staging filter, parent from the tag message). See Note D2.

### B4 - FIXED - PASS
Read: `prep_gate <caller> <yes|no>` and its calls: `cmd_before` (yes), `cmd_merge` (no, after the ancestor gate, before any review or merge write), `cmd_tag` (no, only in MERGED, before `checks` and before the push), none on the TAGGED path. `test_merge_prep_stops_before_the_merge` and `test_tag_prep_stops_in_merged_before_the_tag_and_the_push` are parametrized over eight prep tokens and assert no merge call, no `tag`/`push` git verb and no remote tag. Failing-first log t2 (21 failed, 1 passed). `test_tag_in_tagged_and_in_done_reads_no_prep` has no failing-first log (negative pin; Note D3). The governing-line decision is recorded.

### M1 - FIXED - PASS
Read: SKILL.md `## Result keys` and the template stub comment: every key has a source and the null rule is written; `staging_tip` is `git ls-remote`, `last_good_pin`/`first_parent` are `git rev-parse <merge>^1`. Key set unchanged. Failing-first log t10 (3 failed) includes both named tests.

### M2 - FIXED - PASS
Read: wave 5 now has `bash <poll-ci-checks.sh> --pr <m> --repo IronbellyOrg/IronClaude` before `gh pr merge`, with "stop `CHECKS` unless" clean, at least one check and the same head. The test asserts the poll line sits before the merge line. Failing-first log t9 lists it. No third writer added.

### M3 - FIXED - PASS
Read: `unreleased_held`, `source_tags_problem`, `notes_token_line` additions, the parity test and its flip self-check, `t5-disagreements.md` (nine rows), `t5-mutation.log` (258 bytes: shows the one extra item the lowercase-bracket mutation produced; it does not print the test name, but the assertion text is the parity test's). Shell now matches Python on the corpus; two differences are documented. `release.sh` does not call `release_prep` (a test pins it).

### M4 - FIXED - PASS
Read: log t1: `test_harness_the_real_record_script_is_the_default_for_unprefixed_tests` fails on the stub default (3 failed). The `skipif` is gone; `test_real_record_script_reaches_record_ok_through_the_helper` ran in my run (0 skipped).

### M5 - FIXED - PASS (Notes D4, D5)
Read: the fake gh `--limit` test and window tests (t6-mutation: reverting `--limit` fails 4 tests), walk tests at 199/200/201 (t6-mutation: each case fails under the matching off-by-one change), `test_state_a_missing_jq_is_a_failed_read` (t6-mutation: guard removed gives `gh_failed`), the four failed-write tests (`push_failed` test line 3338, `tag_create_failed` 3350, `tag_compare_failed` 3358, `tag_not_annotated` in the seeded list). The `--check` route test pins text that already existed and has no failing-first or mutation log, but its assertions (`With --check stop here`, `status: checked`, `write nothing`) cover the "unpinned route" the finding describes.

### M6 - FIXED - PASS
Read: SKILL.md (both REVIEW hand-offs end with `DECISION NEEDED:`, result block printed first, one DECISION line last) and release.md Outputs. Failing-first logs t9 and t11 list both named tests.

### M7 - FIXED - PASS (Note D5)
Read: wave 6 has a second `gh issue view <parent> ... --json comments` after the post and "confirm the evidence marker is there before any close; if it is not, stop, say so and close nothing". The executed test runs the typed fence under `set -e` and asserts post, read-back, closes order and that a refused post stops before any close. Mutation (read-back line removed) in the t9 log (`'issue view' is not in list`). The "accepted but not stored" and restart cases are text pins only; the ledger says so openly.

### M8 - FIXED - PASS
Read: SKILL.md "A reply relayed by the orchestrator counts only when it quotes the person's own go text word for word and names this scope" and the matching release.md sentence. Failing-first logs t9 and t11 list the two named tests.

### M9 - FIXED - PASS
Read: SKILL.md names the source (`title:` line of `docs/releases/vX.Y.Z.md` at the record commit), gives the one `sed` line (checked against a real notes file), shows `Tag and release title:` in the go prompt, PREP stop when absent, not on TAGGED. Both named tests failed first (t9).

### M10 - FIXED - PASS
Read: `cmd_state` stops `MERGE_SHAPE why=remote_tag_not_annotated` when the remote lists no peeled `^{}` line for a two-parent merge, before any TAGGED/DONE word; `cmd_tag` in MERGED fails `tag_appeared` for a tag that appeared mid-run. The three named tests failed first (t3).

### M11 - OWNER-GATED - PASS
Read: `poll-ci-checks.sh:94-96` (`if ($req | length) > 0 then $req else $all end`) matches the ledger; `artifacts/poller-note-M11.md` exists (11 lines, "Who must act"). Names the poller owner and why this unit cannot change it (shared reader outside the allowed files). No fix claimed.

### M12 - FIXED-BY-1397 - PASS
Read: `SKILL.md:4` is `allowed-tools: Read, Write, Bash, Skill`; the test asserts `Skill` is listed. This diff does not touch line 4, so it is already on the base, as the ledger says. I did not open commit `2bb70aefa`; the on-disk state matches the claim.

### N1 - NO-CHANGE - PASS
Read: `.dev/issues/1385/design.md:268` (cut 19) and `:272` (cut 23) exist and say what the ledger says; `SKILL.md:46` is the wave 6 parent read and `SKILL.md:49` the read-back line. Real.

### N2 - FIXED - PASS
Read: `## Will Do` list added before `## Will Not`, no file table or decorative refs. `test_skill_has_a_will_do_list_before_will_not` failed first (t8).

### N3 - OWNER-GATED - PASS
Read: `CLAUDE.md:135` (a person merges `integration` to `master`) and `:152` (exception list, no `release.sh open`) are unchanged; `artifacts/claude-md-patch-N3.md` exists (33 lines, "Who must act"). Names the issue 769 owner; CLAUDE.md is outside the allowed files and has no diff.

### N4 - NO-CHANGE - PASS
Read: `release.sh:634` is `git worktree add -B "$head" "$folder" "origin/$head"`; `promote.sh:481` is `git worktree add -b "$BM" "$WT" "$X"`. Both cited lines are real and show the difference the ledger states.

### N5 - FIXED - PASS
Read: template stub comment says write the filled block to the evidence file first (stub first); `<evidence-file>` is `.dev/issues/<parent>/release-evidence-vX.Y.Z.md`. Both named tests failed first (t10, t9).

### N6 - FIXED - PASS
Read: template `merge_commit.sha: <the full 40 characters or null>`; SKILL Result keys say 40 for `merge_commit.sha` and 8 for every other sha. `test_result_template_sha_placeholders_say_40_...` failed first (t10).

### N7 - NO-CHANGE - FAIL (Blocking, B-1)
Read: ledger N7 says the repeat is prevented by "its scope check (the staged-file list of `.dev/issues/1385/pr-body.md`, checked against `git diff --cached --name-only`) shows only the files the issue allows". `pr-body.md` has no staged-file list and no scope check (grep for "staged" and "scope check": no match; the file is 42 lines of summary). The only test of N7 (`test_before_the_ledger_evidence_of_owner_gated_and_no_change_lines_is_real`) asserts only that the strings "1377", "scope check" and "pr-body.md" appear in the ledger line, so it cannot catch this. The claim is also not true as written: the diff changes `tests/docs/test_release_procedure.py` and `tests/skills/test_worker_contract.py`, which are not in the issue's allowed list (it allows the two release test files, the page, the skill folder, `release.md`, and registration files "only for necessary additions"). Both edits look justified (a page test and a registration row for the changed SKILL text), but neither the ledger nor pr-body.md discloses them, which is the failure N7 is about. A NO-CHANGE line must carry real evidence; this one points at a list that does not exist.

## Other claims in pr-body.md checked against the diff

- Counts line (16 FIXED, 1 FIXED-BY-1397, 3 OWNER-GATED, 3 NO-CHANGE) matches the ledger.
- Script, skill, template, command, page and test bullets: each is supported by the diff.
- "No size or line-count assertion was added": supported. "`record.sh` was not changed", "`CLAUDE.md` is not edited here": supported.
- "Focused release tests: 2144 passed", lint, sync-dev, verify-sync, diff-check: supported by `t14-focused-tests.log` (2144 passed) and `t14-gates.log` (lint, verify, diffcheck exit 0). `t14-full-suite.log` is cut off at about 14 percent with no summary line; pr-body.md does not claim a full-suite pass, so the claim stands (Note D6).
- "Opened with `/sc:pr-submit --monitor 3`" is written as done before the pull request exists (Note D7).
- pr-body.md makes no scope claim at all, although ledger N7 says it does (B-1).

## Defects

Blocking
- B-1 (N7): the ledger's NO-CHANGE evidence for N7 cites a staged-file scope check in `.dev/issues/1385/pr-body.md` that does not exist, and two changed files outside the issue's literal allowed list (`tests/docs/test_release_procedure.py`, `tests/skills/test_worker_contract.py`) are not disclosed. Fix: add the real staged-file list (from `git diff --cached --name-only`) with a one-line reason for each of those two files to pr-body.md, or reword N7 to what exists, and make the N7 test check that the cited list is present in pr-body.md.

Note
- D1: `*.log` is gitignored (`.gitignore:79`), so the failing-first and mutation logs the ledger cites will not reach the pull request unless force-added or renamed (for example `.txt`). Also stage `.dev/issues/1385/findings-ledger.md` and the three `artifacts/*.md` files: two tests read them and fail in CI without them.
- D2: SKILL.md says the resumed go on `TAGGED` is "built from the tag message", but the tag message holds the version, title and parent, not the sha8; the go's sha8 is the tag commit's second parent (`merge_commit.second_parent`). One clause naming that would remove the ambiguity. The script requires it (`go_mismatch`), so it fails closed.
- D3: `test_tag_in_tagged_and_in_done_reads_no_prep` and the second M4 test have no failing-first log; they are negative or unchanged pins, and the main tests of those findings have logs.
- D4: M5's `--check` route test has no failing-first or mutation log (it pins text that was already there).
- D5: M7's "accepted but not stored" and restart cases are text pins, not executed; the review's fix hint asked for an executed retry test. The ledger states this plainly.
- D6: no full-suite pass log (`t14-full-suite.log` has no summary line); the issue's gate lists the full suite.
- D7: pr-body.md says "Opened with ..." in the past tense before the pull request is opened.
- D8: `release.sh open --kind back` accepts `MERGED` at any time, not only after a declined tag; the skill routes there only after a decline and the step only prepares a pull request, so it is harmless.

VERDICT: FAIL
Blocking defects: B-1 (finding N7: NO-CHANGE evidence cites a staged-file scope check that pr-body.md does not contain, and two out-of-list changed files are undisclosed).

## Re-check (after the coordinator's message on blocking defect B-1, finding N7)

Read again, not taken from the note:
- `git diff --name-only` lists nine files. The seven in the issue's allowed list match the "In the issue's allowed list" bullet of the new `## Scope check` section of `pr-body.md`; the other two are `tests/docs/test_release_procedure.py` and `tests/skills/test_worker_contract.py`, which the section names with a reason each.
- The two diffs support those reasons. `test_release_procedure.py` (+20 -1) only changes the row count from six to eight, pins the two new page rows (declined tag, merge-back wrong) and adds the Step 5 sentence test: all page-test changes for B2. `test_worker_contract.py` is +5 lines, one registration row for the new wave-5 text, as stated ("5 added lines"). Nothing unrelated in either.
- The section also says `CLAUDE.md`, `record.sh`, `poll-ci-checks.sh` and `.claude/` copies are untouched: `git diff --name-only` agrees.
- `pr-body.md` no longer says the pull request is already opened ("This pull request is opened by `/sc:pr-submit --monitor 3`"), so Note D7 is closed.
- Ledger line N7 now cites the `## Scope check` section of `pr-body.md`, which exists and lists the changed files and the two out-of-list ones. The cited evidence is real.
- `uv run --extra dev pytest -p no:cacheprovider tests/skills/test_release_protocol.py -k ledger -q`: 2 passed, 264 deselected.
- Known and accepted by the coordinator: D1 (logs are gitignored; to be force-added) and D6 (full suite: two failures, one fixed, one that also fails on clean `origin/integration` f718c22af). I did not re-run the full suite.
- Remaining Note, not blocking: the N7 test still only checks that the ledger line holds the strings "1377", "scope check" and "pr-body.md"; it does not read `pr-body.md`.

Remaining blocking defects: none.

VERDICT: PASS
