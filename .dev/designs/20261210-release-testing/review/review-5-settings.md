# Review 5: issue settings, assignee question, group testing explanation

Reviewer: independent, read-only. Date: 2026-12-11.
Subject: `git diff HEAD` of design.md and summary.md in this folder.

## Scope checked

Only the uncommitted changes (`git diff HEAD`) of design.md (D4.1 to D4.6, sections 0, 1, 2, 5 D5.3, 12 items 14 to 16, 15 rows 35 to 37, 16 rows 20 to 24 and its heading, 17, 21) and summary.md (2b to 2d, 5, 6, 8 questions 20 to 24, 9). All checks were read-only and made on 11 Dec 2026:

- Code: `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` (constants, `ITEMS_QUERY`, `resolve_project`, `sync_project`, `prepare`, `main`), `refs/create.md`, `refs/labels.md`, `refs/prepare.md`, `templates/issue-feature-simple.md` and `issue-feature-complex.md`, `src/superclaude/cli/issue_watch/predicates.py`, `docs/designs/issue-watcher-status-pipelines.md`, `tests/skills/test_issue_prepare.py` (drift tests, test count), `src/superclaude/hooks/scripts/freshness-pre-edit.sh` and the D09 guide (worked example).
- GitHub: Project PVT_kwDODPJUp84Bo16j (fields, Iteration dates, workflows), the Projects linked to the repository, `gh api orgs/IronbellyOrg/issue-fields`, issue types, labels, collaborators, issues 1276 and 1301 (settings, audit framework text), `gh issue create --help` (gh 2.103.0).
- Team file: `design-spec.md` section 6 in the iteration-planning-skill worktree; `~/.config/superclaude/iteration-plan.json`; a search for a built reader.
- Internal consistency: counts, question numbers and wording, stop semantics, worked example, stale phrases, resume logic, and the two greps.

## Findings

### F1. Blocking (Decision: required behaviour). A rerun skips the parent's failed settings.

- Where: design.md:124 (D4.2 "One found, same `X` or no `--commit`: print `PARENT <P> X=<X> state=open`") against design.md:126 (settings given only on the "None found" branch); D4.5 "a failed set ... is a stop" (design.md:136); section 21 (design.md:626, "Every failed set stops the run"); summary.md:58 and question 24 (summary.md:172).
- Evidence: D4.2 gives the parent its settings only after it creates it. If one set fails it prints `UNSET parent ...` and exits 1, but the parent already exists and carries the lock marker. The next `open` finds it, takes the `state=open` branch, runs no settings step and exits 0. D4.3 repeats the settings call for every row on a rerun (design.md:130), but nothing does it for the parent. A grep for `UNSET parent`, `state=open` and "parent ... settings" finds no other step.
- Consequence: the owner's order (every setting on the parent too, a failed set is a stop) holds on the first run and is dropped on the rerun the text tells the person to make. The parent can stay without Priority, Complexity, Status, Iteration or assignee while the run goes on and the record is built on it. Fix: the `state=open` branch runs the same settings pass on the parent (the helper reads first and writes only the difference, `refs/prepare.md:58`) and exits 1 on an `UNSET`.

### F2. Blocking (Decision: required behaviour). `propose` runs `promote.sh check` first, so a resumed run is refused once the promotion has merged.

- Where: design.md:171 (D4.6 "(1) It runs `promote.sh check` first ... and it looks for an open parent whose body already holds the confirmed table"); design.md:53 (Wave 1 always calls `propose` first); design.md:48 ("The run is re-entrant"); design.md:70 (check line 3, `already_on_staging`); design.md:123 to 126 (`open` looks for the parent first and runs `check` only when none exists); design.md:174 ("a resumed run in another session reads the block and never asks again").
- Evidence: after the promotion pull request is merged, `X` is an ancestor of origin/staging, so check line 3 prints `REFUSE already_on_staging`. `propose` does the check before the parent lookup, so on any rerun after the merge (fix loop, interrupted row run, a second session) it stops at the refusal and never reaches `ASSIGNEES confirmed`. `open` was written to avoid exactly this; `propose` was not.
- Consequence: "never asks again" is false for the commonest resume point, and the central idea of the design (the open parent is the only state, a rerun finds its place) breaks at wave 1. Fix: `propose` looks for the candidate parent first with the D4.2 lookup, and runs `check` and asks only when none is found.

### F3. Medium. A false prerequisite: "a machine without the watcher's settings file cannot file the issues".

