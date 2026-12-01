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

## Revision 1: review findings of the first plan (regenerate route)

The first plan for this source, package `TASK-WF-design-20261201-063935`, was reviewed by `/sc:reflect --mode pre` (report: `.dev/reflect/pre-design-20261201064502/REPORT.md`, full card: `.dev/reflect/pre-design-20261201064502/adversarial/merged-output.md`). It had 4 blocking findings, 8 medium and 3 notes, so the route was regenerate. Nothing in sections 1 to 10 above changes; the new plan only has to avoid the defects below.

Blocking findings the new plan must fix (acceptance wording, not scope):

- F1: A test that already passes before any edit must not be listed as failing. Before any edit T2, T4, T5, T6 and T17 fail because the sentence or line is absent (not on an import or loader error), and T3, T7 and T18 pass and must still pass after the submit block is rewritten.
- F2: After the submit block is rewritten (the task that adds the Fixes or Refs sentence), the failing tests are exactly the two write-verb classification tests of `tests/skills/test_worker_contract.py` (fixed by the classification task) and T17 (fixed by the skill sentence task). The plan must say tasks run in numeric order, and that a `Depends on:` line names only the minimum a task needs.
- F4: Step 1 of the submit block is compared template text to template text: the first numbered line of the `submit` block equals that of the committed copy (`git show HEAD:src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, line 39 of that copy), and step 1 of a prompt rendered with `<R>` set to `Acme/Widgets` equals the committed line with `<R>` replaced by `Acme/Widgets`. A rendered line is never compared with the raw template line.
- F5: The eighth T1 anchor is not written with a closing backtick after `pr-submit`. The rendered step is one code span that holds `/sc:pr-submit --monitor 3 --head <branch> ...`. The anchor is the word Run, a space, one backtick character, then `/sc:pr-submit --monitor 3`, with no closing backtick after the 3.

Medium findings the new plan should also answer (they counted toward the route, so the new plan must not repeat them):

- N1: say that T10 is one test function that fails as a whole until the renderer exists; its exit-2 command-line cases already pass because argparse rejects unknown options, so T14 and the flag refusal part are what show the flags exist.
- N3: the `render_prompt` docstring states that a caller passes `round_no` of 2 or more only after the person has re-approved; add an acceptance check for it.
- N5: T11 also renders `--round 50` with prior pull requests 21 and 15, so a hidden cap constant fails a test; T10 also covers a numeric string with a space.
- N8: line numbers in the plan are those of the files as committed before the first task; after an earlier task edits the same file, find the text, not the number (Task for the Secrets line moves `launch-prompt.md` lines below 22 down by two, the block list task moves `test_issue_protocol.py` lines below 309 down by one, the renderer task moves `orca_worktree.py` lines below 853).
- N9: the baseline log lists each test id with its outcome per file (`uv run pytest -q -rA` per file, confirm the option with `uv run pytest --help`), and the final check says no test id that passed in the baseline fails or is skipped.
- N10: before editing in the block task and the renderer task, render the prompts of the Secrets matrix (levels worktree and full, with and without submit, no stage and each stage) and save them to `./artifacts/`; the byte-identical checks compare against that file.
- N11: a Constraints bullet says that if a check cannot be met without changing what a test asserts, or a baseline file or `make lint` is already red for a reason this plan did not cause, stop and report it in `./artifacts/` and never weaken a test.
- N12: the header comment of `launch-prompt.md` names the `round` block and holds neither `<ROUND>` nor `<PRS>`.

Findings F3 (refuted: the green baseline requirement of Task 1 is exactly spec check B1) must not be applied.
