Status: complete

# Result, revision 3: no epics; features, tasks and stories

Written 10 December 2026, 4:25 PM Central. Design only: nothing built, installed, committed, pushed, or written to GitHub or ClickUp. All files are in `.dev/brainstorms/20261209-iteration-planning-skill/` (untracked). Earlier results: `result.md` (first design) and `result-r2.md` (revision 2). The published Iteration 3 and Iteration 4 files were only read, never changed.

| Status | Result |
|---|---|
| DONE | The design (`design-spec.md`, 1,154 lines) now has no epic level. The levels are feature (a theme group), task (one person's stories in one feature) and story, and the per-person launch file is an owner file. Clay's four briefs (3, 3b, 3c, 3d) are all applied, later ones winning. |
| DONE | The Iteration 4 example is derived by a script from the published files, not made by hand: 129 stories, 19 themes, 5 features, 12 tasks, 17 ClickUp items. |
| DONE | Review verdict: **PASS**, 0 blocking. The first review failed on one blocking finding; one fix cycle closed it; the second review passed (`review-r3/review-r3-1.md`, `review-r3/review-r3-2.md`). |
| NEXT | Your answers to the open questions in section 4 (the first two matter most). Then a written plan for the first build increment. |

## 1. What changed

The words, in plain terms (decision D22, with errata row DV9 saying the old definitions are superseded):

- **Feature:** a group of related themes, the big bucket a person reads. About 4 to 7 per iteration. Several people usually have work in one. It is not owned by anyone.
- **Task:** one person's stories inside one feature. It has exactly one assignee. It is where time is tracked later in ClickUp. Its id is `<feature id>-<person id>`. The skill derives tasks by itself from the assignment (script `build map`), nobody plans them by hand. A task is not a GitHub issue and not a file of its own: it is a section inside the feature file and again inside the owner file.
- **Theme:** the fine category (for example "Issue watcher follow-ups and sandbox test fixtures"). It is now only a heading inside a task. Nobody has to open it, and it is not a ClickUp item.
- **Story:** one open GitHub issue plus its story file. Unchanged.
- **Owner file:** the per-person launch file (kickoff prompt, what the person approves, lanes, then the person's tasks grouped by feature). It is never called an epic any more. The old per-owner epic of the merged requirements and the theme-group epic of the first revision-3 brief are both superseded.

What this touched in the design:

- **Sections 1, 2, 7, 9, 11 and 17:** the levels, the decision and errata rows, the wave 3, 7 and 8 outputs, the file list, the approval brief, the increments and the open questions.
- **How themes become features:** a new config list `features` (each with an id, a name, a one-sentence meaning and the themes it contains) plus a fixed feature called Other. Each theme gets one closed reason, approved in the plan brief: `listed` (the config names it), `meaning` (a worker chose it by the feature's meaning, with one line of evidence) or `none` (it fits nothing, so Other). There is no score. The approver can change a mapping with a new ruling kind `feature`.
- **Tiny tasks:** a new setting `tasks.min_stories`, default 0 (off, nothing happens). If a team sets it above 0, a person's task with fewer stories is proposed for merging into that same person's largest task, and it is merged only with the approver's yes (new ruling kind `task-merge`).
- **Ordering and lanes** are still per person. Whole themes to one person is still the default; a theme is split between people only when access, capability, load or a leaver forces it, with the same closed reasons the design already had. The feature file shows each person, their story count and any such reason.
- **Counts and names:** templates stay at 25 (`epic.md` removed, `owner.md` added, `feature.md` redefined); config fields 38 to 45; two new ruling kinds; new ids HND-17, MAP-25 and MAP-26 (HND is the handoff checks, MAP the work-map checks). No new wave, verb, error code or gate. The name-set script was changed to allow the removal and to fail if the word "epic" appears anywhere except decision, errata, published-name and requirements references. It passes.
- **GitHub side keeps its full detail (brief 3d):** nothing the skill writes into the repository was shortened; only the structure changed. The review found one place where this was not true (see section 3) and it was fixed.
- **ClickUp side (section 11.3, recorded, not built):** each feature would become a ClickUp parent item (no assignee, no time) and each task a subtask with one assignee, due on the iteration's last day, time logged on it. Each item is short plain English: 2 to 3 sentences of what and why, one line saying all instructions and discussion are on the linked GitHub issues, the list of those issues with cleaned titles and links, 2 to 3 acceptance lines, and a last line about time. Tags `ai`, `internal` and `story` or `subtask`, priority high, status to do, Department AI. The skill still writes nothing to ClickUp. A preview of this shape exists at `/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-4-20261210-preview.md`; the design does not copy its wording.
- **Unchanged and not reopened:** the ten release write kinds, their order, the `Approved` safety design, the worker agent and its guard, the pipeline level rule, the launch routes and the review loop rules.

## 2. Iteration 4 under the rules (derived by `design-checks/derive_r3_example.py`)

Derived from the 33 published per-person feature entries and 129 story files. All 19 themes are named in the config list, so every theme has reason `listed` and nothing falls into Other.

| Feature (stories) | Themes inside it | Ryan | Clay | William |
|---|---|---|---|---|
| Coordinators and watchers (40) | coordinator skill build; issue watcher follow-ups and sandbox fixtures; coordinator operation (sweep, wake, restart); claim, approval and hand-off pipeline | 16 | 18 | 6 |
| Worker safety and review quality (28) | worker safety; review panel and spec-panel variants; reflect and workflow review; troubleshoot, Jev preflight, confidence check | 0 | 21 | 7 |
| Platform, Orca and infrastructure (34) | workspace platform; Orca and the IronOrca repo; upstream monitoring and Orca currency; Proxmox and the claude-pve wrapper | 16 | 18 | 0 |
| Developer tooling, release and harness (21) | closeout, worktrees, agent roster, local tooling; IronFlow repo, CI and harness packaging; release process and 6.0.0 leftovers; eval framework | 8 | 2 | 11 |
| Company knowledge and reporting (6) | person-facing views; Ironeye reporting; Ironbrain knowledge base | 5 | 1 | 0 |

- **Totals:** 5 features, 12 tasks, 19 themes, 129 stories, 17 ClickUp items (5 parents plus 12 subtasks).
- **Per person:** Ryan 4 tasks and 45 stories, Clay 5 tasks and 60 stories, William 3 tasks and 24 stories.
- **Old names to new:** the three published per-person "epic" files (E1, E2, E4) are the three owner files. The 33 published per-person "feature" entries become theme headings inside the 12 tasks. The published files keep their old names.
- **Tiny tasks:** Clay has two, 2 stories in Developer tooling and 1 story in Company knowledge. With `tasks.min_stories` at its default of 0 they stay separate tasks. At 3 the plan would propose merging both into his largest task (Worker safety and review quality, 21 stories), each needing the approver's yes.
- The numbers in the example match your brief 3c table exactly. No mismatch.

## 3. Review verdict

- **PASS**, 0 blocking, after one fix cycle (2 reviews of the 3 allowed).
- **First review: FAIL, 1 blocking finding (R3-1).** The new feature file template had dropped each story's link to its story file and the links back to the owner file and the README. That cut repository content, which brief 3d forbids, and made the design's claim "only the structure changed" untrue. Fixed in three edits (`review-r3/fix-log-r3-1.md`).
- **Second review (a different fresh reviewer): PASS.** It confirmed the fix against the requirements and the published files, re-ran the name check (all rows PASS) and the example script (numbers equal the design's), and found no other blocking defect. It also confirmed the release write safety sections are untouched by this revision.
- **Four medium follow-ups, recorded and not applied** (`review-r3/review-r3-1.md`):
  - A task id is not guaranteed unique when a feature id and a person id both contain hyphens (for example feature `a-b` with person `c`, and feature `a` with person `b-c`).
  - The ban on the word "epic" in headings could fail a valid plan whose issue title or theme name contains that word.
  - Where a merged tiny task's stories are listed is only half specified (default off, so no run meets it).
  - The ClickUp status rule from brief 3b (status moves to done as stories close) is not in the recorded shape.
- Ten notes (wording and small gaps) are in the same report. I filed no issue.

## 4. Open questions and my recommendations

Decisions belong to you in this order of consequence. Each has what a yes or no would do.

1. **Should the skill also build the ClickUp items at the end of its run and push them (Q21, decision 12)?** You said "maybe", so nothing is designed beyond the shape in section 11.3.
   - Yes: a later increment builds a preview file the owner approves, then pushes with its own separate approval line, writes a receipt file after the push, and never creates an item twice on a re-run.
   - No: the design stays a description of the shape and a person writes the items in ClickUp by hand.
   - **Recommendation:** keep it out of the first three build increments. If you later say yes, build the preview first and the push second, under those four conditions.
2. **Should the theme-to-feature grouping be a new config list `features`, as designed, instead of reusing the existing `areas` list?** Brief 3c said to reuse areas and theme names. The existing `areas` list maps subjects to one person's ownership and holds no theme names, so a feature (a group of themes, whoever works on them) cannot be a field of it without loss. I used the new list.
   - Yes (new list): one extra list in the team file, 7 new config fields, themes stay a run-level thing.
   - No (reuse areas): the design would need rework to hang feature membership on person-owned areas, which would break shared features.
   - **Recommendation:** keep the new list.
3. **Which task should a tiny task merge into (only matters if a team sets `tasks.min_stories` above 0)?** Brief 3c suggested the nearest task by theme. Because every theme belongs to exactly one feature, two tasks of one person never share a theme, so "nearest by theme" can never choose. I used the same person's largest task and only with the approver's yes.
   - Yes (largest task): a clear, mechanical rule.
   - No: tell me the rule you want; the default stays off either way.
   - **Recommendation:** keep the largest-task rule, and keep the default off.
4. **Should the four medium follow-ups be applied before the build plan?** The task id uniqueness one is a one-line config check and the "epic" word ban one is a one-line wording change.
   - Yes: I apply those two (and the ClickUp status line) and run one more name check; no new review is needed for wording changes of that size.
   - No: they stay recorded as follow-up candidates.
   - **Recommendation:** yes for the first two, before the build plan.
5. **Questions 1 to 11 of the earlier results** (model pin, the team file location and the rest) are unchanged by this revision; see `result-r2.md` section 6.

## 5. Where everything is

- Design: `design-spec.md`. Edit log: `review-r3/revise-log.md`. Briefs used for the edit: `review-r3/revise-brief-3b.md`, `-3c.md`, `-3d.md` (the first `revise-brief.md` was superseded and never used).
- Example: `r3-example.md` and the script `design-checks/derive_r3_example.py`. Name check: `design-checks/check_design_vs_requirements.py` (latest result `design-checks/result.md`, PASS).
- Reviews: `review-r3/review-r3-1.md` (FAIL, 1 blocking), `review-r3/fix-log-r3-1.md`, `review-r3/review-r3-2.md` (PASS). The text before revision 3 is `review-r2/design-spec-before-r3.md`; before the fix cycle `review-r3/design-spec-before-fix.md`.
