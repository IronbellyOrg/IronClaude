# Revision 3 editing brief for design-spec.md (single editor)

Folder BS = /home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261209-iteration-planning-skill/
Edit only: BS/design-spec.md, BS/design-checks/added-by-design.json, and (only if a check needs it) BS/design-checks/check_design_vs_requirements.py. Backup already exists at BS/review-r2/design-spec-before-r3.md. Write a short log of every change to BS/review-r3/revise-log.md (create a stub first, append as you go).
Design only. Do not touch anything outside BS. Do not touch IronFlow folders, `.dev/iterations/`, or merged-requirements.md. Use `uv run --no-project python` for scripts. No em dashes or en dashes anywhere (the check script fails on them). No placeholders like TODO/TBD. Keep the plain-English style of the file. Use Read before every Edit (a hook blocks Edit otherwise).

Read first: the full Clay brief /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-planning-skill-revision-3.md and BS/r3-example.md (the worked example, already derived by script; use its numbers: 33 per-person entries, 19 themes, 129 stories, 5 epics 40/28/34/21/6, 12 of 19 themes worked by more than one person).

## The change (Clay's decision)

- **Epic = a theme group**: a goal several features serve. Owned by nobody; usually several people's work.
- **Feature = one category (theme) of work inside one epic.**
- **Story = one open issue** (plus its story file). Unchanged.
- A person is never a container. A person is the assignee of a story, and one or more assignees of a feature.
- The per-person launch file stays but is renamed an **owner file** everywhere (template `owner.md`, folder `owners/<person id>.md`). Never call it an epic. It holds the person's kickoff prompt, approvals, lanes and the person's stories grouped by epic and feature.
- Published handoff folder: `epics/<epic id>.md` (one per theme group), `features/<feature id>.md` (one per theme), `stories/<KEY>-<number>.md`, `owners/<person id>.md`, plus `README.md`, `restricted-writes.md` as before. (Published Iteration 3 and 4 files keep their old names; they are never changed. Say so once.)

## Epic formation rule (simple, deterministic, no score)

