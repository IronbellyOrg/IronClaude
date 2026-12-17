## Accuracy check for #782

**Verdict:** out_of_date

Checked against `origin/integration` at 806810a3a, and the pull requests merged since the issue was opened (161, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Nothing in this item is built yet." | still true | No `sc-coordinator-protocol` skill, no `/sc:coordinator` command and no coordinator test in `src/`, `tests/` or `plugins/` on `origin/integration` (searched for both names; only `tests/skills/api_error_coordinator_sim.py` and coordinator mentions in `src/superclaude/cli/` and `core/HOW-WE-WORK.md` exist). |
| 2 | "A test reads `SKILL.md` and finds an Activation section, as the existing protocol skills pass today." | changed (premise wrong) | No `SKILL.md` under `src/superclaude/skills/` has an `## Activation` heading. 25 files under `src/superclaude/commands/` do (for example `src/superclaude/commands/closeout.md:85`); skills only refer to "Activation" in the error table (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:78`). The Activation section belongs in the future `src/superclaude/commands/coordinator.md`; D08 in `DECISIONS.md` also puts the glossary line there. |
| 3 | "Lay out `sc-coordinator-protocol/SKILL.md` as numbered waves, each with a `refs/<name>.md` loaded only at that wave" | still true, with a copy source | `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (sections "Files of this skill" line 28, "Waves" line 57, "Will Do" line 100, "Will Not Do" line 111) and `src/superclaude/skills/sc-issue-protocol/refs/` show the layout. Merged by PR #683. |
| 4 | S04-F5: the skill "loads Orca's own `orchestration` skill first" | changed (belongs to #785, C4) | Round 2 findings (comment on #782, `.dev/issuecleanup/b/1/782/findings.md`) say this sentence duplicates C4 (#785); C1 should only provide the wave 0 ref slot. |
| 5 | S04-F12: "A test fails when a file in `sc-coordinator-protocol/` is missing from the skill's file table or a listed file does not exist." | still true, pattern exists | `tests/skills/test_closeout_protocol.py` and `src/superclaude/skills/sc-closeout-protocol/SKILL.md:28` (file table). No coordinator version. `tests/skills/test_primitive_dual_surface_lookup.py` should include the new skill. |
| 6 | S04-F10: stub-first output files (entry, escalation, handoff) | still true, not built | Closeout templates exist (`src/superclaude/skills/sc-closeout-protocol/templates/`) but no stub-first rule or kill test for the coordinator. |
| 7 | "Current plan (local files, not pushed): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` ... `DECISIONS.md` (43 recorded decisions) ... `debates/*/VERDICT.md` ... `spec/FOLLOW-UPS.md`" | still true (local only) | Present in the Coordinator checkout; not on `origin/integration`. SPEC.md has no C1 section (its "C1" hits are claim rule C1 and the issue-watcher in-flight cap, unrelated). The C1 item text comes from the review in #716; plan rows are S02-F1 and S04-F4/F5/F8/F10/F12 in `.dev/implement/reference-our-research-a-3463b8ef/sections/section-02.md` and `section-04.md`. SPEC lines 62, 178 and 498 name stage S14 for the command and skill. |
| 8 | "Source of verb and wave detail ... The design doc is on the archive branch only" | still true | Design text removed from master by PR #700 (per round 2 findings); wave contents must be re-derived against the verdicts. |
| 9 | Merged #806 (C25): "every template file is named by a wave or step, and every writing step names a template" | still true, carried into C1 | Comment on #782 (2026-11-24) and comment on #806. Not in the issue body: add to the done-when. |
| 10 | Related items "C10, C25" | changed | C25 (#806) is closed and merged here; C9 and C10 keep their per-template tests. |
| 11 | Implicit: a coordinator command is not a worker command | gap | `/sc:coordinator` is not on the never-as-worker list in `src/superclaude/core/WORKER-CONTRACT.md` (line 20 describes the list) or in the tuple at `tests/skills/test_worker_contract.py:897` area. Round 2 findings say C1 must add it. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #683 | closeout skill | `src/superclaude/skills/sc-closeout-protocol/`, `tests/skills/test_closeout_protocol.py`, `src/superclaude/commands/closeout.md` | Copy source for the layout, file table, waves, templates and the two-way file test. |
| #700 | removal of the design text (PR 681) | `.dev/` plan files | Wave detail is gone from master; only the skeleton can be built from it. |
| #771 (merged as #1012) | coordinator post-merge finish rule, worktrees route, rule tests | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md` | Coordinator duties now live in WORKER-CONTRACT and HOW-WE-WORK, not in a skill; the wave text must be reconciled with them. |
| #949 | issue-pipeline handoff record and coordinator-owned worker start | `src/superclaude/cli/issue_pipeline/` | Worker start is built in package code; waves should call it, not restate it. |
| #980 | worker-terminal asks reach the coordinator | `src/superclaude/cli/asks/` | Coordinator reads asks by CLI; a wave ref should name those commands. |
| #1094 | coordinators read only their own project | `src/superclaude/cli/` coordination files | Constrains wave commands (own project only). |
| #725 | peer-first read-only coordinator question (tasklist package) | `.dev/tasks/` | Package only; no skill file. |

The full captured lists of merged PRs and commits are named in `.dev/issues/782/scout.md`.

<!-- sc:issue:accuracy-check -->
