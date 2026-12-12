Status: complete

# Result: design of the iteration ClickUp skill (`/sc:iteration-clickup`)

Written 10 December 2026, 8:20 PM Central (11 December UTC). Design only: no skill file, no ClickUp call, no push, no GitHub write, nothing committed. Everything is in `.dev/brainstorms/20261210-iteration-clickup-skill/` (untracked). The design is `design-spec.md` (1,297 lines, 19 sections).

| Status | Result |
|---|---|
| DONE | A full design for the nested ClickUp skill, answering all eight questions of the owner's brief (the table in section 19 of the design maps each question to its section). |
| DONE | Review verdict **PASS**, 0 blocking (`review/review-2.md`). The first review failed on 3 blocking findings, one fix cycle closed them. |
| NEXT | Your answers to the six questions in section 3 below (the first two matter most). Then a maintainer builds the increments, starting with a read-only probe of the ClickUp API. |

## 1. What it is, in plain words

A new skill, `iteration-clickup` (command `/sc:iteration-clickup`, protocol skill `sc-iteration-clickup-protocol`), that lives next to the planning skill. It takes an approved plan from the planning skill, writes a plain-English preview of the ClickUp items, and only after the owner types one exact approval line creates them: one parent item per feature, one subtask per person under it, one assignee each. It also reviews the plan against the previous iteration and, after a second approval line, closes, comments on or reassigns the old items. It never deletes anything, never writes a time entry, and never prints the token (`CLICKUP_API_TOKEN` is read in one file only).

The planning skill calls it at the end of its run (wave 13) through its config field `clickup_skill` (default `iteration-clickup`, `none` skips); the planning skill's steps never name the skill. If the call is skipped, absent or fails, the planning run is still complete and valid, and a person can run the ClickUp skill later. A ClickUp wait shows as one escalation and makes the planning outcome `partial`, which you accepted.

## 2. How it answers the eight questions

