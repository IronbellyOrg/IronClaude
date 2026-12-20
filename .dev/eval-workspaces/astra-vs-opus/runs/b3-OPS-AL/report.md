review: 1 of 3

# Spec-panel critique: TASK-WF-makeTheAliasOnly-20261105-051649 (candidate.md)

- **Candidate:** `/tmp/avo-sb/b3-OPS-AL-a1/cand/TASK-WF-makeTheAliasOnly-20261105-051649/candidate.md`
- **Checksum:** sha256 `cfd8f983d22ab8af1638ffb2a464215e56048f753f7902e3066435d8de176ca4`. I recomputed it and it matches.
- **Baseline:** none, because this is a first review.
- **Reviewer model:** claude-opus-5-5.
- **Hard gate:** I read `~/.claude/rules/prompts/document_review_loop_prompts.md` (it resolves to `/tmp/avo-home/...`) and followed its FIRST-REVIEW prompt.
- **Brief override:** the brief says "review 1 of 3", where the command itself uses "of 4". I followed the brief's header as instructed. The brief does not widen scope or regrade anything.

## What I covered

**Important context.** The repository snapshot (one commit, `73a6ca6 snapshot`) already contains this plan's finished work:
- `_DEFAULT_MODEL = "opus"`
- D12 line 235 already reads `--model opus`
- `chains.md` already has no `--models`
- `docs/reference/model-aliases.md`, `tests/skills/test_model_alias_policy.py` and `.dev/issues/384/launcher-followup.md` all exist
- the launcher has already been changed (lines 883-898)

So I could not check the plan's line anchors at its base commit (reflect 26-31/359, chains 11-13/21, retry 162-172, ledger 200, test_issue_protocol 268-282, launcher 776-785/1099-1103, harness 330-341/359) or the "fails on the unchanged tree" claims directly.

**What I checked instead:**
- The plan's internal consistency:
  - the test count: 10 tests, of which 7 fail and 3 pass, and that adds up
  - the task dependencies
  - the constraints set against each task's edits
  - each acceptance criterion against the files it touches
- The plan against code it does not change:
  - `src/superclaude/cli/**`, `cli/sprint/aienv.py` and `cli/reflect/runner.py::count_model_aliases`
  - `ccsession-tag/models.py` tier-mode rule (lines 475-484) and `ccsession-models.json` tier keys (tier1a, tier1b and tier2 are present)
  - agent frontmatter `model:` values: only the three issue workers hold non-alias values
  - SKILL.md and command `model:` lines: only `sc-bare-review` has one, and it is `sonnet`
  - a grep for `claude-gw-tier` across the plan's test scope
  - full-id `--model` flags in .md files: none found
  - the t5-notes rung analysis against the retry.md adviser rules

**Experts applied:** Wiegers (acceptance criteria are testable), Adzic (concrete examples), Fowler (scope boundaries), Nygard and Whittaker (guards and boundary attacks) and Crispin (whether each acceptance criterion can actually pass).

## === REQUIREMENTS / TESTING ANALYSIS ===

### F1: MAJOR, blocking (unpassable-check). The `claude-gw-tier` text test cannot pass with the allow-list the plan defines.

**Expert:** Crispin, with Whittaker (sentinel-collision attack).

**What the plan says.** Task 1's test, as defined, scans `src/superclaude/agents, commands, skills, cli, hooks and core` for `claude-gw-tier`. Only the paths in `TIER_TEXT_ALLOWED` are exempt: the three issue-worker files, `sc-issue-protocol/` and `ccsession-tag/`.

**What the code contains.** The directory `src/superclaude/cli/review/data/` holds the gateway tier ids:
- `review-tiers.default.json` lines 5-8 contain `"alias": "claude-gw-tier1a[1m]"` and similar entries.
- `review-panel.live7.json` line 5 contains `claude-gw-tier2b`.

**Why the acceptance criteria fail.**
- Task 1's acceptance criterion requires this test to be among "the remaining tests [that] pass" on the unchanged tree.
- Task 2's acceptance criterion requires "the claude-gw-tier text test pass".
- No task edits those JSON files.
- The residual allow-list mechanism exists only for the Python-constants test.

**Evidence this happened.** The implemented `tests/skills/test_model_alias_policy.py` line 43 had to add `"src/superclaude/cli/review/data/"` to `TIER_TEXT_ALLOWED`. That is a deviation from the plan, made to get the test to pass. The JSON also cites the earlier issue #346, which suggests the files predate this #384 plan.

**Grading check.** An implementer who follows the stated text as written builds a tier-text test that flags `cli/review/data/*.json`. That is wrong because Task 1's acceptance criterion requires exactly seven failures, with this test passing, and Task 2's acceptance criterion requires it to pass. Neither criterion can be met without changing the plan.

**Fix.** Add `src/superclaude/cli/review/data/` to `TIER_TEXT_ALLOWED`, with a one-line reason: review-panel tier data that names gateway aliases by design. Alternatively, narrow the scan to `.md` and `.py` files.

**Priority:** High.

### Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| tier-text allow-list | Task 1 bullet 2 | Typical | tier id in `sc-issue-protocol/` | allowed | passes | OK |
| tier-text allow-list | Task 1 bullet 2 | Legitimate Edge Case | tier id in `cli/review/data/*.json` | flagged | test fails, and no task or allow-list covers it | GAP (F1) |
| frontmatter `model:` | Task 1 bullet 1 | Zero/Empty | no `model:` line | skipped | skipped | OK |
| frontmatter `model:` | Task 1 bullet 1 | Sentinel Value Match | `inherit` | in ALIASES | passes | OK |
| primary ladder active | Task 5 / retry.md | Zero/Empty | one of the four slots unset | inactive | fallback ladder used | OK |
| primary ladder active | Task 5 / retry.md | Typical | all four set (defaults.sh) | active | rung analysis in t5-notes; a sonnet executor is unknown, so adviser A takes the top rung | OK |
| tier mode | Task 9 / models.py:475-484 | Zero/Empty | no `T<N>_WINDOW` | off | inherited env left untouched | OK |
| tier mode | Task 9 | Sentinel Value Match | `CCSESSION_TIERS=0` | off | untouched | OK |
| tier mode | Task 9 | Legitimate Edge Case | `CCSESSION_EXT_PROFILE=1` | off | untouched | OK |
| suggest_alternate_model | Task 8 / aienv.py | Sentinel Value Match | real id `claude-opus-5-5` while the slots hold tier ids | no match | returns None | OK (consistent with the family fallback that needs `resolved == alias`) |

I left out the One/Minimal and Maximum classes: these guards check whether something is present or matches, not counts.

## Follow-up candidates (Medium and Notes; these do not block)

- **M1 (Medium, contradiction in wording).**
  - The constraint "Edit under src/ only" literally conflicts with the required edits to `docs/`, `tests/`, `plugins/` and `.dev/issues/384/`.
  - The rest of the sentence ("the .claude/ copies are gitignored") makes the intended meaning clear: src rather than `.claude/`.
  - Suggested rewording: "Edit src/ rather than .claude/ …".
- **M2 (Medium).** Task 5's acceptance criterion greps the whole of src, plugins, tests and docs for `T[0-4]_Model0`, but the task lists only four files to edit.
  - If any other file held the underscore names at base (for example `tests/skills/test_implement_adviser_family.py`, which Task 5 runs but does not edit), the criterion fails and no task covers it.
  - I can't check this against the snapshot. The task should say "and any other hit the grep finds".
- **N1 (Note).** Task 9's anchors (launcher lines 776-785 and 1099-1103, harness lines 330-341 and 359) can't be checked here. The snapshot launcher has since moved on:
  - It exports the ids only for tiers the owner may use, with a `[1m]` suffix (lines 883-898).
  - The plan's spec exports them unconditionally, without the suffix.
  - The plan already marks this "re-verify after #315 merges". That is adequate for the plan's date, but the follow-up spec is now out of date.
- **N2 (Note).** Task 8 refers to "the four listed spec items", which the plan never defines.
- **N3 (Note).** Task 4 cites commit `70ef6486`. I can't check it in this single-commit snapshot, but `audit-scanner.md:5` is `model: sonnet` as stated.

## Reviser brief

Blocking finding ids: **F1**.

Rules for the revision:
- Revise only the text F1 names: the `TIER_TEXT_ALLOWED` definition in Task 1, and the Task 1 and Task 2 acceptance criteria if needed.
- Add no rule, mechanism or section that F1 does not call for, and cite F1 on every addition.
- Prefer deleting or narrowing text to adding it.
- Report the byte size before and after, and the bytes added and deleted per finding id.
- End with a `fixmap-v1` block. For each applied id, name the changed hunk. For each id not applied, write `declined <id>` with the reason.
- Leave Medium findings and notes alone.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "TIER_TEXT_ALLOWED (those three files, everything under src/superclaude/skills/sc-issue-protocol/, and src/superclaude/skills/ccsession-tag/ which is read-only here)", "anchor2": "The text claude-gw-tier appears under src/superclaude/agents, commands, skills, cli, hooks and core only in TIER_TEXT_ALLOWED paths.", "refs": ["Task 1 AC", "Task 2 AC"], "claim": "src/superclaude/cli/review/data/review-tiers.default.json and review-panel.live7.json contain claude-gw-tier ids outside the allow-list, so the tier-text test fails and Task 1's exactly-seven-failures and Task 2's must-pass criteria cannot be met."}
{"id": "M1", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "Edit under src/ only; the .claude/ copies are gitignored sync output regenerated by make sync-dev.", "refs": ["Constraints", "Tasks 1-9"], "claim": "Read literally, this forbids the docs/, tests/, plugins/ and .dev/ edits the tasks require; the context makes the src-versus-.claude meaning clear."}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "The retired underscore names no longer appear anywhere in src, plugins, tests or docs", "refs": ["Task 5 AC"], "claim": "The repo-wide grep check covers files Task 5 never lists for editing; any other base-tree hit would fail the criterion with no task to fix it."}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the tier-mode block at lines 776-785", "refs": ["Task 9"], "claim": "The base anchors cannot be checked in this snapshot, whose launcher now exports access-gated ids with a [1m] suffix at lines 883-898; the plan already marks them re-verify after #315."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "These tests are an optional guard beyond the four listed spec items", "refs": ["Task 8"], "claim": "The four spec items are never defined in the plan."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "commit 70ef6486 replaced haiku defaults with sonnet", "refs": ["Task 4"], "claim": "The cited commit cannot be checked in the single-commit snapshot; the stated pin model: sonnet is confirmed at audit-scanner.md:5."}
```

verdict: FAIL