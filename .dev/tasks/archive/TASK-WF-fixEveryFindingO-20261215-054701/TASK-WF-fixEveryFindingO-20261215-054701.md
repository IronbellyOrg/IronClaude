---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-fixEveryFindingO-20261215-054701
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Fix every finding of the conformance review of /sc:release (issue 1385)

Source: ./source.md
Goal: All 23 graded findings of the review of `/sc:release` (4 Blocking B1 to B4, 12 Medium M1 to M12, 7 Note N1 to N7, listed in `.dev/issues/1385/review.md`) end FIXED with a test that fails on today's code, OWNER-GATED with the exact reason, or NO-CHANGE with evidence; the command, skill, script, result template, procedure page and tests of `/sc:release` change accordingly, and `.dev/issues/1385/findings-ledger.md` holds one line per finding.

## Constraints

- The unit is `src/superclaude/commands/release.md`, `src/superclaude/skills/sc-release-protocol/` (`SKILL.md`, `scripts/release.sh`, `templates/result.md`), `tests/skills/test_release_protocol.py`, `tests/commands/test_release_command.py`, `docs/developer-guide/release-procedure.md` with its test `tests/docs/test_release_procedure.py`, and one new parity test file. Edit only `src/` for installed primitives, then run `make sync-dev`; the `.claude/` copies it writes are never staged.
- Add no size, line-count or file-count limit anywhere (issue 1379 removes the caps): no test, constant or sentence that bounds the length or file count of the skill, command or references. The window sizes and the 200-commit walk inside `release.sh` are behavior limits, not caps, and stay.
- The set of eight stop codes, the five subcommands and the two writer functions `do_merge` and `do_tag` are closed interfaces: add no stop code, no subcommand and no other function that merges, pushes or tags. New reasons are new `why=` tokens under an existing code.
- Builder decisions are already taken and recorded in `.dev/issues/1385/progress.md` under "Answered by the builder": the failure reason goes in `next` (B2), the permanent tag is why the prep check runs at the merge and the tag and design line 109 governs (B4), a tagged resume finds the pull request from the tag and builds the resumed go from the tag message (B3), both REVIEW hand-offs end with a `DECISION NEEDED:` line after the result block (M6), B1 is OWNER-GATED, M11 is a recorded note only.
- `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` belongs to issue 1384: this plan does not need to change it (a tagged resume never calls it when staging moved). If a task proves a change is unavoidable, make the smallest change in this unit's own pull request and say so in `.dev/issues/1385/pr-body.md`.
- `CLAUDE.md` is never edited (guard tests tied to issue 769 refuse it): its patch goes under `./artifacts/` and is listed as waiting for the issue 769 owner.
- Every FIXED claim is proven by a test that fails first on today's code and passes after the fix, or by a read of the final text with the line; write the failing run into the ledger line.
- Files written for people use plain English, no em dashes or en dashes, and times in US Central only.

## Phase 1: Test harness groundwork

## Task 1: Make the fake GitHub honor --limit, run the real record test by default, and add a many-commit builder

Edit `tests/skills/test_release_protocol.py` only. In the `FAKE_GH` source string (lines 84 to 142), when an `answers` entry matches (lines 105 to 115) and the call carries `--limit N` and the entry's `out` parses as a JSON list, print only its first N items; today the whole list is printed whatever the limit (finding M5). Add `Scratch.seed_commits(branch, count)` (next to `seed_commit` at line 357) that makes `count` empty commits on an origin branch and pushes once, for the 199, 200 and 201 walk cases of Task 6. For finding M4, the real `record.sh` test (the one marked `skipif` at lines 831 to 833 and the `RELEASE_TEST_RECORD_SH` branch of `Scratch.__init__` at lines 209 to 210) must run in a normal pytest run: default `RELEASE_TEST_RECORD_SH` to `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` of the checkout when the variable is unset, keep the variable as an override, keep the stub for every test whose name starts with the prefixes of line 553, and update the module docstring at lines 13 to 16.

