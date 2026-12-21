# Refactoring Plan: merged reviewer card (second review)

## Overview

- Base variant: Variant 1, `variant-1-original.md` (reviewer-1-analyzer-sonnet), selected in `base-selection.md` (combined 0.7365 against 0.7131; tiebreaker level 1, debate points 6 to 3).
- Incorporated variant: Variant 2, `variant-2-original.md` (reviewer-2-qa-haiku).
- Debate: `debate-transcript.md`, CONVERGED 13 of 13; invariant probe `invariant-probe.md` (0 HIGH UNADDRESSED; MEDIUM INV-003, INV-004, INV-008; LOW INV-006).
- Planned changes: 12. Overall risk: Low (additive rows and wording; no row of the base is dropped).
- Output: `../merged-output.md` (the merged card), plus `merge-log.md`.
- Row format of the base is kept: `| # | Category | Location | What diverged | Evidence (file:line) | Severity |`, the grade word at the start of "What diverged", every row with a `Fix:` sentence. Paths: plan = `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md`; design = `.dev/issues/1479/design.md`; skill = `src/superclaude/skills/sc-release-testing-protocol/`.

## Planned Changes

### Change 1: withdraw "Eighteen of the 19 listed are fixed"
- Source: debate (round1-v1.md:41, round2-v1.md:7; X-002 merged).
- Target: the base's intro paragraph and Adherence summary.
- Approach: replace. New text: "14 of the 19 first-review corrections are fixed by a task whose check can pass; D-003, D-004, D-007, D-008 and D-017 are incomplete (rows 1, 4, 6, 7, 9, 10)."
- Risk: Low.

### Change 2: add Variant 2 row 1 as merged row 5 (Blocking (Missing), HIGH)
- Source: Variant 2 row 1, round1-v2.md:20 and :51, A-003 (REJECT by both), round2-v2.md:24.
- Target: Deviations table, after base row 4.
- Text: Task 4 (plan:64) tells the script to use `common.sh`'s `parse_flags` and `refuse`. `parse_flags` stops on any flag outside its fixed list (`common.sh:92-93`), which holds none of the script's flags, and requires a value for every flag (`common.sh:106`, shift of two at `:167`), so the value-less `--shell` fails too; `refuse` prints `REFUSE` (`common.sh:77-80`), not the `LIVE refuse` the design requires (design.md:48, :51). Task 4's acceptance "every verb ends with one `LIVE` line" (plan:75) cannot pass. The design names no `common.sh` helper for the script (design.md:36, :41-58), so this is the plan's own addition. Fix: the script reads its own flags in a short loop (with `--shell` as a flag without a value) and prints its own `LIVE refuse <token>: ...` line; it may keep `usage_error`, and Task 4 then says a usage error (exit 2) is not a verb result.
- Category: Drift. Risk: Low.

### Change 3: add Variant 2 row 2 as merged row 6 (Blocking (Missing), HIGH), widened, with INV-003
- Source: Variant 2 row 2; round2-v1.md section 3 item 1 (four groups); round2-v2.md section 3 items 1 and 2 (real HOME); invariant INV-003.
- Text: the fixture steps of the four groups the design moves to the workspace hold only a `reuse:` line: G01 Step 5 (`docs/testing/release/G01-routing-help.md:99-107`, `/tmp/d05`), G02 Step 3 (`G02-plan-implement.md:83-91`, `/tmp/d06`), G04 Step 3 (`G04-troubleshoot-analyze.md:51-59`), G17 Step 4 (`G17-session-ccsession.md:133-137`, `/tmp/d08`). `run-test.sh` reports such an entry `NOBLOCK`, "the session runs it" (`scripts/run-test.sh:51`, `:228`), and the clone block of plan:101 runs only `run-test.sh run`; `refs/helpers.md` says nothing about reuse entries. Every `ready` that moves the workspace empties `/tmp` (plan:23). So in every release run, and in Task 12 (whose premise "they make `/tmp/d05`", plan:182, is false), the live parts of these groups start without their fixtures. Fix: Task 6's method adds, after `LIVE ready` and again after every later `ready` (Wave 3 fix rounds), one `check` per reused fixture block run with the workspace's real HOME, never inside `run-test.sh` (G01 Step 16 compares `/tmp/d05/real.cksum` with the real `~/.claude`, `D05-routing-core-files-issue-templates.md:107-108`, `:300`; `run-test.sh:150-157` deletes its throwaway HOME); G01 Step 5's "Run it in the shell of this tier" (`G01-routing-help.md:107`) says so; Task 12 checks `/tmp/d05/real.cksum` has 5 lines before G01 Step 8.
- Category: Drift. Risk: Low.

### Change 4: add Variant 2 row 4 as merged row 7 (Blocking (Decision), HIGH)
- Source: Variant 2 row 4; label corrected to HIGH (round1-v2.md:49, round2-v1.md:18).
- Text: Task 12 requires `LIVE idle` after every `send` and `LIVE exited` for G01 Step 8 (plan:190). Step 8 types `/exit` (`D05-routing-core-files-issue-templates.md:174-175`) by `send`, and with the start line ending `; exit` (plan:105) that `send` ends the shell, which the design defines as `exited` (design.md:56). A correct run cannot meet both. Fix: "`LIVE idle` after each `send`, except the `/exit` `send` of G01 Step 8, which ends `LIVE exited`".
- Category: Drift. Risk: Low.

