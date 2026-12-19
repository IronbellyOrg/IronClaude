# Reviewer 2 brief (persona: qa; model class: opus)

## T1 card excerpt


Deterministic map (`artifacts/coverage-matrix.md`): parsed rows 0 (the spec uses `D1`, `E1`, `T1`, `B1` and `C-1` labels, none of which `ID_REGEX` matches), inferred rows 48, union coverage 0.75, `S_dev_density` 0.25, `coverage_degraded: parsed-sparse`.

Manual reading of the 12 rows the matcher left unmapped: all 12 are covered, the matcher missed them because the quote's words are spread over tasks. D5 (golden tests): Tasks 1, 6. C-1 (rename and block list): Task 7. C-2 (loader pattern): Task 1. C-3 (T14 location): Task 6. C-4 (test names): Tasks 1 and 6. T2: Tasks 1, 3. T7: Task 1. T9, T12: Task 6. B3: Tasks 2, 3, 5. B4: Task 4. B5: Tasks 6 to 9. Effective coverage after reading: 48 of 48.

Not in the plan on purpose (the spec defers them): the closeout audit, the `worker_done` gate field, the level-none brief change, filing the audit issue (ruling R4, coordinator's job).

Acceptance check of the plan itself: every task has `Acceptance criteria:` with observable bullets; dependency lines name lower task numbers; the gate (schema, contiguous numbers, no checkbox or numbered lines) passed.



Fix F1, F2 and F3 in the acceptance wording before execution (name which new tests fail at each step, and let Task 1 record the baseline as it is). Add a one-line fallback to Task 10 for a blocked `make sync-dev`. Nothing else blocks execution.

Self-reported confidence: 0.82.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T06:40:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-790 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-790

### .dev/tasks/to-do/TASK-WF-design-20261201-063935/source.md:1-255

`````text
# Design: issue 790 (C9), handoff prompt template rules

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/790 (item C9 of coordinator issue 716)
- Command: `/sc:design .dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` with input `.dev/issues/790/issue-summary.md`, as type architecture, format spec
- Date: 2026-12-01. Status: design only. This stage writes no code, makes no commit and opens no pull request.
- Requirements source (normative for every sentence of prompt text): `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` (called "the spec" below; its sections are cited as spec 5.2a and so on). This design adds no wording of its own; it fixes interfaces, edit places, order of work and checks.
- Grounding: index_state: fresh, checked_at 2026-12-01T06:21:43Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-790. Code-graph tools used: codegraph_status, codegraph_search, codegraph_callers, codegraph_impact. Degraded tokens: none. A `file:line` was read from the file in this run unless the text says "not re-read" (those come from the spec and stay UNVERIFIED here).

## 1. What this design builds, and what it waits for

C9 adds rules to the prompt a launched agent reads: a no-secrets sentence, a regression-gate step, and a `Fixes` or `Refs` sentence for the pull request body. Optionally (ruling R2) it adds a validated "round block" for hand-back rounds. All of it goes into one existing carrier, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, rendered by `scripts/orca_worktree.py`. No new template file, no nine-section text, no change to the level-none brief.

| ID | Deliverable | Where | Needs ruling |
|---|---|---|---|
| D1 | `Secrets:` line in the `common` block; `submit` block rewritten to six steps (gate, Fixes/Refs, commit, push with no force, pr-submit) | `launch-prompt.md` | no |
| D2 | `Secrets:` line in the contract's brief template, equal to D1 | `src/superclaude/core/WORKER-CONTRACT.md` after line 348 | no |
| D3 | One skill sentence: no script checks the Fixes/Refs choice | `src/superclaude/skills/sc-issue-protocol/SKILL.md` (Wave 8 paragraph, line 92) | no |
| D4 | Round block, `render_prompt` round arguments, `--round` and `--prior-pr` flags | `launch-prompt.md`, `orca_worktree.py` | R2 (blocking) |
| D5 | Golden tests (new file) and edits to three existing test files | `tests/skills/`, see section 6 | no |
| D6 | Sync of the `.claude/` copies (never staged) | `make sync-dev`, `make verify-sync` | no |

Waits for others, designed as seams only: the `worker_done` gate field (#792), a gate for the level-none brief (#733), the hand-back loop, re-approval and the round cap (#799), the closeout `closed_by_fixes` audit (new issue, ruling R4), wiring `brief.build` to a coordinator verb (ruling R3).

Two rulings are blocking and have no default: R2 (does the round renderer ship in C9) and R7 (accept the scope cut recorded in `.dev/issuecleanup/b/3/790/findings.md`). Nothing below is built on a guess for them. Plan A is the design with R2 yes, Plan B the design with R2 no; section 5 marks which edits belong to which.

## 2. Corrections to the spec found while checking it against the code

Apply these when the spec is used; they change no decision.

| # | Spec statement | What the code says | Effect on the design |
|---|---|---|---|
| C-1 | Spec 8, guard 1: the test says "ten blocks" and the count becomes eleven | `LAUNCH_BLOCKS` lists 13 names today (`tests/skills/test_issue_protocol.py:295-309`); the test `test_st8_launch_prompt_has_exactly_the_ten_blocks` compares that list with the template's blocks in file order and checks the count (`:312-314`). The name is already stale. | Plan A makes it 14 entries. The new name goes in the list at the file position of the block, between `full` and `submit`. Renaming the test is optional; grep for the old name first (UNVERIFIED that nothing else cites it). |
| C-2 | Spec 8: prompt tests drive the script's `prompt` subcommand "as the `render` helper does" | That helper lives in `tests/skills/test_issue_orca_worktree.py:1125-1140`, with its fixtures. `tests/skills/test_issue_protocol.py:317-334` shows a loader pattern that needs no helper import: `_orca_module(name)` plus `render_prompt(...)`, and `module.main([...])` for flag errors (`:391-396`). | The new file uses that loader pattern (a 12-line copy) and calls `render_prompt` directly, with `main` only for flag refusals. Whether `tests/skills/` is importable as a package is UNVERIFIED, so no cross-file import is designed. |
| C-3 | Spec 8, T14: fixture "copy from `test_issue_orca_worktree.py` helpers (UNVERIFIED which)" | The kept-prompt scene already exists: `test_pr425_round2_prompt_of_a_live_launch_is_kept` (`:2494-2503`) uses `launch_scene`, `run_launch` and `run_prompt` (`:2487-2491`) with the fixtures `fake_orca`, `git_repo`, `issue_dir`. | T14 goes into `test_issue_orca_worktree.py` right after that test. Verified, no longer UNVERIFIED. |
| C-4 | none (naming) | Existing tests named `test_pr425_round2_*` and `_round3_*` are review rounds of an earlier pull request (425), not hand-back rounds. | New tests carry `c9` and the words "handback round" in their names so a reader does not mix the two. |

Checked and found correct: the five contract prefixes compared by `tests/issue_pipeline/test_brief.py:252-276`; the contract template block at `WORKER-CONTRACT.md:341-350` with `Outward actions:` at line 348; the three keys in `tests/skills/test_worker_contract.py:3465-3496` (step 1, step 2 commit, worktree line, step 3 push); `test_pr4` rendering only `full` and `worktree` without a round (`test_issue_orca_worktree.py:1182-1193`); `cmd_prompt` turning a `ValueError` into `{"status": "failed"}` (`orca_worktree.py:912-913`); `render_prompt` having exactly one caller, `cmd_prompt` (`:908`), which `build_parser` registers (`:2016`).

## 3. Architecture

### 3.1 Components and who owns what

```text
  /sc:issue --claim ... --pipeline full --submit        (person or coordinator session)
        |
        |  orca_worktree.py prompt --template launch-prompt.md --level full --submit
        |                          [--stage S] [--round R --prior-pr P ...]  (Plan A)
        v
  cmd_prompt (orca_worktree.py:892)  -- keeps an existing prompt of a live launch (:893-905)
        |
        v
  render_prompt (:853)  -- joins blocks in a fixed order, replaces <N> and <R>
        |                  blocks come from launch-prompt.md, split by BLOCK_MARKER (:841)
        v
  .dev/issues/<N>/launch-prompt.md   (round 1)        launch-prompt-round-<R>.md   (round 2 or more, Plan A)
        |
        v
  launched agent reads it, runs the steps; submit block = the only text that touches the PR body
        |
        v
  result.md (3 lines)  -->  coordinator `complete` verb  -->  closeout after merge (reads Fixes/Refs as data)

  Separate, unchanged by C9:  level-none brief  worker-brief.txt + brief.build  (no production caller, Outward actions: none)
  Pinned together by tests:   prompt `Secrets:` line  ==  WORKER-CONTRACT.md section 5 `Secrets:` line
```

Boundary rule: a rule lives in the text the agent reads at the moment it acts. The PR body is written only in the `submit` block, so the Fixes/Refs rule and the gate live there. The secrets rule applies to every run, so it lives in `common`.

### 3.2 Rendering flow

1. `cmd_prompt` returns `kept` when `--source` is given, the record has a `launch` entry, the path is guarded and the `--out` file already exists (`orca_worktree.py:893-905`). Otherwise it reads the template and calls `render_prompt` (`:906-910`).
2. `render_prompt` splits the template at block markers (`:877-878`), picks `["common", level]`, then `submit` when asked, then the stage block, then `result` (`:882-884`), refuses a missing block (`:885-887`), joins the stripped blocks with a blank line and replaces `<N>` and `<R>` (`:888-889`).
3. Plan A adds one more optional block, `round`, picked when `round_no >= 2`, placed after the level block and before `submit` (spec 4, pinned order). Round 1 and "no `--round`" render byte for byte as today.
4. A round-2 prompt is written to a different `--out` file than round 1. That is how it gets past the `kept` rule: the check is on the `--out` file (`:903`), not on the record. Passing the same `--out` again returns `kept`, which is the right answer for "this round's prompt already exists". No change to `cmd_prompt`'s keep logic (spec 6, INV-001).

### 3.3 The `submit` block as a sequence

The six steps are normative text in spec 5.2 (step 1 byte-identical to today's step 1).

```text
1 check no PR open or merged for this branch --exists--> stop and report (no commit, no push)
2 run the repository's regression gate --check fails--> no commit; result outcome failed
                                      --no gate named, or cannot run--> no commit; outcome blocked
3 name the issue on one body line: Fixes <R>#<N> only when every acceptance criterion is delivered
  once this PR merges (with earlier PRs); otherwise, and when unsure, Refs <R>#<N>
4 commit (conventional message; nine closing words banned for this issue)
5 push the feature branch; never master or main; never --force or --force-with-lease
6 /sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."   (never merge)
```

Every failure ends at the existing `result` block, which already allows `failed` and `blocked` (`launch-prompt.md:77`), so the result file gets no new line. Round 2 or more, Plan A: the `round` block carries one sentence that overrides step 1 for the earlier pull requests it lists, so a merged round-1 pull request does not stop the agent (spec 6, INV-002).

### 3.4 What a test can and cannot show

A text test proves a sentence is in the rendered prompt, in order, byte for byte. It does not prove an agent obeys it, that "every acceptance criterion" was judged correctly, or that GitHub will not close the issue. The design therefore states the limit in three places: the sentence itself ("no script checks your choice"), the skill sentence (D3), and the pull request body of the C9 change. See section 9.

## 4. Interfaces

No implementation code is given. These are the contracts the implementation must meet.

### 4.1 Template (`launch-prompt.md`)

| Block | Change | Rule |
|---|---|---|
| header comment (lines 1-11) | update the text that lists the blocks that `prompt` keeps | add `round` (Plan A) |
| `common` (13-24) | add one `Secrets:` line after the paragraph at line 22 | text = spec 5.1; no `git commit`, `git push`, `/sc:pr-submit`, `--monitor` token in it (`test_st8` `:415-416` and `test_pr4` `:1188`, `:1193`) |
| `round` (new, Plan A, file position between `full` and `submit`) | new block | text = spec 6; the only block that holds `<ROUND>` and `<PRS>`; must not hold any PR token |
| `submit` (36-42) | rewrite steps 1-4 as six steps | text = spec 5.2 and 5.2a; step 1 unchanged; no `--fix`, `gh api`, `gh issue`, `gh label`, `gh project`, `issue-pipeline` (`test_r23` `:356-359`) |
| others | none | the literal `<K>` at line 27 (worktree block) is untouched, which is why the round slots are `<ROUND>` and `<PRS>` |

### 4.2 Renderer (Plan A only)

`render_prompt(template, level, submit, number, repo, stage=None)` at `orca_worktree.py:853-860` gains two keyword arguments with defaults that keep every existing call identical:

| Argument | Type and default | Meaning |
|---|---|---|
| `round_no` | `int`, `1` | round index; 1 is the first attempt, 2 is hand-back 1 (spec 6, INV-008) |
| `prior_prs` | `tuple[int, ...]`, `()` | pull request numbers of earlier rounds, kept in the order given |

Validation inside `render_prompt`, raising `ValueError` with a fixed detail (never the input), which `cmd_prompt` already reports as `{"status": "failed", "detail": ...}` (`:912-913`):

| Rule | Detail |
|---|---|
| `round_no` is an `int`, not `bool`, at least 1; no upper bound, no cap constant | `bad round` |
| `round_no == 1` needs `prior_prs == ()`; `round_no >= 2` needs at least one | `bad prior pull requests` |
| each prior PR is an `int`, not `bool`, at least 1; no repeats | `bad prior pull requests` |

Block selection: `wanted` becomes `["common", level] + (["round"] if round_no >= 2 else []) + (["submit"] if submit else []) + stage_block + ["result"]`. `<ROUND>` and `<PRS>` are replaced only inside the `round` block body, before the join, as `#21, #15` style text built from the validated integers. The final replacement of `<N>` and `<R>` (`:889`) stays as it is. The block list check (`:885-887`) then also covers `round`.

### 4.3 Command line (Plan A only)

| Subcommand | Change |
|---|---|
| `prompt` (`:2007-2016`) | add `--round` (type `issue_number`, default 1) and a repeatable `--prior-pr` (type `issue_number`, `append`; no value means `()`). `issue_number` (`:1973-1976`) already refuses zero, negative, non-digit text and empty text with exit 2. |
| `launch` (`:2017-2022`) | no change: no production path renders round 2 or more until #799 adds it |
| `main` (`:2034-2039`) | no change: the `--submit` needs `--level full` check stays |

Round 2 prompts are written by the caller to `.dev/issues/<N>/launch-prompt-round-<ROUND>.md`. What the launch side does with that file is #799's decision: `cmd_launch` still refuses with `already_launched` while the launch entry exists (`:1841-1857`), `stale_prompt` compares only `launch-prompt.md` (`:1796-1823`) and the launch text names only that file (`:1912`). These three line ranges are as the spec cites them; this run did not re-read them, so they stay UNVERIFIED here.

### 4.4 Contract and skill text

| File | Change | Rule |
|---|---|---|
| `WORKER-CONTRACT.md` section 5 template (341-350) | add the `Secrets:` line after `Outward actions:` (line 348), before the `Command:` line | the line is byte-equal to the prompt's line (T6). `test_brief.py:252-276` compares five prefixes only; `test_worker_contract.py:484-490` and `:900-914` check only the heading, the `Command:` line and that the guard line precedes it. The new line has no code span and no angle bracket. |
| `sc-issue-protocol/SKILL.md` line 92 | one sentence (spec 5.3) | tested by T17 |

## 5. Edit map

Source of truth is `src/superclaude/`; `.claude/` copies come only from `make sync-dev` and are never staged (project rule). "A" marks edits that exist only under Plan A.

| # | File | Edit | Today | Test or check that must move with it |
|---|---|---|---|---|
| E1 | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` | `Secrets:` line in `common` | lines 13-24, paragraph at 22 | T6; `test_st8` `:415-416` must still pass |
| E2 | same | `submit` block as six steps | lines 36-42 (steps 1 to 4) | T1, T2, T4, T5; keys in E8; `test_pr425` `:1247` stays green because step 1 is byte-identical; `test_st12` (`:432-436` per the spec, not re-read) is expected to as well |
| E3 | same | A: `round` block between `full` and `submit`; header comment | block `full` at 33-34 | E9; T8 to T16 |
| E4 | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` | A: `render_prompt` arguments, `wanted`, per-block replacement, docstring | 853-889 | T8 to T13, T15, T16; existing `render_prompt` callers keep working (one caller, `cmd_prompt`) |
| E5 | same | A: `--round`, `--prior-pr` on `prompt` | 2007-2016 | T10 |
| E6 | `src/superclaude/core/WORKER-CONTRACT.md` | `Secrets:` line in the section 5 template | 341-350 | T6 |
| E7 | `src/superclaude/skills/sc-issue-protocol/SKILL.md` | one sentence in the Wave 8 paragraph | line 92 | T17 |
| E8 | `tests/skills/test_worker_contract.py` | replace the two classification keys: the commit line (`:3473-3480`) becomes step 4 and the push line (`:3489-3496`) becomes step 5 with the force-push clause; keep the step 1 key (`:3465-3472`) and the worktree line key (`:3481-3488`) | keys at 3465-3496 | `test_every_write_verb_hit_is_classified`, `test_classification_table_has_no_stale_entries` (names and lines per spec 8.1, from the probe; not re-read here) |
| E9 | `tests/skills/test_issue_protocol.py` | A: add `"round"` to `LAUNCH_BLOCKS` between `"full"` and `"submit"`; optional rename of the test | list 295-309, test 312-314 | the test itself |
| E10 | `tests/skills/test_launch_prompt_handoff.py` (new) | T1 to T13, T15 to T18 | none | itself |
| E11 | `tests/skills/test_issue_orca_worktree.py` | A: T14 after the kept-prompt test | `:2494-2503` | itself |
| E12 | repo root | `make sync-dev`, `make verify-sync`, `make lint`, and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` with every hit justified | n/a | project rules |

Under Plan B (R2 no): drop E3, E4, E5, E9, E11 and tests T8 to T16; section 6 of the spec becomes the contract-only text and the round tests move to #799. E1, E2, E6, E7, E8, E10 (T1 to T7, T17, T18) stand alone.

Impact (code graph, then confirmed by reading): `render_prompt` reaches `cmd_prompt` and `build_parser` only (3 symbols, depth 2). Adding keyword arguments with defaults touches no other caller. The template change reaches every rendered prompt, which is what the pinned tests are for.

## 6. Test design

Tests write their expected strings independently of the template (spec 8), so weakening both the template and a test together is noticed. The new file loads the script with the `_orca_module` pattern (`test_issue_protocol.py:317-334`) and renders with fixed inputs `number 302`, `repo Acme/Widgets`.

| ID | Name (prefix `test_c9_`) | File | Asserts |
|---|---|---|---|
| T1 | `block_order_is_pinned` | new | anchors appear once, in the order in spec 8 T1 (Plan A includes the round anchor) |
| T2 | `fixes_refs_sentence_exact_and_before_the_commit` | new | spec 5.2a text after substitution, byte for byte; nine words present; between the gate step and the commit step |
| T3 | `no_issue_line_without_submit` | new | no "Name issue" and no `Fixes Acme` without `--submit` |
| T4 | `gate_step_fails_closed` | new | step 2 text, before the commit, no `--fix`, `gh api`, `gh issue` |
| T5 | `push_step_forbids_force` | new | step 5 clause |
| T6 | `secrets_line_in_every_prompt_equals_the_contract` | new | every level and stage: exactly one line starting `Secrets:`, equal to the contract's line |
| T7 | `result_block_still_three_lines` | new | `outcome`, `artifacts`, `pull_request` only |
| T8 | `handback_round_one_has_no_round_block` (A) | new | no `--round` and `--round 1` are byte-identical, no `<ROUND>` or `<PRS>` |
| T9 | `handback_round_two_carries_round_prs_path_and_override` (A) | new | round, `#15`, `.dev/issues/302/remaining.md`, override sentence once |
| T10 | `handback_bad_round_inputs_are_refused` (A) | new | round 0, negative, bool-like, shell fragment, float text, round 2 without a prior, round 1 with a prior, repeated prior, prior 0: exit 2 or `failed`, no file |
| T11 | `handback_prior_prs_keep_the_given_order` (A) | new | `#21, #15` |
| T12 | `handback_prompt_has_only_template_characters` (A) | new | seeded inputs; template characters, digits, repo characters, `#`, `,`, space only |
| T13 | `handback_prompt_has_no_pr_tokens_outside_submit` (A) | new | `PR_TOKENS` absent from a round-2 render without `--submit` |
| T14 | `handback_round_two_renders_past_a_kept_prompt` (A) | `test_issue_orca_worktree.py` | live record plus existing round-1 file: a new `--out` writes; the same `--out` returns `kept` |
| T15 | `step_one_is_unchanged_and_the_override_is_round_only` (A) | new | step 1 byte-identical in every submit render; override only at round 2 or more |
| T16 | `round_slots_occur_only_in_the_round_block` (A) | new | `<ROUND>` and `<PRS>` only inside `block:round`; `--level worktree --round 2` still holds the literal `Plan boundary: after step <K>` |
| T17 | `skill_states_no_script_checks_the_choice` | new | the E7 sentence is in the skill file |
| T18 | `brief_is_unchanged` | new | `brief.build(452, "plan")` holds no `Secrets:` |

Must pass unedited: `test_pr1` to `test_pr4` and the `test_pr425_*` tests that render prompts (`test_issue_orca_worktree.py:1143-1248`), `test_st12`, `test_r23_*`, `tests/issue_pipeline/test_brief.py` in full, and the closeout test that expects `how="already_closed"` (`tests/skills/test_closeout_protocol.py:1269-1279`, cited by the spec; not re-read here). That last test is the whole evidence for the closeout half of the issue: C9 changes no closeout code.

What breaks first if someone edits the template later: a changed step 1 text breaks E8 key, `test_pr425`, `test_st12`; a changed Fixes/Refs sentence breaks T2; a new line holding `git push`, `git commit` or `gh pr` breaks `test_every_write_verb_hit_is_classified` until it gets a key; a PR token in `common` or the round block breaks `test_st8` and T13.

Gaps no test closes (stated, not hidden): agent obedience, correct judgement of "every acceptance criterion", the squash-merge commit message and later body edits by a person, and which route opens pull requests in practice (spec 4, ruling R8).

## 7. Build order

Each step ends with a check that must pass before the next. Tests are run with `uv run pytest`. Sizes are relative (S, M); the issue's 24 hour estimate was made for the original, larger scope and is UNVERIFIED for this cut.

| Step | Work | Depends on | Check | Size |
|---|---|---|---|---|
| B1 | Baseline: run `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_closeout_protocol.py`; record the result | none | all green before any edit | S |
| B2 | Write T2 to T7, T17, T18 first and see them fail for the right reason (sentence absent) | B1 | each fails on the missing text, not on a loader error | S |
| B3 | E1, E2, E6, E7: the three sentences, the six-step `submit` block, the contract line, the skill sentence | B2 | T2 to T7, T17, T18 pass | S |
| B4 | E8: the two classification keys | B3 | `test_worker_contract.py` write-verb tests pass, both the unclassified one and the stale-entry one | S |
| B5 | Plan A only: E3, E4, E5, E9, E11 and T8 to T16 (tests first, then renderer and flags) | B4 | all of T8 to T16 pass; `test_pr1` to `test_pr4` and `test_st8` pass unedited | M |
| B6 | E12: `make sync-dev`, `make verify-sync`, `make lint`, the `src/superclaude` grep with each hit justified | B5 (or B4 for Plan B) | all clean; `git status` shows `.claude/` mirrors as ignored, nothing under `.claude/` staged | S |
| B7 | Full run of the five test files in B1 | B6 | green | S |
| B8 | The pull request body: closes nothing it does not finish (`Refs #790` unless the owner rules every criterion met), states the limits of section 9 and the release note that already-launched agents keep their old prompt | B7 | read by the owner; opened by a person with `/sc:pr-submit --monitor 3` | S |

A step that finds the code different from this design stops and reports; it does not improvise (project rule: finish what you start, no stubs).

## 8. Decisions for the owner

Answered in chat, never in a file. R2 and R7 blocked the build. The owner answered both yes in chat on 2026-12-01: R7 (accept the scope cut) is yes, R2 (ship the round renderer) is yes, so Plan A is the design to build. R1, R3, R4, R6, R8 to R11 are still open and keep the spec's defaults until the owner rules.

| ID | Question | Recommendation | If yes | If no |
|---|---|---|---|---|
| R7 | Accept the cut recorded in `.dev/issuecleanup/b/3/790/findings.md` (no nine-section text, no `worker_done` gate field, no audit in C9)? | Yes | the scope in section 1 stands; the issue text records what moved to #792, #733, #799 and a new issue | C9 stays whole and moves to the later phase; this design is then only the first part |
| R2 | Ship the round renderer (Plan A) in C9? | Yes. The issue's own "Done when" asks for a round-2 golden test; the cost is contained (two defaulted arguments, two optional flags, one block) and every existing call renders unchanged | E3, E4, E5, E9, E11 and T8 to T16 are built; #799 gets a tested interface | Plan B; the round tests and section 6 of the spec move to #799 |
| R1 | Adopt nine headings as text? | No: block order plus the mapping table in spec 4 | as recommended; the seed's nine-heading line stays visibly unmet | an extra `###` heading per block and a heading-order test; no builder change (spec 4) |
| R8 | Accept that C9 reaches only `--pipeline full --submit` runs, not a pull request a person opens by typing `/sc:pr-submit`? | Yes, and state the limit in the issue text | limit stated; no claim that the wrong-close hazard is closed | open a separate issue for a body check in `/sc:pr-submit` Wave 0 |
| R4 | File a new issue for the closeout `closed_by_fixes` audit? | Yes (it is the only backstop after GitHub has closed the issue) | issue filed by the coordinator, not by this stage | the issue text records "audit not built" |
| R3, R6, R9, R10, R11 | `brief.build` wiring; one gate command per repository; round file name; round index and cap; docs-only gate exemption | accept the spec's defaults (spec 10) | as the spec says | as the spec says |

## 9. Risks that shape the design

The full table is spec 9. These are the ones that decided design choices.

| Risk | Design answer |
|---|---|
| The sentences reach only `--pipeline full --submit` runs; a person typing `/sc:pr-submit`, a coordinator, `worker-start` workers and already-launched agents get none | Say so in the issue text and the pull request body (R8). The design never claims the wrong-close hazard is closed. |
| A worker writes `Fixes` on a partial pull request anyway | The unsure default is `Refs`; the nine closing words are banned for this issue elsewhere in the body and in the commit message; the audit is the backstop and is deferred (R4) |
| GitHub closes an issue at merge into the default branch, which is `integration` for this repository (read live from GitHub on 2026-12-01 in the earlier stage; not re-read in this stage) | The sentence says "merges into the default branch", so it stays true if the default branch changes |
| Editing the template trips a pinned test somewhere else | Section 6 lists what breaks first; step 1 stays byte-identical; B1 records a green baseline and B2 puts tests first |
| `.claude/` mirror staged by mistake | B6 checks `git status`; project rule forbids staging it |
| The `Secrets:` copies drift (prompt and contract) | T6 pins them equal; the brief-head copy is not made (the brief has no production caller and a head edit would force the `HEAD` golden edit at `test_brief.py:21-30`) |
| Gate output saved under `.dev/issues/<N>/` can hold a secret | Stated limit; a redactor is #802's (spec 9) |
| A round-2 prompt cannot be launched until #799 | By design: C9 renders to a distinct file and gives the launch side no flag; #799 owns `already_launched`, `stale_prompt`, the launch text, the round cap and re-approval |
| Name clash with older `*_round2_*` tests | C-4 in section 2: new names say "handback round" |

## 10. Validation record and what is not designed

Confirmed against the files in this run (tools: Read, Grep, code graph): `render_prompt` and `cmd_prompt` bodies and the argument parser (`orca_worktree.py:841-914`, `1973-2043`); `LAUNCH_BLOCKS` and the block tests (`test_issue_protocol.py:295-359`, `399-416`); the classification keys (`test_worker_contract.py:3465-3496`); the prompt tests and the kept-prompt scene (`test_issue_orca_worktree.py:1112-1248`, `2487-2503`); the contract template block (`WORKER-CONTRACT.md:337-352`) and the two tests that read it (`test_worker_contract.py:484-490`, `870-914`); the brief tests (`test_brief.py`, read in full earlier in this session).

UNVERIFIED here: the `cmd_launch`, `stale_prompt` and launch-text line ranges (`orca_worktree.py:1796-1857`, `:1912`); the exact names and lines of the two write-verb tests (spec 8.1); `test_st12` lines; the closeout test at `test_closeout_protocol.py:1269-1279`; whether `tests/skills/` is importable as a package; whether any other file cites the old test name `..._exactly_the_ten_blocks`; the Wave 8 wording at `SKILL.md:92` (the line holds `--submit`, its text was not read in full); how a hand-back round reuses or replaces the round-1 branch (#799).

Not designed on purpose (the spec rejects or defers them): nine headings as text, Orca task-spec field names, issue text inside any prompt (SEC-16), a brief-head copy of any rule, a `worker_done` gate field, a gate for level-none workers, a closeout audit, the round loop and cap, a new CLI verb for `brief.build`.

Next step after approval: `/sc:implement` on a workflow tasklist built from section 7. This stage runs neither.
`````

### .dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md:1-156

`````text
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-design-20261201-063935
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Build the C9 handoff prompt rules (issue 790): Secrets line, six-step submit block, round block

Source: ./source.md
Goal: A launched agent's prompt carries a no-secrets line in every run, a six-step `submit` block (regression gate, Fixes or Refs sentence, commit, push without force, pr-submit), and, for hand-back rounds, a validated `round` block rendered by `prompt --round N --prior-pr P`. Golden tests pin each sentence and the block order, the contract template carries the same `Secrets:` line, and every existing pinned test still passes.

## Constraints

- Plan A of the source is the design to build: the owner answered R7 (accept the scope cut) yes and R2 (ship the round renderer) yes in chat on 2026-12-01 (source section 8). The other rulings keep the spec's defaults.
- Every sentence of prompt text is normative in `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` (called "the spec"): section 5.1 (Secrets), 5.2 (the six `submit` steps), 5.2a (the Fixes or Refs sentence), 5.3 (the skill sentence) and section 6 (the `round` block). Copy the fenced text byte for byte. Add no wording of your own. Use plain punctuation: no em dashes and no en-dash ranges.
- Edit only files under `src/superclaude/` and `tests/`. The `.claude/` copies are produced by `make sync-dev` and are never edited by hand.
- Do not change `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py` or `tests/issue_pipeline/test_brief.py` (source section 4.4 and test T18).
- No issue text may reach a prompt. The only slots are `<N>` and `<R>` everywhere, plus `<ROUND>` and `<PRS>` inside the `round` block only. The literal `<K>` in the `worktree` block of `launch-prompt.md` (line 27) is left untouched.
- Step 1 of the `submit` block (the `gh pr list --repo <R> --head <branch> --state all` step, line 39 today) stays byte-identical, so `test_pr425`, `test_st12` and its classification key keep their text.
- The `launch` subcommand of `orca_worktree.py` and the keep logic of `cmd_prompt` (lines 893-905) are not changed.
- Run Python and tests with `uv run`. This run makes no commit, no push and no pull request; the owner opens the pull request.

## Phase 1: Tests first

## Task 1: Create the C9 prompt test file with the sentence tests and record the baseline

Create `tests/skills/test_launch_prompt_handoff.py`. Load `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` with a copy of the loader pattern `_orca_module` in `tests/skills/test_issue_protocol.py` (lines 317-328); import nothing from other test files. Render with `module.render_prompt(template_text, level, submit, 302, "Acme/Widgets", stage)` where the template is `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`.

Add these tests (source section 6, names prefixed `test_c9_`): `fixes_refs_sentence_exact_and_before_the_commit` (T2), `no_issue_line_without_submit` (T3), `gate_step_fails_closed` (T4), `push_step_forbids_force` (T5), `secrets_line_in_every_prompt_equals_the_contract` (T6; the contract line is read from the section 5 template block of `src/superclaude/core/WORKER-CONTRACT.md`), `result_block_still_three_lines` (T7), `skill_states_no_script_checks_the_choice` (T17; reads `src/superclaude/skills/sc-issue-protocol/SKILL.md`) and `brief_is_unchanged` (T18; `brief.build(452, "plan")` from `superclaude.cli.issue_pipeline.brief` holds no `Secrets:`). Write each expected string in the test itself from spec sections 5.1, 5.2, 5.2a and 5.3, after substituting `<N>` with 302 and `<R>` with `Acme/Widgets`; never read the expected text back from the template.

Before any source edit, run `uv run pytest -q` on `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/test_brief.py` and `tests/skills/test_closeout_protocol.py`, and save the summary lines to `./artifacts/t1-baseline.log`.

Acceptance criteria:
- `tests/skills/test_launch_prompt_handoff.py` exists; T2, T3, T4, T5, T6, T7 and T17 fail because the sentence or line is absent (not on an import or loader error); T18 passes.
- `./artifacts/t1-baseline.log` lists the result of each of the five files with zero failures.
- No test name in the new file uses "round2" or "round3" without the word "handback".

## Phase 2: Prompt text, contract line, classification keys, skill sentence

## Task 2: Add the Secrets line to the common block and the contract template

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, add one line to the `common` block after the paragraph that begins "Only the coordinator writes to an issue" (line 22) and before the paragraph that begins "At the start of every stage" (line 24): the `Secrets:` text of spec section 5.1 (the fenced block under "Final text"). In `src/superclaude/core/WORKER-CONTRACT.md`, add the identical line to the section 5 template block (lines 341-350), directly after the `Outward actions:` line (line 348) and before the `Command:` line. The line must hold none of `git commit`, `git push`, `/sc:pr-submit`, `--monitor`, no code span and no angle bracket.

Acceptance criteria:
- T6 passes: for levels `worktree` and `full`, with and without `--submit`, and for no stage and each stage in `STAGES`, the rendered prompt has exactly one line starting `Secrets:` and it equals the contract's line.
- `tests/issue_pipeline/test_brief.py` passes unedited (its five-prefix comparison at lines 252-276 is not affected by a sixth line).
- `test_st8_common_block_carries_the_required_statements` and `test_st8_pr_tokens_live_only_in_the_submit_block_and_the_worktree_prohibition` in `tests/skills/test_issue_protocol.py` pass unedited.
- The tests in `tests/skills/test_worker_contract.py` that read the section 5 template (the phrase check near line 484 and the template-lines checks at lines 870-914) pass unedited.

## Task 3: Rewrite the submit block as six steps

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, replace the four numbered steps of the `submit` block (lines 39-42; the opening paragraph at line 37 stays) with the six steps of the fenced block in spec section 5.2. Today's step 1 (line 39) stays byte-identical. Today's step 2 (commit, line 40) becomes step 4 with the same text. Today's step 3 (push, line 41) becomes step 5 with the added force clause of spec 5.2. Today's step 4 (the `/sc:pr-submit --monitor 3` line, line 42) becomes step 6 with the same text. New step 2 is the gate step and new step 3 is the Fixes or Refs sentence of spec section 5.2a. The new text uses only the slots `<N>`, `<R>` and the existing `<branch>`, and holds none of `--fix`, `gh api`, `gh issue`, `gh label`, `gh project`, `issue-pipeline`.

Acceptance criteria:
- T2, T3, T4, T5 and T7 pass.
- Step 1 of the rendered `submit` block equals the line at `launch-prompt.md` line 39 as committed before this task (compare with `git show HEAD:src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`).
- `test_pr1` to `test_pr4` and the `test_pr425_*` tests that render prompts in `tests/skills/test_issue_orca_worktree.py`, and `test_st12` and every `test_r23_*` test in `tests/skills/test_issue_protocol.py`, pass unedited.
- The only failures left in `tests/skills/` are the two write-verb classification tests of `tests/skills/test_worker_contract.py`, fixed by Task 4.

## Task 4: Update the write-verb classification keys for the renumbered steps

Depends on: Task 3

In `tests/skills/test_worker_contract.py`, in the table `WRITE_VERB_CLASSIFICATION`: replace the key at lines 3473-3480 (verb `git commit`, line text starting "2. Commit with") by the same key with the line text of the new step 4 exactly as it is now in `launch-prompt.md`; replace the key at lines 3489-3496 (verb `git push`, line text starting "3. Push the current feature branch") by the key with the exact text of the new step 5, which ends with the force-push clause. Keep the category (`never-worker`) and the reason string of both. Keep the step 1 key (lines 3465-3472) and the `Level: worktree.` line key (lines 3481-3488) unchanged. If any other new line of `launch-prompt.md` matches the table's write-verb pattern (defined near lines 2211-2214), add a key for it with a category that fits the existing ones.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes in full, including the test that every write-verb hit is classified and the test that the table has no stale entry.
- No key for `launch-prompt.md` is left that no longer matches a line of the template, and no write-verb line of the template is left without a key.

## Task 5: Add the skill sentence to the Wave 8 paragraph

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/SKILL.md`, in the Wave 8 paragraph (line 92, beginning "9. **Wave 8, launch.**"), insert the sentence of spec section 5.3 (the fenced text) directly after the sentence "The agent, not this skill, runs the steps." Change nothing else on that line.

Acceptance criteria:
- T17 passes.
- `uv run pytest tests/skills/test_issue_protocol.py -q` passes, including every test that reads `SKILL.md`.

## Phase 3: Hand-back round block (owner ruling R2: yes)

## Task 6: Add the round-block tests

Depends on: Task 3

In `tests/skills/test_launch_prompt_handoff.py` add `test_c9_block_order_is_pinned` (T1; anchors from spec section 8 table row T1, in the order "Level: full.", "Round 2 for issue 302", "owner asked for the commit", "Run the regression gate", "Name issue 302", "Commit with", "Push the current", "Run `/sc:pr-submit`", "Stage: plan.", "Last step, after every other step"), then T8 `handback_round_one_has_no_round_block`, T9 `handback_round_two_carries_round_prs_path_and_override`, T10 `handback_bad_round_inputs_are_refused` (round 0, negative, bool, the text `2; rm`, float text, round 2 without a prior, round 1 with a prior, a repeated prior, prior 0; direct calls raise `ValueError`, flag values go through `module.main([...])` and exit 2), T11 `handback_prior_prs_keep_the_given_order`, T12 `handback_prompt_has_only_template_characters`, T13 `handback_prompt_has_no_pr_tokens_outside_submit`, T15 `step_one_is_unchanged_and_the_override_is_round_only` and T16 `round_slots_occur_only_in_the_round_block`, all named with the prefix `test_c9_` and the expected strings written from spec sections 4, 6 and 8. In `tests/skills/test_issue_orca_worktree.py`, directly after `test_pr425_round2_prompt_of_a_live_launch_is_kept` (lines 2494-2503), add `test_c9_handback_round_two_renders_past_a_kept_prompt` (T14), reusing `launch_scene`, `run_launch` and the pattern of `run_prompt` (lines 2487-2491) with `--round 2 --prior-pr 15` and a different `--out` file; the same `--out` called again must return `kept`.

Acceptance criteria:
- All tests added here fail because the `round` block, the `render_prompt` arguments or the flags do not exist yet, not because of a loader or fixture error.
- `test_pr425_round2_prompt_of_a_live_launch_is_kept` and every test of Task 1 that passed still pass.

## Task 7: Add the round block to the template and to the block list test

Depends on: Task 6

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, add a block opened by the marker `<!-- block:round -->` between the `full` block and the `submit` block, with the text of the fenced block under "Template block" in spec section 6. It holds `<N>`, `<ROUND>` and `<PRS>` and none of `/sc:pr-submit`, `git push`, `git commit`, `--monitor`, `conventional-commit`, `--fix`, `gh api`, `gh issue`. Update the header comment (lines 1-11) so it names the `round` block among the blocks `prompt` keeps. In `tests/skills/test_issue_protocol.py`, add `"round"` to `LAUNCH_BLOCKS` (lines 295-309) between `"full"` and `"submit"`. Before renaming `test_st8_launch_prompt_has_exactly_the_ten_blocks`, search the repository for its name; rename it to `test_st8_launch_prompt_has_exactly_the_listed_blocks` only if nothing else cites it.

Acceptance criteria:
- `LAUNCH_BLOCKS` has 14 names equal to the blocks of the template in file order, and the block-list test passes.
- `test_st8_pr_tokens_live_only_in_the_submit_block_and_the_worktree_prohibition` passes unedited, and the `worktree` block still holds the literal `Plan boundary: after step <K>`.
- A prompt rendered without round arguments is byte-identical to its render before this task (the `round` block is present in the file but not selected).

## Task 8: Add the round arguments and validation to render_prompt

Depends on: Task 7

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, function `render_prompt` (lines 853-889), add keyword arguments `round_no: int = 1` and `prior_prs: tuple[int, ...] = ()`. Validate as in source section 4.2: `round_no` an `int` and not a `bool`, at least 1, no upper bound and no cap constant; round 1 takes no prior pull requests and round 2 or more takes at least one; each prior an `int` and not a `bool`, at least 1, no repeats. Raise `ValueError` with the fixed details `bad round` or `bad prior pull requests` and never the input. Select the block list as in source section 4.2 (`round` after the level block and before `submit`, only when `round_no >= 2`). Replace `<ROUND>` and `<PRS>` only inside the `round` block body, before the blocks are joined, writing the priors in the given order as `#21, #15`. Keep the final replacement of `<N>` and `<R>`. Update the docstring. Its only caller is `cmd_prompt` (line 908); the two direct callers in `tests/skills/test_issue_protocol.py` (`_render` at line 331 and the stage-refusal test at lines 391-396) pass six positional arguments and must keep working.

Acceptance criteria:
- T1, T8, T9, T11, T12, T13, T15 and T16 pass, and the direct-call part of T10 passes.
- A call with the six existing positional arguments returns exactly the text it returned before this task (`_render` based tests in `tests/skills/test_issue_protocol.py` pass unedited).
- Validation details contain no input text.

## Task 9: Add the --round and --prior-pr flags to the prompt subcommand

Depends on: Task 8

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, in `build_parser` add to the `prompt` subparser (lines 2007-2016) `--round` (type `issue_number`, default 1) and a repeatable `--prior-pr` (type `issue_number`, action `append`, no value meaning an empty tuple). In `cmd_prompt` (lines 892-914) pass `round_no` and `prior_prs` from the arguments to `render_prompt`; its keep logic (lines 893-905) and its `ValueError` handling (lines 912-913) stay as they are. The `launch` subparser and `main` are not changed.

Acceptance criteria:
- The flag part of T10 passes: a bad flag value exits 2, a validation refusal prints `{"status": "failed", ...}` and writes no file.
- T14 passes: a new `--out` is written, the same `--out` called again returns `kept`.
- `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_protocol.py -q` passes in full.

## Phase 4: Sync and pull request text

## Task 10: Sync the dev copies and run the repository checks

Depends on: Task 9

Run `make sync-dev`, then `make verify-sync`, `make lint`, and `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks`; every new hit of the grep must be justified under the project rule on installed paths (none is expected). Run `uv run ruff format --check` on each Python file this plan changed. Run `uv run pytest -q` on the five baseline files of Task 1 and on `tests/skills/test_launch_prompt_handoff.py`. Write the commands and their summary lines to `./artifacts/t10-checks.log`. Report any failure that is not caused by this plan; do not fix unrelated files.

Acceptance criteria:
- `make verify-sync` and `make lint` exit 0 and `./artifacts/t10-checks.log` records it.
- `git status --short -- src tests` lists changes only to the files this plan names (the template, `orca_worktree.py`, the contract, the skill file and the four test files, one of them new), and the dev-copy mirrors made by `make sync-dev` do not appear as staged or tracked changes.
- All six test files pass, and no test that passed in `./artifacts/t1-baseline.log` fails.

## Task 11: Draft the pull request body

Depends on: Task 10

Write `./artifacts/pr-body-draft.md`. It holds a suggested title and a body that lists the changed files, the issue line `Refs IronbellyOrg/IronClaude#790` exactly once, the limits of source section 9 (the sentences reach only `--pipeline full --submit` runs; a pull request a person opens by typing `/sc:pr-submit` gets none; no script checks the Fixes or Refs choice; text tests prove the sentence is present, not that an agent obeys it), the release note that already-launched agents keep their old prompt, the evidence that closeout already reports `already_closed` (`tests/skills/test_closeout_protocol.py`, test `test_issue_closed_is_already_final_and_never_closed_twice`), the deferred items with their issues (#792 gate field, #733 level-none gate, #799 round loop and cap, a new issue for the closeout audit pending ruling R4) and the rulings still open with their defaults (source section 8). It names no closing keyword next to issue 790.

Acceptance criteria:
- `./artifacts/pr-body-draft.md` exists and contains the line `Refs IronbellyOrg/IronClaude#790` once and none of close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved next to `#790`.
- It names each deferred item with its issue number and states each of the four limits above.
- No pull request is opened and nothing is pushed by this task.
`````

### src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:13-77

`````text
<!-- block:common -->
You were started by `/sc:issue --claim <N>` in this worktree. Read `.dev/issues/<N>/issue-summary.md` and `.dev/issues/<N>/next-steps.md` first.

Run each step of `next-steps.md`, in order, by invoking its command through the Skill tool in this session. Never read a command file and carry it out by hand, and never run a step inside a subagent.

`next-steps.md` names the model tier it was written for on its first line. If this session runs on a lower tier, say so in your first message and carry on.

Never merge anything, and never push to `master` or `main`.

Only the coordinator writes to an issue, a label or a Project. You never post an issue comment, never change an issue, a label or a Project field, and never run the coordinator's completion step; you report only through your result file (the last step below).

At the start of every stage, including a stage a person tells you in this session to begin, first delete `.dev/issues/<N>/result.md` if it exists, then write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.

<!-- block:worktree -->
Level: worktree. Follow the steps of `next-steps.md` up to the line `Plan boundary: after step <K>` (the number after `after step` is the last step you may run before a human approves). If the line reads `Plan boundary: before step 1`, there is nothing to run yet. Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`.

When the plan exists, print its path and the words `Waiting for approval`, then wait. A human approves only by running the printed implement command in this session, a prompt whose first line starts `/sc:implement`, `/sc:task` or `/task`. After that, run the remaining steps, still with no commit, no push and no `/sc:pr-submit`.

Two exceptions. For the stage `plan`, write `.dev/issues/<N>/result.md` before you print any wait line; the stage has no wait for implementation approval beyond that written result. For the stage `implement`, you run no implement step yourself (the launch guard would refuse it); the `implement` block below says what to do instead.

<!-- block:full -->
Level: full. Run every step of `next-steps.md` through the last one; the `Plan boundary` line does not apply. Leave all changes in the working tree and stage nothing. Make no commit, push no branch and open no pull request, by any command or skill; if a step would do any of these, skip that part and say so. Finish by printing `git status --short`.

<!-- block:submit -->
The owner asked for the commit and push by passing `--submit`. This replaces the no-commit, no-push and nothing-staged rule of the level block above, for the following steps only. After the last step:

1. Check that no pull request is already open or merged for this branch: `gh pr list --repo <R> --head <branch> --state all`. If one exists, stop and report it; do not commit or push.
2. Commit with `git commit` and a conventional-commit message. Stage `.dev/tasks` and the files you changed; never anything under `.claude/` and never `.dev/issues/`.
3. Push the current feature branch with `git push origin <branch>`, never `master` or `main`.
4. Run `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."` through the Skill tool. Never merge.

<!-- block:research -->
Stage: research. Step 1 of `next-steps.md` is `/sc:research` on `.dev/issues/<N>/issue-summary.md`. Keep its report under `.dev/issues/<N>/`.

<!-- block:spec -->
Stage: spec. Step 1 of `next-steps.md` is `/sc:design` when `issue-summary.md` has the line `spec-route: design`, otherwise `/sc:brainstorm`, followed by `/sc:design` for an issue of high complexity or scope.

<!-- block:plan -->
Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/<N>/issue-summary.md`. Stop at the tasklist package it writes; never run `/sc:implement` or `/task` for this stage.

<!-- block:planfull -->
Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/<N>/issue-summary.md`. When the tasklist package exists, do not stop: continue with the implement step of the chain in `next-steps.md`, which runs the tasklist locator it describes and then `/sc:implement`. At the start of that step, delete `.dev/issues/<N>/result.md` if it exists and write `.dev/issues/<N>/stage.md` with the one line `stage: implement`.

<!-- block:implementworktree -->
Stage: implement. You run no implement step yourself at this level. Run the tasklist locator of `next-steps.md`. When it finds none or several tasklists, write `.dev/issues/<N>/result.md` with outcome `blocked` and stop. When it finds exactly one, write `.dev/issues/<N>/continue.md` with exactly one line `continue: implement`, print the tasklist path and the words `Waiting for the coordinator`, then wait. The coordinator sends the `/sc:implement` instruction in this session.

<!-- block:implementfull -->
Stage: implement. Run the tasklist locator of `next-steps.md`. When it finds none or several tasklists, write `.dev/issues/<N>/result.md` with outcome `blocked` and stop. When it finds exactly one, run `/sc:implement` on that tasklist through the Skill tool. The issue's Status Implement and its approval are the owner's go for this step.

<!-- block:debugworktree -->
Stage: debug. Step 1 of `next-steps.md` is `/sc:troubleshoot` on `.dev/issues/<N>/issue-summary.md`, run without `--fix`. Report the cause and the next steps it proposes, then stop.

<!-- block:debugfull -->
Stage: debug. Step 1 of `next-steps.md` is `/sc:troubleshoot` on `.dev/issues/<N>/issue-summary.md`, run with `--fix`. It leaves a remediation tasklist package; never apply a code change by hand.

<!-- block:result -->
Last step, after every other step, whatever the outcome: write `.dev/issues/<N>/result.md` with exactly these three lines and nothing else:

```text
outcome: succeeded
artifacts: <repo-relative paths, comma separated, or empty>
pull_request: <the number, or none>
```

Use `failed`, `blocked` or `partial` in place of `succeeded` when that is the truth. The coordinator reads this file and does everything on GitHub itself.
`````

### tests/skills/test_issue_protocol.py:295-314

`````text
LAUNCH_BLOCKS = [
    "common",
    "worktree",
    "full",
    "submit",
    "research",
    "spec",
    "plan",
    "planfull",
    "implementworktree",
    "implementfull",
    "debugworktree",
    "debugfull",
    "result",
]


def test_st8_launch_prompt_has_exactly_the_ten_blocks():
    assert list(_launch_blocks()) == LAUNCH_BLOCKS
    assert len(_BLOCK_MARKER.findall(_text(LAUNCH_TEMPLATE))) == len(LAUNCH_BLOCKS)
`````

## Coverage slice

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

| Row | Label | Source | Method | Ratio | Tasks | Spec line |
|---|---|---|---|---|---|---|
| INF-001 | D1 | inferred | containment | 0.8 | Task 3 | source.md:15 |
| INF-002 | D2 | inferred | containment | 0.625 | Task 1 | source.md:16 |
| INF-003 | D3 | inferred | containment | 0.75 | Task 11 | source.md:17 |
| INF-004 | D4 | inferred | containment | 1.0 | Task 6 | source.md:18 |
| INF-005 | D5 | inferred | none | 0.556 | - | source.md:19 |
| INF-006 | D6 | inferred | containment | 0.6 | Task 10 | source.md:20 |
| INF-007 | C-1 | inferred | none | 0.583 | - | source.md:32 |
| INF-008 | C-2 | inferred | none | 0.478 | - | source.md:33 |
| INF-009 | C-3 | inferred | none | 0.5 | - | source.md:34 |
| INF-010 | C-4 | inferred | none | 0.455 | - | source.md:35 |
| INF-011 | E1 | inferred | containment | 1.0 | Task 2 | source.md:153 |
| INF-012 | E2 | inferred | containment | 1.0 | Task 3 | source.md:154 |
| INF-013 | E3 | inferred | containment | 1.0 | Task 7 | source.md:155 |
| INF-014 | E4 | inferred | containment | 0.833 | Task 8 | source.md:156 |
| INF-015 | E5 | inferred | containment | 1.0 | Task 9 | source.md:157 |
| INF-016 | E6 | inferred | containment | 1.0 | Task 1 | source.md:158 |
| INF-017 | E7 | inferred | containment | 0.8 | Task 5 | source.md:159 |
| INF-018 | E8 | inferred | containment | 0.92 | Task 4 | source.md:160 |
| INF-019 | E9 | inferred | containment | 0.889 | Task 7 | source.md:161 |
| INF-020 | E10 | inferred | containment | 0.75 | Task 6 | source.md:162 |
| INF-021 | E11 | inferred | containment | 0.8 | Task 6 | source.md:163 |
| INF-022 | E12 | inferred | containment | 1.0 | Task 10 | source.md:164 |
| INF-023 | T1 | inferred | containment | 0.636 | Task 6 | source.md:176 |
| INF-024 | T2 | inferred | none | 0.571 | - | source.md:177 |
| INF-025 | T3 | inferred | containment | 0.833 | Task 1 | source.md:178 |
| INF-026 | T4 | inferred | containment | 1.0 | Task 3 | source.md:179 |
| INF-027 | T5 | inferred | containment | 1.0 | Task 3 | source.md:180 |
| INF-028 | T6 | inferred | containment | 0.8 | Task 2 | source.md:181 |
| INF-029 | T7 | inferred | none | 0.333 | - | source.md:182 |
| INF-030 | T8 | inferred | containment | 1.0 | Task 7 | source.md:183 |
| INF-031 | T9 | inferred | none | 0.5 | - | source.md:184 |
| INF-032 | T10 | inferred | containment | 0.765 | Task 6 | source.md:185 |
| INF-033 | T11 | inferred | containment | 1.0 | Task 8 | source.md:186 |
| INF-034 | T12 | inferred | none | 0.143 | - | source.md:187 |
| INF-035 | T13 | inferred | containment | 0.714 | Task 1 | source.md:188 |
| INF-036 | T14 | inferred | containment | 0.692 | Task 9 | source.md:189 |
| INF-037 | T15 | inferred | containment | 0.7 | Task 3 | source.md:190 |
| INF-038 | T16 | inferred | containment | 0.8 | Task 7 | source.md:191 |
| INF-039 | T17 | inferred | containment | 0.75 | Task 1 | source.md:192 |
| INF-040 | T18 | inferred | containment | 1.0 | Task 1 | source.md:193 |
| INF-041 | B1 | inferred | containment | 1.0 | Task 1 | source.md:207 |
| INF-042 | B2 | inferred | containment | 0.667 | Task 1 | source.md:208 |
| INF-043 | B3 | inferred | none | 0.429 | - | source.md:209 |
| INF-044 | B4 | inferred | none | 0.5 | - | source.md:210 |
| INF-045 | B5 | inferred | none | 0.417 | - | source.md:211 |
| INF-046 | B6 | inferred | containment | 0.909 | Task 10 | source.md:212 |
| INF-047 | B7 | inferred | containment | 0.667 | Task 1 | source.md:213 |
| INF-048 | B8 | inferred | containment | 0.76 | Task 11 | source.md:214 |