Acceptance criteria:
- A new test drives the harness gh with a JSON list of 60 items and `--limit 50` and sees exactly 50 items; it fails on today's harness (all 60 printed).
- The real-record test is no longer skipped: `uv run --extra dev pytest -p no:cacheprovider tests/skills/test_release_protocol.py -q` reports no skip, and a new assertion fails if the default path is removed.
- The baseline counts only grow: today both unit test files give 204 passed and 1 skipped, afterwards at least 205 passed and 0 skipped, `uv run ruff check tests/skills/test_release_protocol.py` is clean, and no test in the file is weakened.

## Phase 2: Script fixes in release.sh

## Task 2: Run the prep check at the merge and at the tag (finding B4)

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-protocol/scripts/release.sh`. The prep legs now live inline in `cmd_before` (lines 414 to 443: the tag-absent leg, the newest remote tag, `CHANGELOG.md` `[Unreleased]` entries, `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py`, the notes file and its template tokens). Move them into one function `prep_gate <yes|no>` (the argument says whether the tag-absent leg runs) placed beside `record_gate` (line 367), keeping every `prep_stop` reason and key as it is, and call it from three places: `cmd_before` with `yes` (unchanged output), `cmd_merge` with `yes` right after `ancestor_gate` (line 619) and before the review check, and `cmd_tag` with `no` right after the record head check (line 682) and before `checks` (line 683), which only runs in state `MERGED`. Design line 109 governs: the tag and the public release page are permanent, so a stale `[Unreleased]`, a stale `SOURCE_TAGS` or an unfilled notes file must stop before the merge and before the tag. The prep gate is never run on the `TAGGED` path (Task 3 routes it away), because once the tag exists the tag-absent and `SOURCE_TAGS` legs cannot hold. Move the `unreleased_held` count and the `SOURCE_TAGS` name list into small functions too (used again by Task 5). Update the tests in `tests/skills/test_release_protocol.py` that list check names in order: `test_tag_creates_compares_pushes_and_proves_in_that_order` (line 2138, add `prep` after `record`) and the merge tests built on `merge_ready` (line 1857) and `run_merge` (line 1888).

Acceptance criteria:
- New tests fail on today's script and pass after: `merge` stops `CHECK prep stop code=PREP` with a `gh pr merge` call count of zero for each of `unreleased_entries`, `source_tags_stale`, `notes_template_left`, `notes_missing`, `changelog_missing` and `tags_none`, and `tag` in state `MERGED` stops with the same codes and no `git tag` and no `git push` call (parametrized, one case per why token).
- A new test shows `tag` in state `TAGGED` and in state `DONE` prints no `CHECK prep` line and makes no prep read; another shows `before` prints the same prep lines as before the move.
- `test_every_stop_code_has_a_seeded_case`, `test_tag_the_only_writers_are_do_merge_and_do_tag` and `test_raw_line_scan_passes_on_the_script_and_fails_on_a_squash` still pass: no stop code, subcommand or writer was added.
- `uv run --extra dev pytest -p no:cacheprovider tests/skills/test_release_protocol.py -q` and `uv run ruff check` on the touched test file pass.

## Task 3: Let a tagged run resume when staging moved, and refuse a remote tag that is not annotated (findings B3 and M10)

Depends on: Task 2

Edit `src/superclaude/skills/sc-release-protocol/scripts/release.sh`. Today `cmd_tag` calls `find_merged_pr` (lines 294 to 321, which requires the merged pull request head to equal the live staging tip from `git ls-remote`), so once staging moves after the tag, `state` prints `TAGGED` but `tag` stops `PR_SELECT why=no_merged_pr` (line 671) and the resumed go cannot be built (`record.sh` refuses a moved head, lines 1117 to 1120). Fix: add an optional merge-commit match to `find_merged_pr` (a global set by the caller; when set, it matches `.mergeCommit.oid` instead of the staging-tip head test and keeps the version and `--go` tests); add a branch in `cmd_tag` for state `TAGGED` (today it falls into the shared `MERGED | TAGGED` case at line 667) that: reads the merge commit from `ST_MERGE` and its second parent, runs `shape`, stops `CHECK record stop code=RECORD why=go_mismatch` when `--go` is not a prefix of that second parent, finds the pull request with the merge-commit match, runs `checks` on that pull request and head, reads the parent issue number from the tag message `(parent issue #<n>)` (fetch the tag object by an explicit refspec first when it is not local; a tag message without it is `fail tag why=tag_message_unreadable`), and prints `CHECK already_final pass tag=v<version> merge=<8> parent=<n>`. When the live staging tip still equals the head, also run `record_gate` and require the head as today (the guard against a tag made by hand, `test_tag_a_tag_already_on_the_remote_still_needs_the_record_and_checks`, line 2221); when staging moved, print one `CHECK tagged_resume pass staging_moved=yes record=not_rechecked` line instead and never call `record.sh`. For finding M10, read annotated-ness from `git ls-remote` alone: an annotated tag lists both `refs/tags/vX` and `refs/tags/vX^{}`, a lightweight tag lists only the first; in `cmd_state` (line 238 falls back to the tag object) and in `cmd_tag`, a lightweight remote tag on a two-parent merge stops `CHECK shape stop code=MERGE_SHAPE why=remote_tag_not_annotated` before any `TAGGED` or `DONE` word and before any `already_final`. In state `MERGED`, the remote tag block at lines 686 to 698 becomes a `fail tag why=tag_appeared` (a tag appeared while the run read; rerun). Leave a `# shortcut:` comment where a fixed window is kept. Update the existing tests that change meaning: `test_state_reads_a_lightweight_tag` (line 1147, now a stop), `test_tag_a_rerun_after_the_tag_is_pushed_is_already_final` (line 2354) and the already-final assertion at line 2235 (the final line now carries `parent=7`), and add the new cases to `tests/skills/test_release_protocol.py`.

Acceptance criteria:
- A new test reproduces B3 and fails on today's script: after `tag` succeeds (`tag_ready`, `run_tag`), staging moves (`seed_commit("candidate", ...)`), `state` still prints `TAGGED`, and a rerun of `tag` with the original go exits 0 with a `CHECK tagged_resume pass staging_moved=yes` line and a final `CHECK already_final pass tag=v1.2.3 merge=<8> parent=7`, with an empty record log (record.sh never called) and no `tag` or `push` git call.
- The parent number comes from the tag message: the stub `record.sh` prints `parent=1` in the test while the tag message says 7, and the output says 7; a tag whose message has no parent text and staging moved ends `CHECK tag fail why=tag_message_unreadable`.
- A new test shows the unmoved-staging `TAGGED` rerun still stops `RECORD` and `CHECKS` when the record or CI is bad (the guard of line 2221 kept), and a moved-staging rerun with red checks on the merged pull request still stops `CHECKS`.
- New tests show a remote lightweight tag on the right two-parent merge stops `why=remote_tag_not_annotated` in `state`, in `tag`, and never prints `already_final` (fails on today's script, which printed `CHECK already_final pass tag=v1.2.3` for it).
- `record.sh` is not modified (`git diff --stat` shows no change under `sc-release-testing-protocol`); the closed-interface tests of Task 2 still pass.

## Task 4: Let the merge-back open after an untagged merge, for a declined tag (finding B2, script part)

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, function `cmd_open`. For `--kind back`, `wanted="TAGGED"` (line 488) must become `wanted="MERGED TAGGED"`, because design line 203 says that when the merge is right and the owner wants no tag, the merge-back is still done (or the next release stops at `NOT_ANCESTOR`) and the result is `partial`. In state `MERGED` the printed pull request body (line 490) must say that no tag was made, for example "Bring release v<version> from <release> back into <development> as a merge commit; no tag was made. The head is frozen: ..." while the `TAGGED` body stays as it is. `release.sh state` keeps printing `MERGED` after such a merge-back (there is no tag), so nothing in the script changes there. Update `tests/skills/test_release_protocol.py`: the state matrix at lines 1739 to 1760 (`test_open_wrong_state`) and the assertion at line 2771 that pins `wanted="TAGGED"`.

Acceptance criteria:
- A new test fails on today's script and passes after: with a merged, untagged release merge, `release.sh open <version> --kind back` prints `NEXT open_pr`, the `cd <folder>` line and the `/sc:pr-submit --monitor 3 --frozen-head --head <release> --base <development>` line whose body says no tag was made, and exits 1 as an `open` always does after printing the hand-off.
- `open --kind back` in `NO_PR` and in `PR_OPEN` still ends `CHECK open fail why=wrong_state`, and `open --kind release` is unchanged.
- The assertion at line 2771 of `tests/skills/test_release_protocol.py` now names `wanted="MERGED TAGGED"` and `wanted="NO_PR PR_OPEN"`; the whole file passes.

## Task 5: Pin the shell prep legs to the Python ones with a shared fixture corpus (finding M3)

Depends on: Task 2

Add `tests/skills/test_release_prep_parity.py`. The shell prep legs (`unreleased_held` and the `SOURCE_TAGS` name list moved in Task 2, and `notes_token_line` at lines 335 to 357 of `release.sh`) are a copy of the Python legs in `scripts/release_prep.py`: `_leg_unreleased_empty` (line 507), `_leg_source_tags` (line 553) and `_leg_notes` (line 569, regex `X\.Y\.Z|YYYY-MM-DD|\[[A-Z][^\]\n]+\](?![(\[:])`). Do not call the Python from the shell (design cut 14 bans running candidate code in a read-only step). The new test imports `scripts/release_prep.py` by path with `importlib`, sources `release.sh` in a bash subprocess like `Scratch.call_shape` does (line 434), and feeds both sides one corpus of at least twelve texts per leg: changelogs with an empty `[Unreleased]`, one entry, a sub-heading only, blank lines only, a missing heading, a second `## [` heading directly after, and `[Unreleased]` with trailing text on the heading line; `SOURCE_TAGS` tuples with one name, several names, an empty tuple and a missing assignment; notes with `X.Y.Z`, `YYYY-MM-DD`, a bracketed capital phrase, a link `[Text](url)`, a reference `[Text][ref]`, `[Text]:` and a clean file. Wherever the two sides disagree, change `release.sh` to match the Python (the shared truth for `/sc:release-prep`) and add that case to the corpus.

Acceptance criteria:
- `uv run --extra dev pytest -p no:cacheprovider tests/skills/test_release_prep_parity.py -q` passes and compares the two sides on at least 36 corpus rows; the test fails when one corpus verdict is flipped on one side (a self-check inside the test file).
- Any disagreement found is listed in the ledger line of M3 with the script change that fixed it; if none was found the ledger line says so and cites the passing corpus run.
- No line of `release.sh` calls `release_prep.py`.

## Task 6: Test the list windows, the 200-commit walk and a missing jq (finding M5)

Depends on: Task 3

Add tests to `tests/skills/test_release_protocol.py` using the harness of Task 1 and the `# shortcut:` limits of `release.sh`. Windows: `gh pr list ... --limit 50` at lines 266, 301 and 605, `--limit 20` at line 502 and `--limit 100` at line 445 (count only, never a stop). For the merged-list window of `find_merged_pr` (line 301) a test with 60 merged pull requests, the matching one third in the newest 50, is found, and one beyond the window is not found and ends `NO_PR` (a documented shortcut: gh lists newest first, the newest matching release pull request is always near the front; record that in a comment next to the `--limit 50` and say when to upgrade). The open-list window (line 266) with more than one open pull request keeps `not_exactly_one` in `merge`. The walk (`git rev-list --first-parent --parents -n 200`, line 675) gets three cases built with `Scratch.seed_commits`: the merge commit at first-parent position 199, 200 and 201 of the release branch (199 and 200 tag, 201 stops `CHECK shape stop code=MERGE_SHAPE why=merge_not_found_by_walk`). A missing `jq` is tested by sourcing `release.sh` in bash with a `command` function that reports `jq` absent and calling `cmd_state`: it ends `CHECK state fail why=jq_missing`.

Acceptance criteria:
- The new tests run in the normal suite and each fails when its subject is broken: the window test fails if the harness ignores `--limit` (the Task 1 harness change reverted), the three walk cases fail if `-n 200` changes to `-n 199` or `-n 201` in the script.
- The `jq_missing` test fails if the `command -v jq` guard at the top of `cmd_state` is removed.
- The suite passes and `uv run ruff check` on the touched test file is clean.

## Phase 3: Skill, template and command text

## Task 7: Define the result contract, failed reads, the declined go and the tagged resume in SKILL.md (findings B2, B3 text, M12, N2, and the `--check` pin of M5)

Depends on: Task 4

Edit `src/superclaude/skills/sc-release-protocol/SKILL.md`. Add a section `## Return contract` after the waves that defines the four statuses of `templates/result.md` line 5: `complete` (state `DONE`, evidence posted or the parent already closed, parent closed, `stop:` null, `next: /sc:post-release vX.Y.Z`), `partial` (the run ended on purpose before every permanent act was done: the owner declined or did not answer the go after the merge so no tag was made, or a later step is left for the owner; `stop:` null and `next:` says what is left, including that with no tag the parent issue stays open and `candidate_open` of release-testing refuses the next candidate until the owner drops it or a later run tags it), `stopped` (a stop code ended the run: `stop:` holds the code and `next:` the `why=` token and what to do; or a `CHECK ... fail` line ended it: `stop:` null and the reason in `next:`), and `checked` (`--check` ended after wave 1, also the rule that today lives only at line 28). Add a section `## Failed reads` with one row for each `fail` token the script prints (`jq_missing`, `fetch_failed`, `ls_remote_failed`, `tag_commit_unreadable`, `gh_failed`, `gh_unreadable`, `staging_missing`, `release_missing`, `merge_refused`, `merge_commit_unreadable`, `tag_create_failed`, `tag_compare_failed`, `push_failed`, `tag_not_annotated`, `tag_message_unreadable`, `tag_appeared`, `wrong_state`, `frozen_head_missing`, `branch_checked_out_elsewhere`, `checkout_failed`, `local_branch_ahead`, `inside_checkout`) and for a failed `gh auth status` at wave 0, each saying what to tell the owner and printing `status: stopped` with `stop:` empty and the reason in `next:`; a refused merge or push is never retried. Add the declined or unanswered go: before any write the run ends `stopped` with `stop:` null and `next:` saying nothing was written; after the merge and before the tag the run ends `partial`. Change wave 4 so a declined tag skips the tag and the publish, change wave 5 to run `open X.Y.Z --kind back` in `TAGGED` or in `MERGED` after a declined tag (the one typed merge-back merge stays the only `gh pr merge` line), say that with a declined tag `state` still prints `MERGED` after the merge-back and the merge-back result is read from `gh pr view <m> --json state`, and skip wave 6's closes in that case. Change the resume table: `TAGGED` runs wave 4 publish from the tag message (`tag` prints `already_final ... parent=<n>`, with `CHECK tagged_resume` when staging moved) and the resumed go is built from the tag message instead of `record.sh check`. Finding M12: `allowed-tools` at line 4 becomes `Read, Write, Bash, Skill`. Finding N2: add a short `## Will Do` list before `## Will Not`. Write plain prose and keep the banned-token scan of `tests/skills/test_release_protocol.py` (`SKILL_BANNED`, line 2660) clean.

Acceptance criteria:
- New text tests in `tests/skills/test_release_protocol.py` fail on today's `SKILL.md` and pass after: the Return contract names `complete`, `partial`, `stopped` and `checked` each with its `stop:` rule; the Failed reads table lists every `fail` token found by grepping `release.sh` for `fail <name> why=<token>` (the test derives the token list from the script, so a new token without a row fails it); the declined-go and declined-tag rules are present; wave 5 names `MERGED` for a declined tag; the `TAGGED` resume row says the go is built from the tag message; `allowed-tools` contains `Skill`; a `## Will Do` section exists.
- A new test pins the `--check` route: wave 1 ends with `status: checked` and writes nothing, and the `--check` handling names that no write happens (the pin that finding M5 asked for); the existing tests `test_skill_routes_every_state_word_to_its_wave` (line 2752), `test_skill_scan_finds_none_of_the_banned_tokens_and_the_scan_can_fail` (line 2738, still exactly one `gh pr merge`) and `test_skill_stop_table_names_exactly_the_eight_codes` (line 2717) pass, edited only where the new rule changes their pinned sentence.
- No line limit or file limit is added, and `SKILL.md` contains no `src/superclaude/` path.

## Task 8: Fix the go prompt, the hand-offs, the publication title, the merge-back CI read and the evidence read-back in SKILL.md (findings M6, M8, M9, M2, M7 and the evidence-file part of N5)

Depends on: Task 7

Edit `src/superclaude/skills/sc-release-protocol/SKILL.md`. Finding M6: both REVIEW hand-off lines (lines 70 and 71) and the go prompt end with a `DECISION NEEDED:` line; the result block is printed first and the one `DECISION NEEDED:` line follows it as the last line of the chat message (change the sentence "Print the filled ... result.md last" of wave 6 to say so, and keep the go prompt's own last line). Finding M8: restore the relay clause of design line 133 at line 66: a reply relayed by the orchestrator counts when it quotes the person's own go text word for word and names the version and the sha8; a bare "yes", a coordinator summary or an agent's own message does not. Finding M9: name the source of `<short description>`: the text after `Release vX.Y.Z - ` in the `title:` line of `docs/releases/vX.Y.Z.md` at the record commit, read by one typed line (`git show <record-commit>:docs/releases/vX.Y.Z.md | sed -n 's/^title: "Release vX.Y.Z - \(.*\)"$/\1/p'`), shown in the go prompt on a new line `Tag and release title: vX.Y.Z - <short description>` before "The go covers", used for `--title` and for `gh release create --title`; when the notes have no such line the run stops `PREP` and says to add it (run `/sc:release-prep X.Y.Z`). Finding M2: before the merge-back merge, add a typed read `bash <poll-ci-checks.sh> --pr <m> --repo IronbellyOrg/IronClaude` (installed copy first, project copy second, the same two paths wave 0 names) and stop `CHECKS` unless it prints state `clean`, at least one check and the head equal to the pull request head; no third writer. Finding M7: after posting the evidence comment, read the parent's comments again and confirm the hidden evidence marker (the text `sc:release evidence vX.Y.Z` inside an HTML comment, exactly as wave 6 already writes it) is there before closing any issue; if it is not, stop and say so without closing. Finding N5 (evidence file): `<evidence-file>` lives under `${TMPDIR:-/tmp}` like `<notes-file>`.

Acceptance criteria:
- New text tests fail on today's `SKILL.md` and pass after: both REVIEW lines and the go prompt carry `DECISION NEEDED:` and wave 6 puts the block before that line; the relay clause is present and the go-text test `test_skill_pins_the_go_sentence_and_the_decision_needed_line` (line 2689) also pins it; the `title:` source line, the `Tag and release title:` go-prompt line and the PREP stop for a missing title are present; wave 5 holds the typed poll line before `gh pr merge`; wave 6 holds a second `gh issue view <parent>` after the `gh issue comment <parent>` line and before the first `gh issue close`; `<evidence-file>` is placed under `${TMPDIR:-/tmp}`.
- `tests/skills/test_turn_end_marker.py` and `tests/skills/test_worker_contract.py` still pass with the new marker lines.
- `test_skill_scan_finds_none_of_the_banned_tokens_and_the_scan_can_fail` still sees exactly one `gh pr merge` in `SKILL.md`.

## Task 9: Give every result key a source and a null rule, make the merge sha full length, and add stub-first wording (findings M1, N6, N5)

Depends on: Task 7

Edit `src/superclaude/skills/sc-release-protocol/templates/result.md` and the result paragraph of `SKILL.md`. Finding M1: say where `staging_tip` (first 8 characters of `git ls-remote origin refs/heads/<staging>` before the merge), `last_good_pin` and `merge_commit.first_parent` (first 8 characters of `git rev-parse <merge>^1`) come from, and the null rule (a key whose read did not run in this run is `null`, never guessed), in the stub comment at line 1 of the template and in the `SKILL.md` result paragraph; leave the key set and the `release.sh` output unchanged (`release.sh` line 215 stays, tests at lines 1052 and 1065 pin it). Finding N6: `merge_commit.sha` becomes the full 40-character sha (the hand-off to post-release reads it, design line 301); every other sha key keeps 8 characters. Finding N5: the template line and the `SKILL.md` text say "copy the template, fill every placeholder, write it to the evidence file first (stub first), then print and post it", as closeout says.

Acceptance criteria:
- `test_result_template_has_exactly_the_keys_with_next_last` (line 2631) and `test_result_template_key_set_fails_when_a_key_is_added_or_removed_by_hand` (line 2642) still pass with the same 26 key paths; new assertions fail on today's template and pass after: the `merge_commit.sha` placeholder says 40 characters and the other sha placeholders say 8, the three keys of M1 name their source command and the null rule, and the stub comment says stub first.
- A new test proves every one of the 26 key paths is covered by one named source in `SKILL.md` or the template comment (the test lists each key and asserts its source sentence exists), so a future key without a source fails.
- The template still holds one fenced yaml block printed last and no `src/superclaude/` path.

## Task 10: Make the command text keep its promises (findings B2 and M6 in the command, M8)

Depends on: Task 7

Edit `src/superclaude/commands/release.md` and `tests/commands/test_release_command.py`. Line 52 says the block holds "the stop code and reason" although no reason key exists: say that the block holds the status, the stop code (empty after a failed read), and that the reason after a stop or a failed read is printed in `next`; say the four statuses in one sentence each (or point to the Return contract of the skill by its installed path). Keep "When the run needs the owner, the last line of the chat message starts with `DECISION NEEDED:`", now true for the go prompt and both REVIEW hand-offs, and say the line follows the result block. Line 20: the relayed go counts only when it quotes the person's go word for word and names the version and sha8 (same wording as the skill). Do not add a line limit; the command stays inside the developer guide's "about 80 to 150 lines".

Acceptance criteria:
- New assertions in `tests/commands/test_release_command.py` fail on today's `release.md` and pass after: the Outputs section names the reason-in-`next` rule, the four status words, the `DECISION NEEDED:` line after the block for the REVIEW hand-offs, and the word-for-word relay wording matching `SKILL.md`.
- The existing command tests (usage stops, never-as-worker, no `--unattended`) pass unchanged and `uv run ruff check tests/commands/test_release_command.py` is clean.
- `release.md` has no assertion on its length anywhere, and the file stays free of `src/superclaude/` paths.

## Phase 4: Procedure page

## Task 11: Add the declined-tag and merge-back-wrong rows to the procedure page (finding B2, page part)

Depends on: Task 4

Edit `docs/developer-guide/release-procedure.md`, the "If something goes wrong" table (lines 204 to 213) and Step 5, and `tests/docs/test_release_procedure.py`. Add two rows from design section 13: "The merge is right and no tag is wanted (untagged)": do not touch the release branch, run the merge-back anyway with `/sc:release X.Y.Z` (it opens the merge-back after an untagged merge), or the next release stops at `NOT_ANCESTOR`; the result is `partial`; the parent issue stays open and release-testing refuses the next candidate with `candidate_open` until the owner drops it or a later run tags it; and "The merge-back is wrong": a revert pull request into the development branch, led by a person; the next run's `NOT_ANCESTOR` shows whether development holds the release branch. In Step 5 add one sentence that the merge-back is also done after an untagged merge when the owner declines the tag. `test_page_has_the_go_wrong_table` (line 235 of the page test, row count asserted at line 241) changes from six rows below the header to eight and asserts the two new rows by their key words.

Acceptance criteria:
- The page test fails on today's page (six rows) and passes after (eight rows, key words `no tag`, `partial`, `candidate_open`, `revert pull request` present).
- The other page tests pass unchanged: nine H2 headings and eight contents anchors (`test_contents_links_resolve`, line 344), banned merge options (line 286), every `gh` line names the fork (line 280), and the page-versus-script test `test_page_lines_match_the_script` (line 2562 of `tests/skills/test_release_protocol.py`).
- The page contains no em dash or en dash and no `src/superclaude/` path.

## Phase 5: Owner-gated records, notes and the ledger

## Task 12: Write the owner-gate and note artifacts for B1, M11 and N3

Write three files under `./artifacts/` of this package. First `./artifacts/rehearsal-runbook-B1.md` (finding B1, OWNER-GATED): the exact steps of the five rehearsal cycles of design section 12 (`.dev/issues/1385/design.md` lines 183 to 193: a name-swapped scratch copy of the rehearsal repository with a third long-lived `staging` branch and a stub roles file, a stub parent issue with a record that a stub `record.sh` accepts, the five cycles of normal path, refusals, release branch moves, hand-made bad merges and kill-and-rerun, with what each proves), where to attach the output (a comment on issue 1269 before closing it), cycle 4 running `tag` after a hand merge so the merged-pull-request CI read of design line 314 is proven, and the exact reason code cannot do it: it needs a private scratch repository on GitHub, a `staging` branch, live `gh` access and a person who types the hand merges standing in for the owner's bypass. Second `./artifacts/poller-note-M11.md` (finding M11): the note for the owner of `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` that lines 94 to 96 read only the required checks whenever any exist, while `release.sh` function `checks` (line 559) needs every check on the head; latent today because the release ruleset (`.github/rulesets/protect-master.json`) lists none; the owner of the poller decides whether to extend the shared reader or its contract; this unit changes nothing. Third `./artifacts/claude-md-patch-N3.md` (finding N3): the exact replacement text for `CLAUDE.md` line 135 (it still says a person merges `integration` to `master`; it must describe `/sc:release`) and line 152 (the list of four cases of internal temporary checkouts must add `release.sh open` and its temporary worktree under `${TMPDIR:-/tmp}`), read from the current `CLAUDE.md` and written as before and after text; do not edit `CLAUDE.md`.

Acceptance criteria:
- Each file exists, is plain English with no em dash or en dash, quotes the real file and line it rests on, and states who must act (the person who runs the rehearsal, the owner of the poller, the issue 769 owner).
- The B1 runbook lists all five cycles and the attachment target, and says in one sentence why this is not a code change; `git diff` shows `CLAUDE.md` unchanged.
- The three files are listed in the ledger lines of B1, M11 and N3 and named in `.dev/issues/1385/pr-body.md` (Task 13) as "waiting for": the rehearsal runner, the poller owner and the issue 769 owner.

## Task 13: Write the ledger, the pull request body and the progress record, and bring every gate green

Depends on: Task 12

Write `.dev/issues/1385/findings-ledger.md` as a table with the columns finding ID, grade, status, evidence, one line for each of the 23 findings of `.dev/issues/1385/review.md` (B1 to B4, M1 to M12, N1 to N7). Status is FIXED (name the file and the test that fails without the fix, and the failing run), OWNER-GATED (B1, M11 and N3 with the artifact of Task 12 and the person who must act) or NO-CHANGE with evidence: N1 (typed publication and closes are deliberate, design cuts 19 and 23 at `.dev/issues/1385/design.md` lines 268 and 272; each typed write has a read before it, now also a read-back by Task 8), N4 (`release.sh` `git worktree add -B` against `promote.sh` `-b` at `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` lines 562 to 568 differ in meaning, so no shared helper) and N7 (a disclosure in pull request 1377 with no code to change). Write `.dev/issues/1385/pr-body.md` for the pull request: what changed per finding group, that `record.sh` was not changed (or the one minimal change and why), the three items waiting for people, and the Generator-Constraint note if a gate or validator file was touched. Append dated milestone lines (US Central) to `.dev/issues/1385/progress.md` and the choices not yet listed there (the title source of M9, the shortcut windows of M5, the unmoved-staging guard of B3).

Acceptance criteria:
- The ledger has exactly 23 finding lines, no ID twice, and each FIXED line names an existing test function (a check by grep over `tests/` finds every test name written in the ledger) and says that test fails on the code before the change.
- All gates are green and their output is quoted in `.dev/issues/1385/progress.md`: `uv run --extra dev pytest -p no:cacheprovider tests/skills/test_release_protocol.py tests/skills/test_release_prep_parity.py tests/commands/test_release_command.py tests/docs/test_release_procedure.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/release_prep -q`, `uv run ruff check` on every touched Python file, `make sync-dev` then `make verify-sync`, `git diff --check`, and the full `uv run --extra dev pytest -p no:cacheprovider -q`.
- `git diff --cached --name-only` and `git status --short` show only the allowed files and this package under `.dev/tasks/`, no `.claude/` path (except `.claude/settings.json`), no `CLAUDE.md` and nothing under `.dev/issues/`.