- New config list `epics[]` of `{id, name, meaning, themes[]}`. `meaning` is one plain sentence of the goal; `themes[]` lists feature category (theme) names the team has already put in that epic (may be empty). Reuse the existing theme/category concept of wave 3 (`buckets.md`). Do NOT reuse `areas[]` (it is person-owned subjects, so person based); say in one line why no second list is needed: `epics[]` is the only new list, themes are a field already in `buckets.md`.
- A fixed epic `other` ("Other") exists in every run and is not in config.
- Wave 3 (`buckets.md`) gets one closed `epic` field per theme: an `epics[].id` or `other`, plus a closed reason from this list: `listed` (the driver prefills it from `epics[].themes`; no worker choice), `meaning` (a worker picked it by the epic's `meaning` sentence and wrote one line of evidence), `none` (nothing fits, so `other`). `check buckets` verifies: every theme maps to exactly one epic; every listed theme keeps its listed epic; every reason is in the closed list; an `other` theme has reason `none`.
- The approval brief shows a theme to epic table (theme, epic, reason, story count), the full list of themes in Other, and every theme shared by several people with its closed reason. The approver can change a mapping with a new ruling kind `epic` (closed reason from the same list plus `approver-choice`). Never a score.
- Epic ids are stable across runs through config; themes the worker placed by `meaning` are offered to the team in the result as suggested additions to `epics[].themes` (never written by the skill).

## Ordering and lanes

- Ordering and lanes remain per person. "Whole themes to one person" stays the default in assignment. A theme may be shared by several people only when capability or access rules force it (a person lacks access to a repository, lacks a capability for a kind of work, or a leaver/newer-person load limit forces a split). Add a closed field `shared-because` on the feature record with values `access`, `capability`, `load`, `leaver` (reuse whatever closed reasons the design already has for splitting a theme; align names with them rather than inventing synonyms). The feature file shows it as a "People and why shared" line (each person, their story count, the closed reason) and every story row shows its assignee. The approval brief lists each shared theme with its reason in one line.

## Outputs by wave (update waves 3, 6, 7, 8 and 12)

- Wave 3: buckets with `epic` + reason (above).
- Wave 6/7: map and lanes per person unchanged; overviews per owner (`overview/<person id>.md`) now show the owner's stories by epic, feature, story; `build map` records epic, theme, assignee, shared-because.
- Wave 8: generated files become: epic files (one per theme group: goal, its features, story counts, people involved), feature files (one per theme: stories of every person with each story's assignee, GitHub link, size, start rule; People line), story files, **one owner file per person**, overview per owner and message per owner (wave 12). `check handoffs` and the assertions extend: every story is in exactly one feature, every feature in exactly one epic, every owner file lists exactly that person's stories, epic story counts equal the sum of its features, feature story counts equal the sum of its rows, owner file story counts sum to the plan total, no file calls a per-person file an epic.
- Templates: add `owner.md`; redefine `epic.md` (theme group) and `feature.md` (multi-assignee, ClickUp-ready: stories with GitHub links, size, start rule, assignee per story). Update the template table, the count (25 to 26) everywhere it appears, and who generates what. Script verbs: no new verb is needed; say which existing verbs now produce which outputs (`prepare merge`, `check buckets`, `assign`, `build map`, `build handoffs`, `check handoffs`, `publish-prep`). Add HND and MAP ids only as needed (expected: HND-17 for the epic/feature/owner consistency assertions; MAP-25 for the theme to epic mapping record). Error codes: add none unless truly needed; if one is needed record it in added-by-design.json.
- Config fields: add `epics`, `epics[].id`, `epics[].name`, `epics[].meaning`, `epics[].themes` (update the field count and table in section 6; record in added-by-design.json under config_fields).
- Also a short config mention: `people[].launch` etc. unchanged. Any field mentioning "epic" for a person (check grep) is renamed owner.

## Places that must change (find by grep -n -i 'epic' and also 'per owner', 'overview', 'owner'): at least

section 1 "What it does" (line ~17), wave 8 row (~149), **Levels** definition in section 7 (~258) and where REQ 2.1 is cited, template table (~455 `epic.md`), PLAN.md/"Per-owner overviews" paragraph (~525), published handoff paragraph (~548), I-3 row (~770), section 16 M33 row (~820), contradiction 13 row (~839), Q9 text (~955), the config table in section 6, the gates/checks lists, the ruling kinds list, the approval-brief description, the section 2 decisions table and errata/departures table.

## New decision and errata rows

- Add decision row **D22** (next free; confirm it is next free) in the decisions table in section 2: epic = theme group, feature = theme, story = issue, person never a container, per-person file is an owner file. Plain reason: Clay decided on the 2026-12-10 (use date from the brief if it says one) that the per-owner epic was a stop gap and ClickUp time tracking needs a human hierarchy of epic then feature.
- Add an errata/departure row (next free DV number; expected DV9) saying the merged requirements' per-owner epic (REQ 2.1, 3.1 wave 8, 8.2 templates, 10.3) is superseded by D22; design wins (the REQ file already says so).

## ClickUp record (non-goal stays a non-goal)

Add a short subsection (in the section that holds non-goals or the handoff section) recording: the human-readable two-level hierarchy for time tracking is epic then feature (for Iteration 4: 5 epics and 19 features); ClickUp tasks are shared (assignees on the feature task, time entries per user); each feature file lists its stories with GitHub links, size and start rule so a ClickUp task description can be generated from it later; the skill still writes nothing to ClickUp. Add open question **Q21** (next free; confirm): "Should a later increment write ClickUp tasks, and from which file?" with recommendation: yes as a later increment, generated from the feature file, one task per feature, assignees = the feature's people, never written without the same approval line; not part of I-1 to I-3. Update the count line near the open questions list (e.g. "Q1 to Q20" to "Q1 to Q21") and any "20 questions" count elsewhere.

## Worked example in the design

Add one compact subsection (section where the examples live, or the handoff section) "Worked example: Iteration 4 under the rule" with the five-epic table from BS/r3-example.md (epic, themes, story counts), the statement that it was derived by `design-checks/derive_r3_example.py` from the published files, that 12 of 19 themes are shared by more than one person and show up as one feature file with a People line, and that the published files (which call the per-person files epics E1, E2, E4) are not changed. Keep it under about 30 lines.

## Unchanged (say so, do not reopen)

The ten release write kinds, the write order, the `approved` safety design, the worker agent and guard design, the pipeline level rule, the launch routes, and the review loop rules are unchanged. State this in one sentence in the changes/errata area.

## Also update

- Line 3 review-state line: say revision 3 applied and the design awaits its fresh review (do not claim PASS for r3).
- Section 16 rows and section 18 follow-up candidates only where they mention epics; M33 "Size of the generated story and epic files" should become sensible for the new file kinds (epic files now aggregate, feature files list many stories).
- Counts: templates 26, config fields 38 + new, HND max, MAP max if the design states them. Search for the old numbers (25, 38, 16, 24) and fix each occurrence that refers to these.
- BS/design-checks/added-by-design.json: add `owner.md` to whichever key lists added templates if the file has one (look at its keys: codes, verbs, config_fields, hnd_ids, data_files; if templates are not tracked there, read the check script to see how template names are compared and add what it needs). If the check script hard-codes expected counts (templates 25, config fields 38, HND max 16), update them to the new design values with the added names; do not weaken any check.

## Done when

1. `cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` prints `Result: PASS`.
2. `grep -n -i 'epic' design-spec.md` shows no line that still defines an epic as an owner's share, and no "epic file per owner" wording; every remaining "epic" is theme-group, or a historic reference to the published Iteration 3/4 files or the old REQ definition labelled as superseded.
3. The log BS/review-r3/revise-log.md lists each section changed, new ids (D22, DV9, Q21, HND-17, MAP-25 or what you used), and the final check output.
4. Return only the path of the log file.