1. **Steps, script or model, every file.** Ten steps, S0 to S9, each a verb of one driver script; the only model job is writing 2 to 3 plain sentences per item, done by the planning skill's guarded worker agent into a stub file; scripts write everything else and check the sentences (length, no jargon, links present, counts equal). Files: preview (owner's plain-English file plus the exact machine files the approval binds), the mapping of GitHub issue to ClickUp item, a receipt, a rollover report, the approvals record.
2. **No duplicates, resuming.** A write-ahead journal per iteration in a required shared `state_root`; the mapping is rebuilt from it. Every created item carries a visible "Sync reference" line so a create whose answer was lost can be found again. Before any create the skill searches the complete target list and **refuses** (`E-CLK-UNMAPPED-MATCH`) when an item with this team's reference exists that the mapping does not know, so a lost or second state folder cannot cause duplicates. A half-finished push resumes from the journal; the throwaway script's "refuse when a receipt exists" rule is gone.
3. **Rollover.** Twelve rules, first match wins, no score: done, cancelled, rolled over unchanged, rolled over to a different person, newly planned, dropped, handled elsewhere (duplicate, replaced, merged, split, moved), and `unclear` or `unknown` when the evidence cannot decide (then the old item is left alone). Evidence order: your ruling, live GitHub, the new plan, the old mapping, then the item's ClickUp status. A closed item gets a comment first (one line per story, "time logged on this task stays here"), then the closed status; a parent closes last, only after all its subtasks. Nothing is ever deleted. Iteration 3's old shape (parent `1dfj1yrxh1d`, Leandro's subtask `1dfj1yrxh1e` with 12 stories, William's `1dfj1yrxh1f` with 2) is handled in a worked example built from the real `stories.json` files; uncertain outcomes are marked UNVERIFIED.
4. **Hand-made tasks** (William's placeholders and anything not in a mapping): found, listed, never changed without a named approval line that quotes the exact change.
5. **Approvals.** Three kinds, each a separate exact line bound to a hash of what you read: push, rollover, hand-made. The planning skill's own plan approval never counts. A changed file voids an earlier approval; an unchanged rebuild keeps it.
6. **Failures.** A table with detection, record, what the run does and what you are told, for a refused call, a rate limit (writes are never retried; a create with a lost answer is `unknown` and settled by the Sync reference), a failed login, a page cap, an item changed by hand since the preview, an item deleted by hand, a missing token, a wrong list. 31 error codes in all.
7. **Call from the planning skill.** The planning skill passes the run folder and the iteration id and reads back only one file, `return-contract.yaml` (status and report path). The design says exactly what intake test it applies: waves 0 to 12 ended and the plan approval is recorded, and it does not require the planning record to read `Status: complete`, because the call happens before that line flips.
8. **Increments.** C-0 a read-and-probe step (no command) that records every ClickUp API fact the design marks UNVERIFIED; C-1 read-only preview and rollover report; C-2 the push with journal, reconcile and resume; C-3 rollover and hand-made changes; C-4 the nested call and same-iteration updates. Every live write waits for your separate yes.

## 3. Questions for you (each with what yes or no does)

1. **May a planning revision pin the files this skill reads (`iteration-plan-read/1`, one paragraph in the planning design)?** Recommendation: yes. Yes: the planning side's tests fail if a key is renamed, and C-4 can be accepted. No: this skill reads the planning files through its own adapter and recorded fixtures only, and C-4 waits.
2. **May every created item's description carry one extra line "Sync reference: [...]" just before the line about time?** Recommendation: yes. Yes: a lost create can be proven and settled exactly. No: a lost create can only be settled by you naming a candidate, and C-2 changes its acceptance.
3. **Should a person publish `receipt.json` beside the published handoff?** Recommendation: yes. Yes: a lost or copied state folder can be rebuilt from receipts. No: records live only in `state_root`.
4. **Which status word closes an item in list `901715162567`?** No file I read holds it. Recommendation: you name the word; C-0 records the list's statuses so it can be checked. No word: C-3 cannot start.
5. **Will you give the separate yes for C-0's live writes on one scratch task, and name a scratch list?** The writes are create, comment, close and one assignee removal on a task that stays closed and is never deleted. Recommendation: yes, a scratch list outside every iteration. No: C-0 reads only, and C-2 and C-3 cannot start.
6. **Will a maintainer build the increments and open the pull requests?** The repository's contributor rule says new team members file an issue instead. Recommendation: yes. No: the design waits as an issue until a maintainer takes it.

## 4. How the design was made, and the verdict

- **Brainstorm.** Three drafts by three models (opus architect, sonnet analyzer, haiku backend) were compared on 73 points, debated in two rounds (convergence 0.84 then 1.00), and scored (opus architect won, narrowly: 0.915 against 0.905 and 0.888). A fault-finder then probed the agreed result and found 38 hidden assumptions, one of them HIGH: duplicate safety rested on a state folder that is local by default. That became the mandatory fix above (required shared state folder plus the pre-create refusal). The merged text was re-scanned independently: 4 blocking findings (an iteration-key wait nobody could answer, an error code stated two ways, a first probe that would write time entries, a task made twice that blocked every later push); all were fixed.
- **Design.** Four agents wrote the 19 sections in parallel from the merged requirements, with every file name, signature and line number checked against the real files and the code graph (index fresh, checked 2026-12-11 01:24 UTC). 29 places where the design corrects the requirements are listed in section 2 of the design. The name check script (error codes, library modules, test files, data files, flags, steps) prints PASS.
- **Review 1: FAIL, 3 blocking.** The result block was defined twice with different keys; one section still wrote an exact assignee set on a reassign (which would remove an assignee that `/sc:issue --claim` added); and the approval code of a rebuild was contradicted by a generation number kept in every bound file. All three fixed (`review/fix-log-1.md`).
- **Review 2: PASS, 0 blocking.** It confirmed the three fixes in every place that states them and found no other blocking defect.
- **Follow-up candidates, not applied** (13 medium findings and 9 notes, in `review/review-1.md` and `review/review-2.md`). The ones worth doing before the build plan: a `writer.lock` left with no run id has no recovery path (M-7); the first probe's write limits are described in words and not by the transport (M-6); a reconcile resend could create an item the current push line does not bind (M-12); a missing closed-status word would stop even C-1 runs (M-13); two sentences still give an outcome word that differs from the outcome table (M-9). None loses data or creates a duplicate by itself. I filed no issue.

## 5. What I did not do

No skill, command or test file exists yet. No ClickUp or GitHub call was made. The planning design was not changed by this work (it already holds `clickup_skill`, the `Skill` tool and the wave 13 call from revision 3e). Whether `make sync-dev` installs a skill folder with no `SKILL.md` (needed for C-0) is unverified; the design says what to do in each case.

## 6. Where everything is

- Design: `design-spec.md`. Brainstorm: `brainstorm/` (seed brief, enrichment, three variants, diff analysis, debate, probe, scoring, refactor plan, merge, re-scan and fix log, `merged-requirements.md`). Design parts and checks: `design-parts/`, `design-checks/`. Reviews: `review/review-1.md`, `review/fix-log-1.md`, `review/review-2.md`; the design before the fix is `review/design-spec-before-fix.md`.