### Change 5: merge Variant 2 row 3 into base row 7 (Medium), renumbered 10
- Source: Variant 2 row 3 and base row 7; X-001 settled Medium by both advocates (round2-v1.md:32-38, round2-v2.md:33).
- Text: two halves. (a) plan:181 takes the version "for the newest staging commit that has one" and plan:190 checks `head=` only against "the version's commit", while the source asks for the version of the staging head (source.md:25) and the design requires the installed commit to equal the staging head (design.md:102, :121); on a lagging build the proof runs on an older commit and passes. (b) "the version before it" can name a second build of the same commit (`.dev/issues/1479/proof/before.txt:5-6`), so both `ready` calls skip the update and the forward restart while every check passes. Medium because the release path itself fails closed through `ready`'s commit check (design.md:47). Fix: use the staging head's version and stop when it has none; the older version is a `stg-` version of a different commit, whose 40-hex `--head` comes from `git rev-parse` of its 12 hex digits; record the installed commit before each `ready`; give the G01 clone block a pass condition.
- Risk: Low.

### Change 6: base row 5 location (Medium), renumbered 8
- Source: calibrator; round1-v1.md:44.
- Approach: change the Location to "Task 8 (plan:134), effect in Task 12 (plan:182, :189)". Keep the text and fix.

### Change 7: base row 6 fix deletes the pin (Medium), renumbered 9
- Source: invariant INV-004 (plan:19).
- Approach: replace "Reword as 'before the first live part' and move the pin" with "Reword as 'before the first live part' and delete the pin at `tests/skills/test_release_testing_protocol.py:1344-1347` (plan:19: a pin of changed text is deleted)".

### Change 8: add a Medium row 11 for G01 Step 8's folder (INV-008)
- Source: invariant INV-008.
- Text: `open` takes `--folder` (plan:68) and `orca terminal create --worktree path:<folder>` needs a folder that `setup` registered with `orca repo add` (plan:66), but plan:105 and :182 give G01 Step 8 only its start line. Fix: Task 6 and Task 12 run a `setup` whose block ends `cd /tmp/d05/plain` before `open --shell` (no export, so the folder stays empty as D05 Step 8 needs).
- Category: Drift. Risk: Low.

### Change 9: add a Medium row 12 for `close` on an exited terminal (INV-001)
- Source: round2-v1.md section 3 item 4; round2-v2.md section 3 item 1.
- Text: plan:70 removes a handle from the run file only after `orca terminal close`; what happens for a terminal that already exited (G01 Step 8 ends `LIVE exited`) is unspecified and UNVERIFIED (design.md:128); if `close` stops there, plan:190's "empty run file at the end" fails and the next `ready` refuses `sessions_open` (plan:65). Fix: Task 4 says `close` removes the handle when the terminal is already gone, with a test.
- Category: Risk note. Risk: Low.

### Change 10: relabel base rows 8 to 10 as risk notes, renumbered 13 to 15
- Source: calibrator; round1-v1.md:45; round2-v1.md:26-30.
- Approach: Category column "Risk note" for rows 8 and 9 (base numbering), keep their grades (Medium, Note). Row 8 adds "a gap in the design (design.md:50, :54); its fix goes into design.md first". Row 10 (base numbering) keeps its Note grade, category "Coverage note" for the INF-003 half and "Risk note" for the left-open handle, and adds INV-006: a missing run file or state folder counts as no session open.

### Change 11: add two Notes, rows 16 and 17
- Row 16 (round2-v2.md section 3 item 3): plan:69-71 write `orca terminal send`, `close`, `wait`, `read` with no `--environment <name>`, while every proof call passes it (`.dev/issues/1479/proof/typing-3.txt:1`, `proof/home-env.txt:8`) and handles belong to the server that issued them; the fake `orca` of plan:72 cannot catch it. Fix: one line in Task 4 and an assert in the `send` test.
- Row 17 (A-001, QUALIFY by both): the clone block assumes the repository is public (true today: `gh repo view IronbellyOrg/IronClaude --json visibility` prints `PUBLIC`); Task 6 states it in one line. A private repository fails visibly in `LIVE check exit=<n>`.

### Change 12: add the corrected per-correction coverage section
- Source: Variant 2 section "Coverage of the first review's corrections" (S-001), corrected by both advocates (round1-v2.md:63-70, round1-v1.md:61-68).
- Target: a new `## Coverage of the first review's corrections` section after the Adherence summary.
- Text: Covered: D-001, D-002, D-005, D-006, D-011, D-012, D-013, D-014, D-015, D-016, D-018, D-019, D-020 (no `close` refusal test named), D-021. Incomplete: D-003 (row 1), D-004 (row 6), D-007 (row 7), D-008 (row 10), D-017 (rows 4 and 9).

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale |
|------------|-------------------|-----------|
| U-013 (Variant 2 row 5) | A Note that the coverage matrix omits the shape-model instruction | Withdrawn by its advocate (round1-v2.md:50): it audits a reviewer brief, not the plan; base row 10 carries the plan-side point |
| S-002 | Rows graded Blocking with a MEDIUM label | Base convention kept (Blocking = HIGH, Medium = MEDIUM, Note = LOW), agreed by both (round2-v2.md:63) |
| X-001 | Blocking (Decision) for the version row | Both advocates settled Medium on consequence (round2-v2.md:33) |

## Risk Summary

| Change | Risk | Impact | Rollback |
|--------|------|--------|----------|
| 1 | Low | Corrects a false count | Restore the base sentence |
| 2 to 4, 8, 9, 11, 12 | Low | Additive rows or section | Remove the added row or section |
| 5 to 7, 10 | Low | Edits inside existing rows | Restore the base row text |

## Review Status

Auto-approved (non-interactive), 2026-12-20.

## Final counts after the merge

- Rows: 17. Blocking 7 (rows 1 to 7, all labelled HIGH). Medium 6 (rows 8 to 13). Note 4 (rows 14 to 17).
