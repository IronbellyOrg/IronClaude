# Revision 3c and 3d log: design-spec.md (feature = theme group, task = one person's share, theme = heading, story; owner file; no epic level; full repository detail, short ClickUp items only)

Brief: review-r3/revise-brief-3c.md, applied on top of review-r3/revise-brief-3b.md (3c wins where they disagree). review-r3/revise-brief.md was not used.
Clay's briefs read: IronFlow .dev/research/release-planning-20261127/briefs/iteration-planning-skill-revision-3b.md and ...-revision-3c.md.
Editor: single editor, 10 Dec 2026.
Files edited: design-spec.md, design-checks/added-by-design.json, design-checks/check_design_vs_requirements.py.
Not edited (owned by another process): design-checks/derive_r3_example.py, r3-example.md.
Starting point: design-spec.md was identical to review-r2/design-spec-before-r3.md (checked with cmp before any edit: IDENTICAL).

## Sections changed

- Line 3 (review state): one sentence added: revision 3 (brief 3c) applied and awaiting its fresh review; the PASS named there is for revision 2 only; backup and log paths named.
- Section 1, "What it does": the files sentence now says themes are grouped into features, one task per person per feature is derived, and the files are one owner file per person, one feature file per feature (task sections, theme headings) and one story file per issue (D22).
- Section 2, decisions table: D20's question column gains Q21; new row D22 (levels feature, task, theme, story; no epic level; owner file; `epic.md` removed, `owner.md` added, `feature.md` redefined, count 25; new names listed; reason in plain words from Clay's two briefs of 10 Dec 2026).
- Section 2, departures: "changes eight things" now "nine"; new bullet DV9 (REQ's per-owner epic and the first revision-3 theme-group epic both superseded; how every REQ section that uses the old words now reads; what is added; the "unchanged, not reopened" sentence); new errata row DV9 listing every REQ section it changes.
- Section 3, Boundaries row: the REQ 1.2 bullets now carry the level words of DV9 as well as DV6's two changes.
- Section 5, wave table: wave 3 also places each theme in a feature and ends with every theme in one feature with a closed reason; wave 7 also builds the tasks and ends with one task per person and feature that has a story; wave 8 generates owner, feature and story files (was epic, feature and story). Wave names unchanged (the check compares them with REQ).
- Section 6, config: "Who owns what" gives features to the approver and each theme's feature to the run; seven new field rows (`features`, `features[].id`, `features[].name`, `features[].meaning`, `features[].themes`, `tasks`, `tasks.min_stories`); validation refuses a feature id `other` and a theme name in two features; `--amend-config` marks wave 3 onward stale for `features` and wave 7 onward for `tasks`; the example config gains one `features` entry.
- Section 7, Levels: rewritten to feature (theme group), task (one person's stories in one feature, one assignee, id `<feature id>-<person id>`, derived), theme (heading inside a task) and story, plus the owner file; "there is no level above the feature". New paragraph "Names in the published handoffs" (the old-to-new mapping, defined once: published per-owner epic = owner file; published per-person feature entry = theme heading inside a task, 33 entries over 19 themes in Iteration 4, a whole task only when the person has one theme in the feature; revision-3 theme-group epic = feature).
- Section 7, Order and lanes: the sort keys apply inside a theme of a task (was "inside a feature"); tasks inside an owner file and themes inside a task follow their best story (REQ 5.5's rule for features inside an epic, renamed).
- New section 7.2 "Features and tasks": the theme-to-feature rule with its closed reasons table (`listed`, `meaning`, `none`), what `check buckets` verifies, the task derivation (MAP-25), shared features and shared themes (reusing the existing split rules), tiny tasks (`tasks.min_stories`), the two new ruling kinds (`feature`, `task-merge`) in a table, and what the approver sees.
- New section 7.3 "Worked example: Iteration 4": the 3c table, totals, the old-to-new mapping sentence, the tiny task sentence, and the derivation by `design-checks/derive_r3_example.py`.
- Section 8, verbs table: `check buckets` also checks one feature per theme with a closed reason; `build map` also writes the theme-to-feature record and the tasks with any `task-merge` proposals; `build handoffs` names the owner, feature and story files. No new verb (still 32).
- Section 8, `check map` paragraph: MAP-25 (task record) and MAP-26 (theme-to-feature record) defined, added by this design. `check handoffs` paragraph: HND-17 defined (the brief's seven assertions; "task story counts sum to the feature's" made exact for a merged story).
- Section 9, templates table: `buckets.md` checker names the two new fields; `epic.md` row replaced by `owner.md` (checker HND-6, HND-8, HND-17); `feature.md` checker adds HND-17. Class counts unchanged (7 A, 5 P plus 4 lists, 13 B; 25 templates). New paragraph "Owner, feature and story files": the paths `handoff/owners/<person id>.md` and `handoff/features/<feature id>.md`, what each holds, the story file's feature, task and theme line, and the overview's columns.
- Section 10, gates: G8 now MAP-1 to MAP-26; G9 now HND-1 to HND-17.
- Section 11: `PLAN.md` sections 4 and 6 also carry the tasks and each theme's feature, reason and suggested additions; the per-owner overview is a table by feature, task, theme and story (was epic, feature, story); the approval brief's plan part shows the theme-to-feature table, Other, suggested additions to `features[].themes`, the task list per person, shared themes with their split rule, and task-merge proposals; the published handoff holds `owners/` and `features/` (was `epics/`); the move addendum holds one owner file per affected person; "Never written" points to 11.3.
- New section 11.3 "The ClickUp mirror, recorded and not written": feature = parent item (no assignee, no time); task = subtask (one assignee, due on the iteration's last day, status to done as stories close, time logged, themes as headings with stories, one acceptance line); themes and stories are never items; a merged task is no item; Iteration 4 = 5 feature items and 12 task items, 17 in all.
- Section 14, tests: `test_config.py` adds the two feature refusals; `test_rulings.py` adds the two new ruling kinds; `test_checks_cards_buckets_links.py` adds the theme-to-feature checks; `test_map.py` adds the task derivation and merge cases (HND-17 is covered by "every HND check" of `test_handoffs.py`). The design-check paragraph says what DV9 adds and removes (45 config fields, HND-17, `owner.md` in, `epic.md` out, the removal printed) and describes the new epic-word check.
- Section 15, increments: I-1 builds the features and tasks of section 7.2 (fields, derivation, MAP-25, MAP-26, the two ruling kinds, the brief's table); I-3 builds the owner, feature and story generators (was epic, feature and story) and HND-17.
- Section 16: M33 row reads "story and owner files (REQ's epic files, D22)"; contradiction 13 settled as owner, feature and story files, a feature being a theme group with one section per task, no epic level (sections 7, 9, 11).
- Section 17: the question-sources line adds "Q21 comes from D22 (revision 3)"; Q19's "the epic's lead" now names the lead of the person's published epic file (an owner file, D22); new Q21 "Writing the ClickUp mirror" (Research, Overview, Recommendation: yes as a later increment after I-3, generated from the feature files' task sections, never without the same approval line, not part of I-1 to I-3); new decision 12 with its Yes and No lines; the decisions intro says 12 was added by revision 3.
- Section 19: one clause says section 11.3 only records the ClickUp mirror (Q21), so "does not plan ClickUp writes" stays true.
- After reading the regenerated `r3-example.md`: `features[].id` widened from at most 24 to at most 48 characters (the example's ids reach 37, `developer-tooling-release-and-harness`); 7.3 says its theme names are shortened from the published titles; section 7 Levels says the Pipeline rule's older sense of "feature" (an issue that is not a bug) is not the level.

## New ids

- D22 (decision: levels feature, task, theme, story; no epic level; owner file). Next free after D21, confirmed.
- DV9 (errata: REQ's per-owner epic and the first revision-3 theme-group epic both superseded). Next free after DV8, confirmed.
- Q21 (should a later increment write the ClickUp mirror, and from which file). Next free after Q20, confirmed. Decision 12 added to "Decisions that belong to the person" for it.
- HND-17 (level assertions in `check handoffs`). REQ 7.7 ends at HND-15, the design had HND-16.
- MAP-25 (task derivation record in `map.json`) and MAP-26 (theme-to-feature record). REQ 7.6 ends at MAP-24.
- Config fields: `features`, `features[].id`, `features[].name`, `features[].meaning`, `features[].themes`, `tasks`, `tasks.min_stories` (38 + 7 = 45, as the check script prints).
- Ruling kinds: `feature`, `task-merge` (closed theme-to-feature reasons `listed`, `meaning`, `none`, `approver-choice`; task-merge reason `small-task`).
- Templates: `owner.md` added, `epic.md` removed, `feature.md` redefined; count stays 25 (check script: REQ 25, expected 25).
- New subsections: 7.2 Features and tasks; 7.3 Worked example: Iteration 4; 11.3 The ClickUp mirror, recorded and not written.
- No new verb (32), no new code (36), no new gate (14), no new wave (15).

## Choices made where the brief left a choice

- `features[]` versus `areas[]`: `areas[]` is `{id, owner, meaning, title_words}`, a subject one active person owns, and section 6 says themes belong to the run, not the config. It holds no theme names and is person based, so a feature cannot be a field of it without loss. Used the new list `features` (field name `features` in the table, as the check script needs the bare name in backticks).
- How `listed` is "prefilled by the driver": theme names are written by the merge worker, so the driver cannot prefill per theme. Chosen: `prepare merge` pastes the `features` list into the prompt and the stub; a theme whose name is listed has its feature fixed by the list, and `check buckets` refuses any other value, so the worker has no choice. The prompt also shows listed names so a recurring theme keeps its name.
- Tiny-task host: the brief's "feature with the most themes in common" can never pick, because a theme belongs to exactly one feature, so two tasks of one person never share a theme. Chosen and stated in 7.2: the same person's largest task (most stories; ties by `features` order, `other` last); a task that is itself the largest is never proposed; merges only within one person. In the example both of Clay's tiny tasks would go to Worker safety and review quality (21).
- Merge record: each story keeps its feature id in `map.json`; the host task has `merged_from`; the merged task's feature file keeps a People-line pointer to the host; counts add up per feature (stories wherever listed) and in total. HND-17's "task story counts sum to the feature's" says a merged story counts in its own feature, not its host's.
- Where the "suggested additions to `features[].themes`" are offered: the brief says "in the result", but the result block has exactly nine keys (REQ 12.4) and `escalations` is for items waiting on a person. Chosen: the approval brief and `PLAN.md` section 6.
- Resume point after a `feature` or `task-merge` ruling: wave 7 (assignment does not read features). `--amend-config`: `features` marks wave 3 onward (the listed check is in `check buckets`), `tasks` wave 7 onward.
- `goal` ruling (REQ 7.9, keyed by epic): keyed by person id and shown in the owner file and the brief (DV9).
- Order: REQ 5.5's "features inside an epic follow their best story" reused as "tasks inside an owner file, and themes inside a task, follow their best story"; the sort keys apply inside a theme of a task.
- Shared themes reuse the existing split reasons (rules 1 to 5 or 7, or a theme owner lacking access or capability, as `assignment.tsv` records them); no synonyms added. A feature shared by several people needs no reason.
- Decision 12 added for Q21, since whether to write ClickUp is the owner's call; the brief did not forbid it and every other open question with a person's choice has a decision line.
- Feature id pattern `^[a-z][a-z0-9-]{0,47}$` so the regenerated example's ids (up to 37 characters) are valid.
- Example config: one `features` entry added; `tasks` left at its default (omitted).
- Check script: MAP ids and ruling kinds are not tracked by the script, so per the brief no map ids or ruling kinds were added to `added-by-design.json` and no new MAP or ruling check was written.
- The stale-number grep `19 features\|33 tasks\|52` still finds 4 lines, all pre-existing and unrelated to revision 3b ("52 blocking findings", "line 52" twice, "152 open issues" and "52 Project items" on one line); the backup `review-r2/design-spec-before-r3.md` has the same hits (compared with diff). No "19 features", "33 tasks" or "52 ClickUp" text exists.

## Check script and added-by-design.json changes

- `added-by-design.json`: note updated (DV9, D22, what removed_templates means); `config_fields` gains the seven names; `hnd_ids` gains `HND-17`; new keys `templates: ["owner.md"]` and `removed_templates: ["epic.md"]`.
- `check_design_vs_requirements.py`: docstring describes the new keys and the epic-word check. The template check now expects REQ's templates plus `templates` minus `removed_templates`, prints REQ count, added, removed and expected in its detail, and fails if a removed name is still a row (first cell) of section 9's table or is not a REQ template. New check: every design line containing "epic" (any case) must also contain one of `D22`, `DV9`, `superseded`, `published`, `Iteration 3`, `Iteration 4`, `REQ`; offending lines are listed. No existing check weakened (the old template check is the new one with a larger expected set rule; the generic "every added name appears" loop now also covers `owner.md` and `epic.md`, which D22 and section 9 name).
- Paired negative run (temp copy under /tmp, removed after): a design with an `epic.md` row restored in section 9 and an unlabelled line "An epic file per person." made both new checks FAIL, naming `epic.md` and the two lines.

## Final check output

Command: `cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` (run after the last edit).

```
| sections 1 to 19 in order | PASS | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19] |
| waves: same numbers and names | PASS | REQ 15 design 15; differ: [] |
| verbs of REQ 7.5 plus added all named in design section 8 | PASS | 32 verbs; missing [] |
| templates of REQ 8.2 plus added minus removed all named in design section 9; no removed one is a row there | PASS | REQ 25; added ['owner.md']; removed ['epic.md']; expected 25; missing []; removed but still a row []; removed but not in REQ [] |
| gates G1 to G14: same ids and names | PASS | REQ 14 design 14; differ [] |
| error codes: REQ 12.3 (35) plus added equal design section 12, 36 in all | PASS | REQ 35 added 1 design 36; only expected []; only design [] |
| every code named anywhere in the design is one of the 36 | PASS | unknown [] |
| config fields of REQ 4.2 plus added all named in design section 6 | PASS | 45 fields; missing [] |
| highest HND id in the design equals REQ 7.7 plus added | PASS | REQ plus added max 17; design max 17 |
| added data files listed in design section 9 | PASS | missing [] |
| every name of added-by-design.json appears in the design | PASS | missing [] |
| every [REQ n.n] pointer is a heading of REQ | PASS | [] |
| every line with the word epic also names D22, DV9, superseded, published, Iteration 3, Iteration 4 or REQ | PASS | offending [] |
| no em or en dash | PASS |  |
| no placeholder marker or incomplete status | PASS |  |
| Grounding line present | PASS |  |

Result: PASS
```

`grep -n -i epic design-spec.md` lines: 3, 54, 68, 82, 272, 374, 448, 532, 816, 895, 914, 1030. Each is an allowed line: line 3 (review state, D22 and DV9), 54 (D22 row), 68 (DV9 bullet), 82 (DV9 errata row), 272 (published-name mapping), 374 (worked example, published files of Iteration 4), 448 (HND-17, D22), 532 (owner and feature files, D22, DV9), 816 (design-check paragraph, D22), 895 (M33 row, REQ and D22), 914 (contradiction 13, REQ and superseded), 1030 (Q19, published, D22).

`grep -n -i '19 features\|33 tasks\|52' design-spec.md`: 4 lines (25, 319, 822, 1024), all pre-existing and not revision 3b numbers; identical hits in `review-r2/design-spec-before-r3.md`.

Worked example against the regenerated `r3-example.md` (read at the end of this run; it now states "Revision 3c", 33 entries, 19 themes, 5 features, 12 tasks, 129 stories, 17 ClickUp items): every number in design section 7.3 and 11.3 equals it (feature counts 40, 28, 34, 21, 6; Ryan 4 tasks 45 stories, Clay 5 and 60, William 3 and 24; every cell of the person table; all themes `listed`, none in Other; Clay's two tasks under 3 stories marked tiny).

Not verified: nothing was built, and the design has had no fresh review of revision 3c (line 3 says so).

## 3d

Brief: review-r3/revise-brief-3d.md (addendum to 3c; 3d wins where they disagree). Read: Clay's brief IronFlow .dev/research/release-planning-20261127/briefs/iteration-planning-skill-revision-3d.md and the sample `/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-4-20261210-preview.md` (its `.json` exists beside it; neither copied into the design). The 3c-form ClickUp subsection 11.3, Q21 and decision 12 were already written, so they are rewritten below. Files edited for 3d: design-spec.md and this log only (no config field, no new check name).

- Point 1, repository side keeps full detail: new paragraph "Full detail on the repository side" in section 7 right after the Levels and published-names paragraphs (everything for the repository side keeps its full granular content; revision 3 changes only the structure; no template or content rule shortened; only the ClickUp items are short). The same statement appears once in section 11.3 (below). Section 9's M33 paragraph now says the general steps live once in `next-steps.md` and once in the owner file for the lead (REQ 8.3's "epic file" renamed), and that M33 sets no line or byte limit on a generated file, so revision 3 lowers none and needs none raised; task sections repeat only story rows. Checked: no edit of revision 3 removed content from any repository-side template row or content rule (the `epic.md` row became `owner.md` with the same contents plus the task list; `feature.md` gained task sections; `overview.md` gained columns; the section 16 M33 row only renames the file kind).
- Point 2, ClickUp items short and plain, and only they: section 11.3 rewritten and retitled "The ClickUp items, recorded and not written". It now says no push is designed (Q21), repeats once that the repository side keeps its full content and that the short form is for ClickUp only, generated from the feature files and never replacing them. Items: one parent per feature (no assignee, no time), one subtask per task (one assignee, time logged on it), one due date for the whole iteration (its last day) on every item, themes and stories never items, a merged task no item. Text of each item: 2 to 3 sentences of what and why without jargon; the line that all instructions, results and discussion are on the linked GitHub issues; the issue list with cleaned titles and links; 2 to 3 acceptance lines; the last line on where time is logged (task: on this task; parent: on the person tasks). Fields: tags `ai`, `internal` and `story` (parent) or `subtask` (task), priority high, status to do, Department AI, one assignee per task. Removed from the 3c form: "status moving to done as its stories close", the per-theme headings with size and start rule in the description, and the single "closed or carried over" acceptance line (the description is now the short form). Iteration 4 count kept: 5 + 12 = 17.
- Point 3, reference sample: a "A worked preview" paragraph in 11.3 names the preview path (and its `.json`), says it is an example of the shape only and that the design does not copy its wording.
- Choice: which items carry `story` and which `subtask` was read from the preview's JSON (`item_type` and `tags`: parent `story`, subtask `subtask`; due date on both). The design adds that this ClickUp `story` tag is not the story level.
- Choice: on a parent item the "list of those GitHub issues" names its tasks with person and issue count instead of repeating every issue, so each issue is listed once (on its task), as the preview's parents do. Noted here because the brief's wording ("each item's text ... the list of those GitHub issues") could also be read as repeating the issues on the parent.
- Worked example ClickUp line (section 7.3 totals): now "in ClickUp that would be 17 short items, 5 feature items and 12 task items, if they were ever built (section 11.3 and the worked preview it names; Q21), while the repository files keep their full detail" (was "the ClickUp mirror would hold 17 items").
- Point 4, Q21 replaced: retitled "At the end of its run, should the skill also build the ClickUp items and push them?". Research quotes Clay's 3d words and records that it is a "maybe", not a yes, so no push is designed. Overview lists the four things that would have to be true first: (a) a preview file the owner approves; (b) a separate, explicit push approval line, never the plan approval; (c) a receipt file written after the push listing what was created; (d) no duplicate creation on a re-run (the re-run reads the receipt and creates nothing already there). Recommendation: keep it out of I-1 to I-3; the skill still writes nothing to ClickUp; if built later, preview first, push second. Decision 12 rewritten to the same question with "maybe" recorded and Yes/No lines matching (a) to (d).
- Other wording made consistent with 3d: section 7.2 tiny tasks ("the ClickUp items of section 11.3 would list those stories on the host task's item"), section 11 "Never written" ("records the shape of the ClickUp items a later increment might build and push (Q21); this version writes none"), section 19 ("only records the shape of the ClickUp items, and no push is designed"), line 3 review state (briefs 3c and 3d). No text says "ClickUp mirror" or "status moving to done" any more (grep count 0).
- Unchanged by 3d: D20 (ClickUp stays a non-goal), D22's Q column (Q21), every config field, check and count.

### 3d final check output

Same command, run after the last 3d edit: `Result: PASS`, every row PASS, with the same details as the 3c run above (32 verbs; templates REQ 25, added owner.md, removed epic.md, expected 25; 36 codes; 45 config fields; HND max 17; epic-word check offending []).

`grep -n -i epic design-spec.md` lines after 3d: 3, 54, 68, 82, 272, 376, 450, 534, 826, 905, 924, 1040 (the same twelve allowed lines as in 3c, moved down by the 3d paragraphs). `grep -i '19 features\|33 tasks\|52'` hits are identical to the backup `review-r2/design-spec-before-r3.md` (diff empty).

Not verified: nothing was built, and revisions 3c and 3d have had no fresh review (line 3 says so).

## 3e

Brief: review-r3/revise-brief-3e.md (the owner's decisions of 10 Dec 2026 after `result-r3.md`: follow-ups M-1, M-2 and M-4 of `review-r3/review-r3-1.md`, and the nested ClickUp skill). Starting point: design-spec.md as left by the review-r3 fix cycle (`review-r3/fix-log-r3-1.md`; 1154 lines, modified 22:24 UTC), re-read before every edit, since it changed after the 3d edits. Files edited: design-spec.md, design-checks/added-by-design.json, this log. The check script needed no change (it reads config fields from `added-by-design.json`).

### Changes

- M-1, task id uniqueness: section 6 validation refuses two different (feature id, person id) pairs, over `features` plus the fixed `other` and `people[]`, whose joined task id is the same, with the example `a-b` + `c` and `a` + `b-c` (`E-ITER-CONFIG-INVALID`, as every refusal in that list); MAP-25 now says the id is unique because of that rule; `test_config.py` gains the colliding pair and the `other` variant, each beside a passing case.
- M-2, "epic" ban in HND-17: narrowed to file kinds, folder names and level labels the generator writes from its own templates; quoted issue titles, theme names and other text copied from GitHub are not checked. The name-check script's epic-word rule for the design file is unchanged.
- Config `clickup_skill`: new row at the end of section 6's field table (string, default `iteration-clickup`, `none` or `^[a-z][a-z0-9-]{0,63}$`; the skill names the nested skill only through this field); validation refuses a value outside the pattern; `--amend-config` marks only wave 13 stale for it; `test_config.py` covers a bad value beside `none` and the default. The example config omits it (the default applies).
- Field count: section 14's design-check paragraph now says revision 3e adds `clickup_skill` (46 fields in all); the sentence was reordered so HND-17 and the templates stay attributed to DV9. No other written count of config fields exists in the design (grep for 45 found only "Ryan 45 stories").
- `allowed-tools` (section 3) and R11 (section 13) gain `Skill`, used only for wave 13's one call named by `clickup_skill`. Needed because the skill's tool list had no way to invoke another skill (`Task` starts only `iterplan-worker`, D8); see "Choices and deviations".
- Wave 13 row (section 5): it calls the ClickUp skill unless `clickup_skill` is `none`, then closes the record and prints the block; it ends when the record holds one ClickUp line and says `Status: complete`. Wave name unchanged.
- Section 12: new paragraph "Wave 13 and the ClickUp skill" (also described in `refs/return-contract.md`): the owner's decision and the nested skill's design folder `.dev/brainstorms/20261210-iteration-clickup-skill/` with its `result.md` as the place; when the call happens; how (installed command file first, project copy second, then `/sc:<value>` with the Skill tool, passing the run directory and the iteration id); what is read back (only its `return-contract.yaml`, status and report path, into one record line); the ClickUp wait (one `escalations` entry "ClickUp preview waits for the owner" with the resume command, `next` names it, outcome `partial`; not one of the four waits, no gate); the skip path ("ClickUp: not called (<reason>)", run still complete and valid, no gate fails, the person may run `/sc:<value>` later); this skill never writes ClickUp, the called skill is the only writer with its own approvals and receipt. One sentence says the result block keeps its nine keys.
- Section 1: "What it does" ends with the call at the close and the skip path; "What is configured" names the ClickUp skill to call; "What it never does" says "write to ClickUp itself", only the separate skill does.
- D20: ClickUp writes stay a non-goal of the planning skill; the separate skill named by `clickup_skill` writes them under its own approvals.
- M-4 and section 11.3: retitled "The ClickUp items, built by a separate skill"; its opening says this skill writes nothing to ClickUp (ClickUp stays a non-goal of the planning skill), the owner decided a separate skill called at wave 13 through `clickup_skill` builds and pushes the items under its own approval lines and receipt, and is the only ClickUp writer. The Fields paragraph gains the M-4 sentence: a task's status starts at to do and moves to done when every linked issue is closed or carried over with a note (brief 3b), a write after the first push made by the separate skill's rollover step, never by this skill. The preview paragraph says the separate skill writes its own text.
- Section 7.3 totals: "the separate ClickUp skill would build 17 short items" (was "if they were ever built"). Section 11 "Never written": this skill writes nothing to ClickUp; the separate skill it calls at wave 13 is the only writer. Section 19: ClickUp stays a non-goal of the planning skill; this design only names the parameter and the wave 13 call; the separate skill builds and pushes under its own approvals.
- Q21 and decision 12: Q21 keeps its title, Research (plus one sentence that the owner answered it later the same day) and Overview; its Recommendation is replaced by "Decision (Clay, 10 December 2026, relayed by the coordinator after the second review of revision 3)": yes, as a separate nested skill `iteration-clickup` (`/sc:iteration-clickup`) beside this skill, which builds the items, reviews the plan against the previous iteration and closes or reassigns matching tasks; conditions (a) to (d) become its own rules in its own document (`.dev/brainstorms/20261210-iteration-clickup-skill/`, its `result.md`); this design's part is only `clickup_skill` and the wave 13 call with its skip path, built in I-3; the nested skill is its own build. Decision 12 removed from "Decisions that belong to the person" and replaced by a decided line under the list (who and when); the list intro now says 9 to 11 were added by revision 2 (eleven decisions). The question-sources line says Q21 was answered in revision 3e and that Q21 carries the owner's Decision instead of a Recommendation.
- Section 15: the I-3 row builds the wave 13 call and its skip path (the nested skill is its own build, not in I-1 to I-3); "What an unbuilt wave reports" says that until I-3 the loader accepts `clickup_skill` and wave 13 writes "ClickUp: not called (not built in this version)", which changes no outcome.
- Section 14: `test_iteration_plan_return_contract.py` gains the wave 13 cases (fake called skill: `none`, not installed, failed call each leave the "not called" line and the outcome unchanged; a preview wait adds exactly one escalation; each beside a passing case).
- Line 3: one sentence that revision 3e is applied (M-1, M-2, M-4 applied, M-3 still a follow-up candidate, the nested ClickUp skill; brief path), changes no safety text, and has had no new review.
- Not changed: Q2 and Q3 of the coordinator's relay (keep `features`; keep the largest-task rule with the default off) already match the design, so no text changed for them. No new code, verb, gate, wave, template, ruling kind or check id.

### New names

- Config field `clickup_skill` (added to `added-by-design.json` under `config_fields`; config fields now 46, as the check prints).
- `Skill` in the skill's `allowed-tools` (section 3, R11), used only for the wave 13 call.
- Section 12 paragraph "Wave 13 and the ClickUp skill"; section 11.3 retitled "The ClickUp items, built by a separate skill".
- Record lines "ClickUp: <status>, report <path>" and "ClickUp: not called (<reason>)"; escalation "ClickUp preview waits for the owner" (with `push` or `rollover` in place of `preview` for those waits).
- No new D, DV, Q, HND or MAP id.

### Choices and deviations

- Deviation, flagged for the team lead: the brief says wave 13 "lists it in the result block's `artifacts`", but the result block has no `artifacts` key: it has exactly nine keys (REQ 12.4: run, wave, outcome, plan, board, published, escalations, stop, next), pinned by `tests/skills/test_iteration_plan_return_contract.py` and rule R15. Adding a tenth key would change the skill's return contract and REQ 12.4 (a new departure), which the brief does not ask for by name. Chosen: keep nine keys; the called skill's status and report path go into the record's one ClickUp line, a ClickUp wait shows as its one `escalations` entry with `next` naming the resume command, and section 12 says so in one sentence. If an `artifacts` key is wanted, that is a return-contract change (REQ 12.4, R15, the return-contract test, the result template) to decide separately.
- Consequence stated, not invented: by REQ 12.4 a non-empty `escalations` makes the outcome `partial`, so a run whose ClickUp skill stops at its preview wait ends `partial`; the skip path ("not called") leaves the outcome as it was.
- Order inside wave 13: the brief says the call happens "after the record says complete and before the result block is printed". REQ 8.2 has the record's first line flip last (`status --final`), so the design calls the skill once every end check up to wave 12 holds (the plan is final and the call cannot change it), writes the ClickUp line, then flips the record and prints the block. Same intent, without breaking the "flips last" rule.
- `Skill` added to `allowed-tools`: the brief requires the skill to invoke another skill by the parameter's value; the tool list had `Task` only for `iterplan-worker` (D8) and explicitly "No `Skill`", so without it the call could not happen. Its use is limited to the one call.
- Installed check before the call: installed command file `~/.claude/commands/sc/<value>.md` first, project copy `.claude/commands/sc/<value>.md` second (the dual-surface lookup rule). Where the called skill writes its `return-contract.yaml` is left to its own design.
- `clickup_skill` pattern `^[a-z][a-z0-9-]{0,63}$` or `none`; a bad value is `E-ITER-CONFIG-INVALID`; `--amend-config` marks only wave 13 stale for it.
- M-1 test names the colliding example and the `other` variant; MAP-25 states uniqueness rests on the loader rule.
- M-2: the check script's epic-word rule for the design file is unchanged, as the brief says.
- No backup copy of the design was written before 3e (the brief allows edits to three files only); this section lists every change.

### 3e final check output

Command: `cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` (run after the last 3e edit).

```
| sections 1 to 19 in order | PASS | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19] |
| waves: same numbers and names | PASS | REQ 15 design 15; differ: [] |
| verbs of REQ 7.5 plus added all named in design section 8 | PASS | 32 verbs; missing [] |
| templates of REQ 8.2 plus added minus removed all named in design section 9; no removed one is a row there | PASS | REQ 25; added ['owner.md']; removed ['epic.md']; expected 25; missing []; removed but still a row []; removed but not in REQ [] |
| gates G1 to G14: same ids and names | PASS | REQ 14 design 14; differ [] |
| error codes: REQ 12.3 (35) plus added equal design section 12, 36 in all | PASS | REQ 35 added 1 design 36; only expected []; only design [] |
| every code named anywhere in the design is one of the 36 | PASS | unknown [] |
| config fields of REQ 4.2 plus added all named in design section 6 | PASS | 46 fields; missing [] |
| highest HND id in the design equals REQ 7.7 plus added | PASS | REQ plus added max 17; design max 17 |
| added data files listed in design section 9 | PASS | missing [] |
| every name of added-by-design.json appears in the design | PASS | missing [] |
| every [REQ n.n] pointer is a heading of REQ | PASS | [] |
| every line with the word epic also names D22, DV9, superseded, published, Iteration 3, Iteration 4 or REQ | PASS | offending [] |
| no em or en dash | PASS |  |
| no placeholder marker or incomplete status | PASS |  |
| Grounding line present | PASS |  |

Result: PASS
```

`grep -n -i epic design-spec.md` lines after 3e: 3, 54, 68, 82, 273, 377, 451, 535, 838, 917, 936, 1052; every one also names an allowed token (a filter for lines without one printed nothing). No "ClickUp mirror", "if they were ever built" or "might build and push" text remains; "decision 12" appears once, in the decided line ("it was decision 12 until revision 3e").

Not verified: nothing was built; the nested skill's design (`.dev/brainstorms/20261210-iteration-clickup-skill/`) has no `result.md` yet (the folder holds `seed-brief.md` and `brainstorm/`), so the design points to it by path only; no review has judged the 3e edits.
