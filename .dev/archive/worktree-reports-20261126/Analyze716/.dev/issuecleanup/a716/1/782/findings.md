# Findings for issue 782 (C1): Skill layout: Activation section, numbered waves with lazy refs, stub-first files, file-table test

Checked on master f2894fc44 (branch ironbelly/Analyze716, clean), 2026-11-24. Method: `/sc:analyze src/superclaude/skills --focus architecture --depth quick` (report: `.dev/issuecleanup/a716/1/analyze/analyze-report.md`), plus reads of issues 782, 716 (body and four comments), the open-issue list and the plan files under `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy

The need is real but smaller than the issue says, and one of its "done when" lines rests on a wrong premise.

- Still missing on master: there is no `sc-coordinator-protocol` folder, no `/sc:coordinator` command and no `tests/coordinator/` (searched `src/`, `tests/`, `docs/`; the only hits are under `.dev/`). The coordinator runs on `src/superclaude/core/WORKER-CONTRACT.md` plus a short launch prompt (issue 761 point 4; the backlog review comment on 716 of 2026-11-24 agrees). The plan lists it as NOT BUILT (`spec/SPEC.md:62`) and places it at stage S14 (`SPEC.md:178,498`).
- Already on master, so the layout is a copy job, not a design job: numbered waves with lazy `refs/` and a file table in `src/superclaude/skills/sc-closeout-protocol/SKILL.md:28` (table), `:57` (Waves) and `src/superclaude/skills/sc-issue-protocol/SKILL.md:24` (table), `:80` (claim waves); stub-first output files in both (`sc-closeout-protocol/SKILL.md:45`, `sc-issue-protocol/SKILL.md:52`: "Every output file starts as a copy of its template (stub first)"); two-way file-table tests `tests/skills/test_closeout_protocol.py:3194` and `tests/skills/test_issue_protocol.py:147`. Both skills came from PR 683 (commit 8b2ce556c, closeout) and the claim work.
- Wrong premise: the "also" line says a test finds an Activation section in `SKILL.md` "as the existing protocol skills pass today". No `SKILL.md` has an Activation heading (grep for `^#+ .*activation` over `src/superclaude/skills/*/SKILL.md` finds nothing). The Activation section lives in the command file (`src/superclaude/commands/closeout.md:85`) and its test is `tests/commands/test_closeout_command.py:94-101`. The row's own concern (S04-F4) says the repo rule makes it cheap; the repo rule is in `CLAUDE.md` (custom command skill invocation).
- Wave contents cannot be filled yet: wave detail came from the design text of PR 681, which PR 700 removed from master (`SPEC.md` Appendix B, `debates/D15/VERDICT.md:134`). The skeleton can still be written with wave names from the other C items; each wave row needs its owner-approved source.

## Value

- What it gives: the skeleton every other coordinator item (C4 to C15, C19, C25) hangs on; the umbrella review names C1, C2, C4 and C6 as phase 1 (the 2026-11-24 backlog comment adds C25). Lazy refs also keep the coordinator's context small, which matters because issue 767 reports the coordinator compacting its conversation too often (that issue blames large sweep reports, so this link is an inference).
- What depends on it: #785 (C4) and #787 (C6) put their text in wave refs; #806 (C25) tests its templates; #786 (C5), #800 (C19) and the later waves need a wave to live in. Issue 770 lists "the coordinator skill itself, items C1 and C4" as out of scope for its watcher link, so it assumes C1 comes separately.
- Without it: the coordinator keeps working from WORKER-CONTRACT.md rules and an 8-sentence launch prompt (issue 761). Nothing breaks today; each new duty (closeout, restart, approval) keeps landing as contract prose with no test pinning its steps.

## Contradictions

- With the issue's own premise: see Relevancy (Activation is a command-file feature in this repo; `/sc:coordinator` is the command that would carry it, so C1 needs the command file or a split, otherwise the Activation test has nothing to read).
- With the umbrella's order: the 716 body says "Do not start an item before the stage of the current plan that it extends has landed" (S13 verb substrate, S14 command and skill, `SPEC.md:497-498`), while the backlog review of 2026-11-24 on 716 says to start with the skeleton (C1, C2, C4, C6, C25). One of the two must be named the current rule by the owner.
- With the "no item adopted" reading: issue 761 point 4 says requirement R38 says none of the 655 design is adopted, and 716's comment of 2026-11-24 asks whether R38 keeps the name `/sc:coordinator` and drops only the adopted rows. The question has no answer in the thread. `DECISIONS.md:352-356` records the name decision (role "coordinator", command `/sc:coordinator`, skill `sc-coordinator-protocol`), so the name stands in the plan; R38 itself: UNVERIFIED (not found in DECISIONS.md, SPEC.md, docs/ or src/ by grep).
- With `WORKER-CONTRACT.md` (section 1, never-as-worker list, line 23): a `/sc:coordinator` command is coordinator-only, so C1 must add it to that list and to `tests/skills/test_worker_contract.py`; the issue does not say so.
- With `CLAUDE.md` (never hardcode `src/superclaude/` paths in installed primitives): the skill's refs must name installed paths only; a test in `tests/skills/test_primitive_dual_surface_lookup.py` covers this and should be extended.

## Conflicts with other open issues

Checked `gh issue list --state open` (140 open).
- #785 (C4): overlap. The C1 row S04-F5 already says the skill "loads Orca's own orchestration skill first"; that is C4's whole scope. Build it once, in C4.
- #806 (C25): overlap. C25's "file table test checks every template is used by a step" and C1's file-table test are the same test family; write one helper.
- #787 (C6): overlap. C1's wave table names "its commands"; C6 names the allowed Orca verbs per step. Same column, two owners.
- #786 (C5), #800 (C19), #788 to #796: blocked by C1 (they put wave text in the skeleton).
- #716: parent. #761 (gap check), #767 (compaction): related; #767 gains from lazy refs.
- #770, #771, #776: not duplicates; #770 explicitly excludes C1 and C4. #776 proposes a separate small skill for the two approvals; it should not be merged into the coordinator skill by accident.
- #774 (docs refresh): touches the same routing docs (`HOW-WE-WORK.md` and copies) that a new command must also update.

## Recommended priority

P2. It is the foundation of phase 1 and cheap to copy, but nothing is broken without it, and the stage order and the R38 question are still open.

## Recommended complexity and size

medium, M. Roughly one skill with SKILL.md, a wave table, about 8 to 10 ref stubs, one command file and 3 tests, all copied from the closeout pattern; the wave contents come from later items.

## Suggested action

keep open with changes: (1) move the Activation requirement and its test to the command file (`commands/coordinator.md`, tested like `tests/commands/test_closeout_command.py:94`); (2) drop the "loads Orca's orchestration skill first" sentence from C1 and leave it to #785; (3) record in the issue which wave rows are re-approved from the removed 681 design text; (4) state that `/sc:coordinator` joins the never-as-worker list; (5) ask the owner to settle the S14-versus-start-now order and the R38 question first.
