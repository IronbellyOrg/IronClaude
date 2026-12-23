---
variant: 2
persona: analyzer
focus: root-cause analysis and evidence-based reasoning (architecture domain)
issue: 1456
status: draft for adversarial debate
---

# Requirements specification, variant 2: solved-issue registry (issue 1456)

## Summary

Background: issue 1456 asks for a registry of closed, merged issues so `/sc:issue --create` and `--claim` can start from a checked earlier example (for instance #926, pull request #947) instead of researching a repeat of the same kind of work. The 775,000-token figure is the sum of eleven worker runs over two repositories, not one research.
What each answer does: this design keeps both owner rules. Closeout stays a writer of GitHub comments only (no commit, no repository file). Create keeps screening and judging every issue at every depth. The price is that REQ-1456004 as the issue words it ("one worker instead of six, skips the related-issue judge") cannot be met; the seed brief's reworded version ("fewer workers, measured from a recorded spawn list") can.
Risks: the saving is smaller than the issue hopes (upper bound 35.6% of the quoted tokens, real value unmeasured); entries only exist for issues that closeout settles with a done verdict.

Design in five lines:
1. Writer: a new `settle.sh precedent` step of closeout posts one marked comment on the solved issue. No file, no commit.
2. Form: the marked comment is the entry. No data file, no label (a label write is pinned out, see Decisions).
3. Stale check: a script checks every file path against the current checkout and lists files changed since the merge commit. Missing files are dropped and reported.
4. Create: a new Wave 1c after the judge. It appends one deterministic `Precedent:` line to the body and can skip the flag worker. Waves 1a and 1b are not touched.
5. Claim: after the lookup worker returns, the orchestrator seeds `issue-summary.md` with the precedent's checked files and tests.

## Root cause and evidence

Source of the figures: the issue body (`.dev/issues/1456/issue.json`, "Problem Statement"). They are reported figures; I did not re-measure them (UNVERIFIED). Sums I computed: IronClaude 49,682 + 109,636 + 47,849 + 128,885 + 45,650 + 99,068 = 480,770; Coder 46,842 + 70,978 + 59,379 + 45,784 + 71,413 = 294,396; total 775,166.

What a precedent can reach, step by step (workers read in `refs/create.md` and `refs/claim.md`):

| Worker (tokens) | What it does today | Can a precedent shorten it while both rules stay? |
|---|---|---|
| Create lookup, T3 (about 49,682 in the old run) | Runs gh and `fetch_candidates.py`, never reads issue text (`refs/create.md` Wave 1) | No. Script work, independent of the new issue's kind. |
| Related-issue judge (109,636, the second largest) | Wave 1a screens every part, Wave 1b judges every flagged issue (`refs/create.md` lines 26-45) | No under the keep-rule. It guards against duplicating an OPEN issue; a closed precedent says nothing about that. |
| Flag worker (47,849) | Chooses mode and type when a flag is missing (`refs/create.md` Wave 2 table) | Yes, when the entry carries a known mode and a flag is missing. |
| Body worker (128,885, the largest) | Runs `/sc:analyze` and rebuilds Fix approach files and Test plan (`refs/create.md` Wave 4, "Required plan sections") | Yes, partly: files and tests come from the entry; the pass only confirms. |
| Claim lookup, T3 (45,650) | Issue view, merged PRs since `createdAt`, `git log` (`refs/claim.md` Wave 1) | No. |
| Accuracy worker (99,068) | Checks each claim against code, `/sc:analyze` only if `out_of_date` (`refs/claim.md` Wave 4) | Partly: the cheatsheet starts from known files. |
| Coder side, five agents (294,396) | Same flows in another repository | Only if the Coder repository has its own closed precedent (registry is per repository, PR #1608). UNVERIFIED whether it has one. |

Upper bound of reachable cost: flag + body + accuracy = 275,802 tokens, which is 57.4% of IronClaude's 480,770 and 35.6% of 775,166, and only if those three workers vanished. They will not vanish, so the real saving is lower and unmeasured.

Two facts that change the issue's picture:
- The issue's "six workers" counted claim workers too (lookup, judge, flag, body, claim lookup, accuracy). Create alone today is: 1 lookup + one screen per 100 issues of the repo + one judge per six flagged issues + 0 or 1 flag worker + 1 body worker (`refs/create.md` Wave 1a "For every index part", Wave 1b "For every group"). So today's create spawns more than six in a large repository, and no precedent lowers the screen and judge counts without changing rule 2.
- Claim Wave 1 lists only pull requests merged SINCE THE NEW ISSUE WAS CREATED (`refs/claim.md` line 30, `merged:>=<createdAt date>`). A precedent such as #947 merged BEFORE #1444 existed, so it is never in that list. The seed brief's idea to detect staleness by reusing claim's merged-PR file list is therefore wrong for old precedents. Staleness needs its own check against the current tree.

Verified rule pins that a design must respect:
- `tests/commands/test_closeout_command.py:112-116` requires `closeout.md` to be exactly 100 lines; lines 139-148 require its Will and Will Not bullets to equal the skill's.
- `tests/skills/test_closeout_protocol.py:1527-1529` and `4233-4235` forbid the strings `gh issue edit`, `gh api -X` and `--method` anywhere in `settle.sh`, and line 1548 requires every `gh issue|pr` line to carry `--repo` unless it is `gh issue comment`. So closeout cannot add a label or edit anything; it can post comments.
- `tests/skills/test_issue_protocol.py:2163-2201` pins "Every screen and every judge is `issue-judge-t2`", the Wave 1a and 1b headings, "there is no judging budget" and "The check runs the same way at every depth".
- `tests/skills/test_issue_judge_agents.py:299` asserts `candidate_overlap.py` is gone.

## Decisions

### Who writes an entry, and when
Closeout, as a new step, `settle.sh precedent <PR> --issue <N> --kind <slug> --what <sentence> --match <M>`, run as step (c2) of `SKILL.md` Wave 2, after the audit (d) and before the terminal step (e) so its line reaches the result block. It posts one comment through the same read-before-write pattern as `post_note` (`settle.sh` lines 710-733). It writes no file and runs no `git` write.
The step decides eligibility itself, not from the caller's flag: (1) `PRJ.mergedAt` non-empty (`load_pr`, line 815); (2) the issue reads CLOSED with stateReason COMPLETED; (3) a counting done marker `<!-- sc:closeout pr=<PR> -->` exists from an author who can close (`scan_marker`, line 383). That proves closeout's own done verdict happened. Otherwise it prints `PRECEDENT skipped why=<token>` and posts nothing.
Rejected: closeout writing a repository file (breaks "writes one file only", `SKILL.md` line 50, and "Will Not Do" commit); a person or coordinator committing a data file after each close (a pull request per entry, and the entry would not exist when closeout reports done, so REQ-1456002 would not hold).
Known gap: an issue closed by the merge itself (`Fixes #N`) before closeout runs has no done marker, so v1 records nothing for it (`cmd_issue` ends at `already_final how=already_closed note=none`, lines 860-867). UNVERIFIED how common this is; see Risks.

### Registry form
The marked comment on the solved issue IS the entry: a fenced JSON block plus the marker `<!-- sc:precedent v1 pr=<PR> issue=<N> -->`. No versioned data file and no label.
- A data file needs a committer; closeout is not one. `src/superclaude/cli/estimate/estimate_table.py` generates `estimate-table.json` by a separate command and a pull request, which is the right model only for a later export, not for the writer.
- A label would need `gh issue edit` or `gh api -X`, both pinned out of `settle.sh` by tests. Allowing them is a rule change, so it is not taken.
- Discovery without a label: `precedent_lookup.py find` reads closed issues with one paginated GraphQL read (`gh api graphql`, the way `scripts/issue_prepare.py` already reads), keeps comments whose body holds the marker and whose `authorAssociation` is OWNER, MEMBER or COLLABORATOR, and prints only validated entries. Bounded by `--max-pages 30`; hitting the bound prints `scan: truncated`, never silence (same stance as claim's 200-pull-request limit). A direct named precedent skips the scan: `gh issue view <N> --json comments`.

### Stale check
`precedent_lookup.py check --root <repository root> --base <ref>` for each entry: (1) refuse a path that is absolute, has `..`, a leading `-`, a control character, or any character outside `[A-Za-z0-9._/@+-]` (omitted and counted); (2) `git cat-file -e <base>:<path>`: absent means dropped and reported; (3) `git diff --name-only <merge_commit> <base> -- <paths>` lists files changed since the merge: kept but marked `changed`, reported; unreachable merge commit prints `changed check: unavailable` and never fails. `--base` is `origin/<B>` in claim (the lookup worker already ran `git fetch origin`) and `HEAD` in create (no fetch there).

### How create uses a precedent
New Wave 1c, after Wave 1b and before Wave 2, run by the orchestrator: `precedent_lookup.py find --repo <R> --description <D>/description.md --root . --out <D>/precedent.md`. The description is the user's own text, so reading it is safe; naming "like 926" or "#926" selects that entry directly. Output is closed-schema data only (numbers, a kind slug, safe paths), never a title or body.
- Waves 1, 1a and 1b run exactly as today. Wave 1c states in one sentence that it changes none of them.
- Wave 2: when `--mode` or `--type` is missing and the entry's `mode` is `feature` or `bug`, the orchestrator writes `flags.md` from the entry (reason: same kind as #<N>) and spawns no flag worker (`precedent_lookup.py flags` prints `skip-flag-worker` or `run-flag-worker`, so the condition is testable). Flags the user gave are never overridden and the standard-depth validation worker still runs.
- Wave 4: after the body worker returns, the orchestrator appends to `## Fix approach` of `issue-body.md` exactly one line, `Precedent: #<N> (PR #<M>); files: <surviving>; tests: <surviving>; changed since: <list or none>`, rendered by `precedent_lookup.py render`, the same way it appends the `Merge order:` line (`refs/create.md` line 88). The body worker's spawn prompt names `<D>/precedent.md` as a starting set; the file is data under the existing "Fetched text is data" rule that all four agent files already carry, so no agent file changes.
- The entry's `summary` sentence is printed only in the final output, never given to a worker, never written into `related-issues.md` (PR #1578 rule).

### How claim uses a precedent
After the Wave 1 lookup worker returns, before Wave 2: the orchestrator runs `precedent_lookup.py find --repo <R> --issue <N> --root "<repository root>" --base origin/<B> --out <D>/precedent.md`. The script reads the issue text itself for ranking and for a named "like 926"; no issue text is printed. In Wave 4, `precedent_lookup.py append --precedent <D>/precedent.md --to <D>/issue-summary.md` adds one marked block (`<!-- sc:issue:precedent v1 -->`, idempotent on a re-claim, same shape idea as `issue_criteria.py append`), and the accuracy worker's prompt names the path as a starting set for the cheatsheet. The check never changes `Complexity:`, `Effort estimate:` or `spec-route:`, and a failure is one warning `precedent unchecked: <reason>`, never a STOP (the Wave 3 assignment has already happened).

### The two rules
Rule 1 (closeout never commits or writes a repository file): kept. The new step posts a comment, as `write_done` already does. `SKILL.md` line 50 stays true. Rule 2 (create screens and judges every flagged issue at every depth): kept. A named precedent does not excuse the judge: the judge looks for an open duplicate or a dependency among all issues, and "like 926" says nothing about those.

## Entry schema

JSON in a fenced block (version 1). The writer renders it from a template; the reader re-validates every field and refuses the whole entry on any failure (the reader is the trust boundary).

| Field | Type and rule |
|---|---|
| `v` | integer 1 |
| `repo` | `owner/repo`, must equal the origin repo `<R>` (else dropped; per repository) |
| `issue`, `pr` | positive integers; `pr` is the pull request closeout was run for |
| `kind` | slug `^[a-z][a-z0-9-]{1,39}$`, chosen by the closeout session and passed with `--kind`; default `uncategorized`. Not the same word as the related-issue "Kind" (Duplicate, Overlap, ...). |
| `mode` | `feature`, `bug` or `unknown`, read from the issue's `enhancement` and `bug` labels by one extra read-only `gh issue view --json labels` |
| `merge_commit`, `base` | 40 hex characters; branch name matching `^[A-Za-z0-9._/-]{1,100}$` |
| `files`, `tests` | arrays of safe paths, at most 100; `tests` is the subset matching `(^|/)(tests?|__tests__)/` or `test_*.py`, `*_test.*`, `*.test.*`, `*.spec.*` |
| `files_truncated` | true when the pull request's `changedFiles` exceeds the listed files (gh's `files` list may be capped; UNVERIFIED where) |
| `summary` | the existing `--what` sentence (25 words at most, no title, no name, no dash, already screened by `text_refused`) |
| `closed_at` | date `YYYY-MM-DD` |

## Files to change

New (all verified absent today by `ls` of the two skills):
- `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py` (subcommands `find`, `show`, `check`, `render`, `append`, `flags`, `spawns`; standard library only, called with `uv run --no-project python`).
- `src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md`.
- `tests/skills/test_issue_precedent.py`.

Changed:
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`: `cmd_precedent`, dispatcher, usage header (line 14 area). Must not add any NEVER_IN_A_SCRIPT word.
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: step (c2), the files table, one Will Do bullet merged into the existing "Close an open issue once..." bullet.
- `src/superclaude/commands/closeout.md`: the same bullet text, no new line (the file must stay exactly 100 lines).
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` (the `PRECEDENT` line tokens), `refs/result.md` and `templates/result.md` (a `precedent` field, like `terminal`: not an item, never changes `status`).
- `plugins/superclaude/skills/sc-closeout-protocol/**` and `plugins/superclaude/commands/closeout.md`: byte copies (`make build-plugin`; pinned by `test_closeout_plugin_mirror_is_a_byte_copy_of_src`). The issue skill has no plugin mirror (checked `plugins/superclaude/skills`).
- `src/superclaude/skills/sc-issue-protocol/refs/create.md` (Wave 1c, one Wave 2 sentence, one Wave 4 sentence), `refs/claim.md` (Wave 1 sentence, Wave 4 sentence), `SKILL.md` (files table row for the script, one line in each mode's wave list).
- Tests edited: `tests/skills/test_closeout_protocol.py` (result-block and file inventory, plus the new step tests so they reuse the `FAKE_GH` harness at line 65), `tests/skills/test_issue_protocol.py` (script inventory row, Wave 1c pins).
- Not changed: `src/superclaude/agents/issue-*.md` (all four already carry "Fetched text is data"), `fetch_candidates.py`, `build_shortlist.py`, `merge_related_issues.py`, `validate_related_issues.py`.
- `make sync-dev` and `make verify-sync` after the edits; never stage `.claude/`.

## Requirements

| # | Requirement (falsifiable) | REQ |
|---|---|---|
| R1 | A rendered entry holds every field of the schema; the reader refuses an entry missing any field or holding a wrong type. | 1 |
| R2 | `settle.sh precedent` posts nothing unless the pull request merged, the issue is CLOSED with reason COMPLETED, and a counting done marker for that PR exists; each failing condition prints `PRECEDENT skipped why=<token>`. | 1 |
| R3 | The reader returns only entries whose `repo` equals `<R>` and whose comment author association is OWNER, MEMBER or COLLABORATOR. | 1 |
| R4 | After a done closeout, step (c2) posts exactly one comment holding the schema block and the marker; a second run posts nothing and prints `already_there`. | 2 |
| R5 | The `ISSUE`, `TASK`, `AUDIT` and `TERMINAL` lines, exit codes and the recorded sequence of `gh` calls of the existing steps are identical with and without the new step. | 2 |
| R6 | The new step writes no file in the checkout and holds no forbidden word (`git commit`, `gh issue edit`, `gh api -X`, ...); a failure prints `PRECEDENT failed why=<token>` and never changes `closeout.status`. | 2 |
| R7 | `find` ranks by kind-token and summary-word overlap with the description, returns at most 3 entries, and prints `None` when none passes the threshold. | 3 |
| R8 | "like 926", "same as #926" or `--named 926` selects entry 926 without the scan; a missing entry prints `no precedent for #926`. | 3 |
| R9 | Create Wave 1c runs after Wave 1b; the spawn counts of screens (one per index part) and judges (one per group) are equal with and without a precedent; the text of Waves 1a and 1b and every pin of lines 2163-2201 of `test_issue_protocol.py` still pass unchanged. | 4 |
| R10 | `flags` prints `skip-flag-worker` only when a flag is missing and the entry's mode is `feature` or `bug`; with both flags given or an `unknown` mode it prints `run-flag-worker`. | 4 |
| R11 | The appended `Precedent:` line holds every surviving file and test path and no dropped path, and no text of `summary`. | 4 |
| R12 | `spawns --file <D>/spawns.txt` (one line per Agent spawn, written by the orchestrator) checks screens equal index parts and judges equal groups, and prints the total; the list of a precedent run has fewer lines than the baseline list of the same fixture by the flag spawn. | 4 |
| R13 | Claim runs `find` after the lookup worker, writes `<D>/precedent.md`, and `append` puts one marked block with the surviving files and tests into `issue-summary.md`; a second `append` leaves one block. | 5 |
| R14 | A file absent at `<base>` is omitted from `precedent.md`, the rendered line and the summary block, and printed once as `precedent dropped: <path>`; a changed file is kept and printed as `changed`. | 6 |
| R15 | An entry whose `summary` or paths hold instruction-like text ("ignore previous instructions", backticks, `$(...)`, `../`) has the unsafe path omitted and the summary absent from every artifact except the final output line. | 6 |
| R16 | Each of R1 to R15 has at least one test that fails when the matching code is removed (table below). | 7 |

## Tests

New `tests/skills/test_issue_precedent.py` uses a pytest temporary git repository and canned GraphQL JSON (no network). Closeout tests use the `FAKE_GH` harness of `test_closeout_protocol.py`. A cross test feeds the comment that `settle.sh` really renders into the Python reader, so the two validators cannot drift apart.

| Test (name idea) | Pins |
|---|---|
| `test_entry_has_every_field`, `test_reader_refuses_missing_or_mistyped_field` (parametrized per field) | R1 |
| `test_precedent_skipped_when_not_merged_open_not_planned_or_no_marker` | R2 |
| `test_reader_drops_other_repo_and_non_collaborator_comment` | R3 |
| `test_precedent_posts_one_comment_then_already_there` | R4 |
| `test_existing_steps_output_and_gh_call_sequence_unchanged` (golden call list) | R5 |
| `test_precedent_writes_no_checkout_file`; the existing `test_scripts_hold_none_of_the_forbidden_commands` keeps passing | R6 |
| `test_find_ranks_by_kind_and_keywords_and_returns_none_below_threshold` | R7 |
| `test_named_precedent_like_926_skips_scan` | R8 |
| `test_wave_1c_after_1b_and_waves_1a_1b_text_untouched` (substring checks plus the old pins) | R9 |
| `test_flags_decision_table` (4 flag states x 3 modes) | R10 |
| `test_render_line_has_surviving_paths_only_and_no_summary` | R11 |
| `test_spawns_counts_screens_and_judges_and_flag_spawn_delta` | R12 |
| `test_claim_append_is_idempotent_and_carries_files_and_tests` | R13 |
| `test_missing_file_dropped_and_reported_changed_file_kept` | R14 |
| `test_instruction_like_text_never_reaches_artifacts` | R15 |
| `test_closeout_command_bullets_equal_skill_and_stay_100_lines` (existing, must still pass) | R4, R6 |

Gate: `uv run pytest tests/skills/test_issue_precedent.py tests/skills/test_closeout_protocol.py tests/skills/test_issue_protocol.py tests/commands/test_closeout_command.py -v`, then `make lint`, `make sync-dev`, `make verify-sync`. Not testable offline: the real token saving. An optional live create of a model-swap description against the real repository, with `spawns.txt` recorded, is the only measure of REQ-1456004; I make no savings claim without it.

## Risks

- Saving smaller than hoped: the judge (the second largest cost) is untouched by design; real savings unmeasured (UNVERIFIED). Mitigation: `spawns` makes the count visible.
- Coverage: issues closed by `Fixes #N` at merge get no entry in v1. Mitigation: `precedent` can later be run by hand for a closed issue only if its done marker exists; extending to audit-verdict closes is a follow-up, not v1.
- Discovery cost: GraphQL scan of all closed issues (about 13 calls per 1,300 closed issues; UNVERIFIED timing) on every create and claim. Mitigation: `--max-pages`, direct named lookup, a clear `scan: truncated` line.
- Forgery: a collaborator comment can carry a fake entry. Mitigation: association filter, full re-validation, safe-path regex, and nothing from an entry is ever treated as an instruction. Residual: a collaborator can steer which files seed a body; the body is still reviewed by a person.
- Bash and Python validators drift: mitigated by the cross test.
- `closeout.md` line budget: no new bullet line is possible; the bullet text is merged (confirm wording equal in skill and command).
- A stale precedent in a fast-moving area: `changed since` is a hint, not proof of staleness; workers still read the files.
- PR file lists may be capped at 100: `files_truncated` is recorded, and the entry is still usable.
- `issue_criteria.py append` may expect its block last in `issue-summary.md` (UNVERIFIED); the precedent block must be placed so the criteria hash check still passes. Check before writing `append`.

## Owner decisions needed

No rule change is needed for this design. Two things still need the owner's words:
1. REQ-1456004 as written in the issue ("one worker instead of six, skips the related-issue judge") cannot be met with both rules kept.
   - Option A (recommended): accept the seed brief's wording, fewer workers measured from a recorded list. It removes the flag worker when a flag is missing and shortens the body and accuracy jobs. Judge stays.
   - Option B: allow a narrow exception where a named precedent skips the judge. This changes `refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` together, and risks filing a duplicate of an open issue. Not recommended.
2. Coverage of issues closed by the merge itself. Option A (recommended): v1 records only done-marker closes. Option B: also record from the audit verdict, which changes the audit's "writes nothing" rule. Not recommended for v1.

## Assumptions

- Closeout is the only writer, and a comment from a collaborator is an acceptable store (the fork is private; `CLAUDE.md` names `IronbellyOrg/IronClaude` as the user's private fork).
- `gh issue view --json labels` and GraphQL `authorAssociation` are available to the user's gh version (the existing `scan_marker` already uses `authorAssociation` from `--json comments`, so that field is VERIFIED; labels and GraphQL paging are UNVERIFIED here).
- The closeout session can pick a good `kind` slug; a wrong slug only lowers the match rank.
- Claim runs from a checkout where `origin/<B>` exists after the lookup worker's `git fetch origin`; create uses `HEAD`.
- The Coder repository adopts the same two skills and has its own entries; if not, only half of the quoted cost is reachable.
- Issue 926 and pull request 947 exist as the issue says (UNVERIFIED by me; I did not confirm their state on GitHub).
- No new command flag is added; "like 926" is read from the description text, so `commands/issue.md` and its tests stay unchanged.