- Where: design.md:154 ("the Project comes from the watcher's settings file or the defaults file ... when none is found the Status line says `project not resolved` ... so a machine without that file cannot file the issues"); design.md:496 and summary.md:172 (question 24: "includes a machine with no settings file for the issue watcher, because the Project cannot be found there").
- Evidence: `resolve_project` (issue_prepare.py:600-632) takes the Project from the repository's linked Projects; with exactly one it is used with no file (lines 622-623). The defaults file only breaks a tie between several (624-625). `refs/prepare.md:61` lists the unresolved cases as none, several without a defaults entry, or a config naming another Project. Live: this repository has exactly one linked Project (number 2), and `~/.config/superclaude/` has no `issue-watch-defaults.json`.
- Consequence: nothing rests on it (the stop rule stands on the owner's order), but the owner reads a prerequisite that does not exist. Replace it with the real three cases.

### F4. Medium. `assignee_refused` is said to happen "before anything is filed", but the check sits in the helper that runs after filing.

- Where: design.md:142 (helper "refuses before any write (`assignee_refused`)"); design.md:173 (D4.6 "refused ... before anything is filed"); design.md:376 (item 14, `--assignee` "refuses a non-collaborator").
- Evidence: the helper is called per issue after `gh issue create` (D4.2 for the parent, D4.3 second pass for rows). `propose` lists `COLLAB` logins only when the team file is missing, and `open --assignees` is not said to validate the file. No step before the first `gh issue create` compares the owner's names with the collaborators.
- Consequence: a typo in the owner's "Change" answer is found after the parent and its lock exist, and with F1 may not be rechecked. Section 0 counts `assignee_refused` as a refusal token of `open`, which implies a check before writing. Add the collaborator check to `open --assignees` (one `gh api` list) and keep the helper's as the second line.

### F5. Medium. The helper exits 0 on a failed set and the design never says to read its lines.

- Where: design.md:154 ("which now is an `UNSET`"); the Read-back cells of the D4.5 table (design.md:140-149); item 14 (design.md:376, no exit-code change listed).
- Evidence: `main` returns `0 if report.issue_read else 1` (issue_prepare.py:926). A refused or unverified write only prints a `not set:` line and `prepare: partial` (module docstring lines 10-21; `refs/prepare.md:54`, "`partial` and `failed` never ... stop the run"). The six new flags do not change this.
- Consequence: an implementer who tests the helper's exit status, the natural reading of "a failed set is a stop", lets every failed set through, the silent skip the owner forbade. State in D4.5 that `file-tests.sh` turns each `not set:` line, or a `prepare:` result other than `complete`, into `UNSET ...` and exit 1, and test it with a fake helper output.

### F6. Medium. `Complex` rows will be audited against the complex template, not the 11-heading simple one.

- Where: design.md:132 (D4.4: the 1301 audit scores a row by its template family); design.md:145 (Complexity `Complex` for every `GnnC` row, every `human` row and the parent); summary.md 2c "Body shape" (guess of "about 100 of 100"); design.md:509 (the same guess in section 17).
- Evidence: issue 1301, step 1 (R1): "expects the matching `/sc:issue --create` template (simple for Complexity Simple, Medium or unknown, complex for Complex)". `issue-feature-complex.md` has 19 headings (Success Metrics, Architecture Impact, Dependencies, ..., Risks & Mitigation, Effort Estimate) and the marker `template=issue-feature-complex` (lines 3 to 98).
- Consequence: the owner's order is met to the letter and the "near 100" is flagged a guess, so nothing rests on it; but up to about 20 of the 50 issues contradict the stated purpose of D4.4. Either cap row Complexity at Medium, or write the expected score loss into section 17.

### F7. Medium. `propose` looks for the confirmed table without D4.2's author test.

- Where: design.md:171 (`propose` step 1) against design.md:123 (D4.2: title, candidate marker and `author.login` equals the running login, because the repository is public).
- Evidence: the repository is public (D4.2 says so), so a stranger can open an issue holding the `<!-- sc:release-testing assignees ... -->` text.
- Consequence: `propose` could print `ASSIGNEES confirmed`, so the owner is not asked, and `open` then finds no genuine parent and refuses `no_assignees`: a stuck run, not a loss, because `rows` reads its table from the parent that `open` returned. State that `propose` uses the D4.2 lookup.

### F8. Medium. The trigger label is kept off by a flag only, with no check that it is absent.

- Where: design.md:143 (Labels row), design.md:150 ("Left unset on purpose"), design.md:154 (`--no-label`), item 14 (design.md:376).
- Evidence: `issue_prepare.py` applies the trigger label by default (docstring line 11; `BUILTIN_TRIGGER_LABEL`, lines 74 and 379-384). The full call line for the settings pass is not written out anywhere, and the Labels read-back only tests that `enhancement` is present.
- Consequence: a row cannot be claimed while no trigger label exists (see Verified OK), but one call without `--no-label` puts it there. Not blocking, because the watcher also needs `Approved` after the label and an acting Status. Write the call line with `--no-label` (and `--no-assign` for an unassigned row) and make the read-back fail on the trigger label.

### F9. Medium. The Project add depends on an unobserved auto-add although `gh issue create --project` exists.

- Where: design.md:146 (Project row, "nothing is called"); design.md:509.
- Evidence: `gh issue create --help` (2.103.0) lists `-p, --project title`; the helper never adds an item (docstring). The sub-issue auto-add workflow is enabled (live), but its effect was observed only on issues 1276 and 1301, which are not sub-issues.
- Consequence: if auto-add does not fire for sub-issues, up to 49 rows end `UNSET project` and the stated fix is by hand. Consider `--project "Ironclaude - Development"` on the create call, with auto-add as the fallback. Follow-up only.

## Verified OK list

Existing code and issues:
- `issue_prepare.py`: 930 lines, `MAX_CALLS = 20` (line 64), standard library only, 46 tests (counted `def test_` in test_issue_prepare.py), assigns only `@me` (line 518), applies the trigger label by default (lines 74, 379-384), `--status backlog` writes only when Status is empty (already Backlog is `already`, another value is not moved; lines 819-823), `ITEMS_QUERY` reads only Status and Pipeline (lines 109-136), nothing in it writes Priority, Iteration or Complexity (grep), and no `iterationId` write exists anywhere in `src`. The drift test compares only the `Status` and `Pipeline` phrases (test_issue_prepare.py:789-793), so adding an Iteration read does not break it.
- `refs/create.md` and `refs/labels.md`: feature plus tests area gives type `Test`, mode label `enhancement`, Task never chosen by `--create`, the Complexity POST to `issue-field-values` and the read-back-by-option-name rule, the Priority rule set (create.md:92-99), and the wave structure (scout, judge with `E-DUPLICATE`, flags worker, drafting worker) behind D4.1.
- `templates/issue-feature-simple.md`: exactly 11 `##` headings (Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected, Related Issues/PRs, Priority, Fix approach, Test plan) and the closing marker at line 64, `<!-- sc:issue:create template=issue-feature-simple -->`.
- Watcher claim rules: a claim needs a trigger-label event (`approval_of`, predicates.py:391-396, `events_incomplete` without it), an `Approved` event after it, an assignee set of exactly the running login (301-313) and a Status among the six acting words (435-457); Ready and Implement need a Pipeline (`docs/designs/issue-watcher-status-pipelines.md:9,24`). So a row with no trigger label, no `Approved` and Status Backlog can never be claimed; the sentence is true (it is stronger than needed, which is fine).
- Issue 1301: audit framework v1, rule R1 text, F grades 18 (#1269) and 29 (#1270), D3 minus 2 per renamed heading, D5 3 points for the marker or title prefix.
- Board and repository, read live: Project 2 "Ironclaude - Development"; Status has 10 options including Backlog; the Project's own `Priority` has no options; Iteration 4 runs 2026-12-07 for 14 days (7 to 20 Dec), Iteration 5 starts 21 Dec, Iterations 1 to 3 completed; seven enabled workflows (the three named are among them); organization fields Priority (Urgent, High, Medium, Low), Complexity (Simple, Medium, Complex), Effort, Start date, Target date, Approved; issue types Task, Bug, Feature, Test, Command; labels `enhancement`, `bug`, `issue-watch:trigger` exist; 11 collaborators, 6 with push (ironbelly, clayphi, IB-Lea, IB-JonathanB, swill-ib, BrunoCG-IB, the names summary.md lists); issue 1276 is Feature, `enhancement`, Complexity Medium, Backlog in Project 2, no Iteration, no Pipeline, no assignee; gh 2.103.0 `issue create` has `--type` and `--parent`.
- Team file against design-spec.md section 6: default path, the pointer form `{"schema": "iteration-plan-pointer/1", "config_path": ...}` followed one level, the schema `iteration-plan/1`, `repositories[].key` and `.repo`, the `people[]` fields including `access` keyed by repository key (not repo name), `share`, `status` (`active`, `leaving`, `left`), `role: approver`, `capabilities`, and `areas[].title_words`. The reader `scripts/lib/config.py` is not built (no iteration skill or reader under `src/` in either worktree) and `~/.config/superclaude/iteration-plan.json` is absent.

Internal consistency:
- Section 0 counts: script subcommands 3 (promote) + 3 (file-tests: propose, open, rows) + 4 (record) = 10; 2 command flags (`--commit`, `--team`); refusal tokens 10 + 2 (`no_assignees`, `assignee_refused`) = 12 named. Heading "12 added" = questions 13 to 24. Questions 20 to 24 carry the same topic and answer in design section 16 (design.md:492-496) and summary section 8 (summary.md:168-172); rows 35 to 37 of section 15 and items 14 to 16 of section 12 are numbered and cross-referenced correctly. design.md is 171,503 bytes and 626 lines (summary says about 172 KB and about 625 lines).
- Stale-phrase search (assignee is the session's login, "no labels", closing marker not copied, a set failure as `partial` or non-fatal): none left in the new text. The only hits are history sentences (summary.md:54) and `/sc:closeout`'s own `partial`. D4.3, D4.5, D4.6, section 21 and the summary agree that a failed set is `UNSET`, exit 1, no row runs.
- The D4.5 table covers every setting the owner listed: type, assignee, Priority, Complexity, Project, Status, Iteration, labels, parent link, body with both markers; each has a value, a setting step, a read-back and a failure meaning.
- Worked example (summary 2d): G15 is "Freshness hooks (8 hooks)" (design.md:200), complexity Medium follows the proposal rule (group has Tier B steps), the title form matches D4.3, `RESULT <row> <40-hex> PASS|FAIL|SKIP` and `FINDING Blocking Safety` match D6.1, D09 Step 5 and its `FRESHNESS BLOCK: You have not Read ...` line and `exit=2` exist (`freshness-pre-edit.sh:127,139`, guide lines 116-124, 486). "8 groups need all their text" matches the eight "all" rows (G04, G05, G07, G08, G11, G13, G14, G16).
- Greps: the em dash and en dash count is 0 in design.md and summary.md; `grep -nE '\b(integration|master)\b'` prints nothing in both.
- D4.2 compatibility: the parent stays the lock, and its author filter uses the running login (`author.login`), not the assignee, so assigning the parent to someone else does not change the lookup.
- Missing team file: `TEAM missing` and `TEAM invalid` lead to the `COLLAB` list and a question that asks for names; an unattended run files nothing; `propose` before the parent exists is fine on a first run (check does not need a parent, design.md:64-77).

## Follow-up candidates (Medium)

F3 to F9 above, in order of value: F5 (parse the helper's lines, not its exit code), F4 (collaborator check before the first create), F7 (author filter in `propose`), F8 (trigger-label-absent read-back and the full call line), F6 (Complexity versus audit template), F9 (`--project` on create), F3 (wrong prerequisite text).

## Notes

- design.md:48 still reads `/sc:release-testing [--commit <sha>]` and "there is no second confirmation"; section 0 and D4.6 now give two flags and a question to the owner before filing.
- summary.md:9 says "three scripts of about 600 lines"; design.md section 0 says about 650 and the section 1 budgets add to 670 (150 + 260 + 260).
- D4.3 (design.md:130) says "one membership read is enough"; D4.5 and summary 2c say "up to 3 reads".
- The create template's heading is `## Components Affected (from `/sc:analyze`)` (template line 27), so the cell name `Components Affected` alone is not the template's heading; the pytest of item 15 should read the full heading text.
- A `human` row (and any row the owner leaves "Unassigned") has no assignee, while D4.5's heading says "none is left empty" and gives no `UNSET` for it. State it as the one allowed empty setting. D5.3 gives a `complexity` cell per row while D4.5 overrides it to `Complex` for `human` rows; say which wins.
- `refs/prepare.md:9` limits the helper's flags to a person's typed token or the owner's yes that names the issue and the values; `refs/prepare.md:58,73` say the helper never removes an assignee. D4.5 relies on "the owner's own run" as the yes (a stated choice) and makes `--assignee` an exact set, which changes the helper's documented guarantee; item 14 lists the `refs/prepare.md` edit and should name these lines.
- `areas[].owner` in the team file is a person id, not a login (design-spec.md:217); `propose` must map it through `people[].id` to `login`. D4.6 does not say so.
- The text does not say how `file-tests.sh` finds `issue_prepare.py` (installed `~/.claude/skills/sc-issue-protocol/scripts/` first, then the project `.claude/` copy, per the repo rule on installed primitives) or what happens with an older installed copy that lacks the new flags (argparse exit 2).
- summary.md section 9 was not extended for the new unchecked items (the Complexity, Priority and Iteration writes, the team-file rule, sub-issue auto-add); they are in summary 2c "Not checked" and design section 17, and section 9 points to section 17.
- Priority reading: `High` for every non-safety row rests on "other work is blocked" (the release) and `Urgent` for safety rows on "a broken release or gate"; a reasonable reading, but each row's reason line should say so, since the rule's `Medium` ("a planned feature") is the other candidate.

Verdict: FAIL (2 blocking)
