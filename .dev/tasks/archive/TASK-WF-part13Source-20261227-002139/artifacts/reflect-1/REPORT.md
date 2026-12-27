# Reflect report (mode pre): plan TASK-WF-part13Source-20261227-002139

```yaml
contract_version: 1.9.0
status: success   # the debate converged (7 of 7 points with the same grade from both sides, no serious open item from the fault-finder) and the evidence validator ran; the verdict on the plan is PASS
mode: pre
tier_reached: 2
confidence_calibrated: 0.82   # blind calibration of the Tier 1 card; per-finding scores of the two reviewer cards are in panel/cards
citations_total: 47
citations_revalidated: 47
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread   # the evidence validator re-read all 47 citations (31 of the findings, 16 inferred rows): 47 supported, 0 dropped; it narrowed three statements (N5, N8, one coverage sentence), applied before publication
coverage_degraded: parsed-sparse
```

Plan: `.dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md`
Source: `.dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md`

Simple plan: no (stated by the coordinator of this run from `remediate.py complexity`).

## In plain words

Background: This is the first review of the amended work plan for issue 1766, part 13, before any code is written. The plan stops the installer from switching on and installing the plugin Understand-Anything by default. It deletes one line of the shipped settings defaults and keeps the plugin's pinned catalog entry, so a user can still switch the plugin on by hand. It changes how the installer builds its list of plugins to install, so that a plugin a user switched on by hand is still installed at its pinned commit. It removes one entry of a rename table that can no longer apply, and updates the installation guide and the changelog. Two reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed for the review itself. The verdict is PASS with no blocking finding. The workflow repairs the three Medium findings on a copy of the plan in one separate pass and has the result reviewed once more, without asking anyone. Three points stay with the coordinator and are asked with the plan, not here. First, whether the change to the installer's work list is accepted. Yes: the plan stands. No: the requirement that a hand-switched copy is installed at the pin cannot be met by this plan, and Step C of Task 1 with its tests must be redone. Second, whether the catalog's description line, which says "installs by default", may be reworded although only line 41 of that file may change. Third, whether the lapsed real-install check leaves the pin of this plugin unverified on a real machine.
Risks: Nobody ran a test or the installer; every prediction here comes from reading the code. What the real `claude` program does for an uninstall, and whether it installs at the pinned commit, comes from documentation. Which model each reviewer really ran on is not known, so the two reviews are not claimed to be independent.

## Verdict

PASS (merged verdict, adversarial merge, 7 of 7 debated points with the same grade from both sides; judge: the orchestrating session). Tier 2 ran because the blind calibration of the first-pass card was 0.82, under 0.85, and because the source has no requirement ids the parser recognises (0 parsed, 16 inferred), which forbids a Tier 1 stop. 0 blocking findings, 3 medium findings, 8 notes.

## Coverage

- Parsed requirements: none (the source numbers its deliverables 1 to 5 and has no requirement ids), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: 16; the text matcher mapped 14 (`coverage_pct_union` 0.875). The two unmatched rows were read by hand in the first-pass card (`reflection-card.yaml`): INF-001 (the risk line: the installer must not delete a plugin a user may want; the browser pin stays) is carried in the plan's Constraints (plan lines 22 and 25), and INF-015 (nothing rests on the unverified claim) at plan line 24.
- Reviewer 2 pointed out that this table has no row for the source's last two sections (part 10 merged first; not in parallel with another part). That is true of this review's record (N2); both are orders to whoever schedules the work, and no text of the plan changes.
- Deliverables 2 to 5, acceptance checks 1, 2, 4 and 5 and points 1, 3 and 4 of the coordinator's amendment each have a task; point 2 (the catalog-keeping task is dropped, no new mechanism) is carried by plan line 21 under Constraints. Deliverable 1 and acceptance check 3 are replaced by the amendment in the source itself.
- The change to the installer's work list (plan lines 23 and 55) is not one of the deliverables. The source names it as needed for point 3 of the amendment (source line 40) and the plan states it for the coordinator's approval.
- Machine-readable merged findings of the debate: `adversarial/merged-verdict.yaml` (M1 to M3, N1 to N8). Panel artifacts: `panel/`. Reviewers: sonnet alias (analyzer), haiku alias (qa); see Grounding notes.

## Findings (after the debate)

### Blocking

None.

### Medium (warning)

- **M1. Medium: the guide task keeps a clause that assumes a pinned copy the reader may not have.** The guide has a paragraph on removing the old, unpinned copy of the plugin. The plan rewrites it and says to keep the existing sentences on what the removal command removes and what it does not touch. One of those sentences says a leftover file is one "which the pinned copy goes on using". After this part the installer no longer adds the pinned copy, so the usual reader has only the unpinned one and is told about a copy they do not have. The plan is also silent on the paragraph's last sentence, which tells the reader to wait for a line the installer prints only when both copies are switched on. No decision, command or completion check changes. Source: reviewer-1 F1 and the first-pass card F1; narrowed and given its wording in the debate.
  - Evidence: plan:111, docs/getting-started/installation.md:484-490, src/superclaude/cli/install_user_setup.py:492-497, source.md:15.
- **M2. Medium: the counting recipe of a guide check gives 31 as worded, not the required 27.** The guide says how many entries the installer adds on a clean home folder. The plan corrects that sentence to 27 entries and 8 plugins, which is right, and has a completion check that compares the sentence with a count of the defaults file. The check lists what to count as "top-level keys without the catalog" and four groups. Read literally that counts the four groups twice: 14 + 3 + 5 + 8 + 1 = 31. The 27 counts only the 10 top-level keys that hold a single value. A checker who follows the check as worded gets a number that does not equal the sentence. The repair is one phrase. Source: the debate, Round 2; recounted by the fault-finder (INV-007) and by the judge.
  - Evidence: plan:113, plan:119, docs/getting-started/installation.md:666, src/superclaude/cli/user_settings_defaults.json:1-56.
- **M3. Medium: the replaced settings test loses one assertion and has no case with both copies switched on.** Task 1 replaces a test about a user's own entries for the plugin. The old test first checks that the installer ran some command and then that no command names the plugin. The plan carries over only the second check, which also passes when the plugin step ran nothing at all. The list of starting settings also has no case with both the old and the new id switched on, which is the state the earlier default produced for a user of the unpinned copy. Source: the fault-finder (INV-009) and both advocates in Round 2.
  - Evidence: plan:46, tests/cli/test_install_user_setup.py:357-384, src/superclaude/cli/install_user_setup.py:450-452.

### Notes

- N1. Note: the catalog's own description still says "installs by default". The defaults file describes its catalog as "Third-party plugins IronClaude installs by default, each pinned to a reviewed commit". After this part the third catalog entry is no longer installed by default. The coordinator's order allows only line 41 of that file to change, so the plan leaves the sentence; it is an open point for the coordinator. Source: reviewer-1 F2. Evidence: src/superclaude/cli/user_settings_defaults.json:58, source.md:33, plan:20.
- N2. Note: the review's own coverage table has no row for the two execution conditions of the source. The source says part 10 must be merged first and that this part must not run in parallel with another. Both are orders to whoever schedules the work; part 10 is merged. No text of the plan changes. Source: reviewer-2 F1. Evidence: source.md:42-48.
- N3. Note: the closing file records the coordinator's answer on the work-list change, and no task waits for it. The plan states the change for the coordinator's approval and bars commit and push without the coordinator's word, so a refusal can still be reversed. Source: the blind calibration of reviewer 2's card and the debate, Round 2. Evidence: plan:23, plan:30, plan:140.
- N4. Note: that the real Claude Code installs the plugin at its pinned commit is not tested. The tests use a stand-in for the `claude` program. The planned guide text says a hand-switched plugin "is then installed at the pinned commit". This part changes neither the pin nor the install commands, and the source lets the real-install check of part 03 lapse. It is an open point for the coordinator. Source: the fault-finder (INV-014). Evidence: plan:47, plan:110, source.md:17, src/superclaude/cli/install_user_setup.py:545-549.
- N5. Note: the plugin moves to the end of the install list. When the shared time budget runs out, it is now the first of the three catalog plugins to be cut; the installer reports it by name and a later run retries it. No test and no requirement states an order. Source: the debate, Round 2, and the fault-finder (INV-011). Evidence: plan:55, plan:110, src/superclaude/cli/install_user_setup.py:558-562.
- N6. Note: two lines of the installer's opening description are not reworded. They say plugins listed in the defaults are installed. Task 2 rewords the four lines after them. Wording only. Source: the fault-finder (INV-012). Evidence: src/superclaude/cli/install_user_setup.py:15-16, plan:84.
- N7. Note: no saved run shows the test file passing before the first edit. The plan names the tests that must fail after each step; an older failure could not be told apart from them. Source: the fault-finder (INV-015). Evidence: plan:59-60.
- N8. Note: two older installer behaviours stay as they are. A marketplace update that failed is not repeated on the next run when no installed plugin is at an old commit, and the advice line about two copies is printed only when the install record holds the pinned commit. Neither is changed by this part. Source: the fault-finder (INV-002, INV-005). Evidence: src/superclaude/cli/install_user_setup.py:478-497, src/superclaude/cli/install_user_setup.py:529-531, plan:89.

## What each finding calls for

Line numbers below are those of the reviewed plan. Text between `>>>` and `<<<` is the exact text for the plan. Blocking finding ids: none.

Medium finding ids: M1 to M3.

- **M1**:
  - Plan line 111: replace "with the existing sentences on what it removes and what it does not touch." with >>>with the existing sentences on what it removes and what it does not touch, leaving out the words "which the pinned copy goes on using" (line 486), because a user who has only the unpinned copy has no pinned copy.<<<
  - Plan line 111: replace "Keep the sentence that the installer prints one line of advice when both copies are on and the pinned one is at its pin." with >>>Keep the sentence that the installer prints one line of advice when both copies are on and the pinned one is at its pin, and write the sentence after it (lines 488 to 490 today) as: "If both copies are switched on and you want to keep the pinned one, run the command only after the installer has printed that line, so that the pinned copy is in place first; otherwise you can run it at any time."<<<
- **M2**:
  - Plan line 119: replace "(top-level keys without the catalog, `env` names, `modelSettings` models, plugins, marketplaces)" with >>>(the 10 top-level keys that hold a single value, that is every top-level key except `env`, `modelSettings`, `enabledPlugins`, `extraKnownMarketplaces` and the catalog `ironclaudeMarketplace`; then `env` names, `modelSettings` models, plugins, marketplaces)<<<
- **M3**:
  - Plan line 46: replace "`{old: True, new: False}` and `{old: False, new: True}`" with >>>`{old: True, new: False}`, `{old: False, new: True}` and `{old: True, new: True}`<<<
  - Plan line 46: replace "`install_plugins` with a fake `claude` runs no command that names the new id." with >>>`install_plugins` with a fake `claude` runs at least one command (the other default plugins are still installed) and no command that names the new id.<<<

Notes (not repaired by the review route):

- **N1**:
  none; recorded for the coordinator
- **N2**:
  none; recorded for the coordinator
- **N3**:
  none; recorded for the coordinator
- **N4**:
  none; recorded for the coordinator
- **N5**:
  none; recorded for the coordinator
- **N6**:
  none; recorded for the coordinator
- **N7**:
  none; recorded for the coordinator
- **N8**:
  none; recorded for the coordinator

## Follow-up candidates

- The catalog's description line says "installs by default" (N1). For the coordinator.
- A real-machine check that Claude Code installs the catalog entry at its pinned commit (N4). For the coordinator.
- The installer does not repeat a marketplace update that failed (N8); older behaviour.
- These go on the follow-up list for the coordinator; no GitHub issue is created.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Risks: a machine that already has the plugin keeps it until its user removes it; the installer must not delete a plugin a user may want. The pin of the browser download from part 03 is a different thing and stays. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:9 | none (best Task 4 0.58; constraints 0.63) |
| INF-002 | 1. Replaced by the section "Coordinator amendment of 2026-12-26 23:09 UTC" below: only the default-on entry `understand-anything@ironclaude` is removed from `src/superclaude/cli/user_settings_defaults.json`; the pinned catalog entry stays. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:13 | Task 1 (best Task 1 0.63; constraints 0.93) |
| INF-003 | 2. Code in `src/superclaude/cli/install_user_setup.py` that exists only for this plugin is removed, each removal with its saved reference search. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:14 | Task 2 (best Task 2 0.81; constraints 0.75) |
| INF-004 | 3. `docs/getting-started/installation.md` no longer describes the plugin as a default; it keeps the commands a user needs to remove a copy an earlier install added. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:15 | Task 4 (best Task 4 0.79; constraints 0.74) |
| INF-005 | 4. The tests in `tests/cli/test_install_user_setup.py` follow, and a changelog entry under Unreleased says the plugin is no longer installed by default. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:16 | Task 4 (best Task 4 0.93; constraints 0.71) |
| INF-006 | 5. No separate issue asked for this default (a title search found none), so there is no issue to close; acceptance check 4 of part 03 (fresh install of the plugin on a throwaway workspace) lapses with this part. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:17 | Task 4 (best Task 4 0.77; constraints 0.36) |
| INF-007 | - An install into an empty temporary home folder writes no Understand-Anything entry to the settings and installs no such plugin. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:21 | Task 1 (best Task 1 0.85; constraints 0.77) |
| INF-008 | - An install over settings that already hold the entry leaves that entry as the user has it, and says nothing false about it. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:22 | Task 1 (best Task 1 0.82; constraints 0.73) |
| INF-009 | - The pin of the browser download and the Orca output handling of part 03 are unchanged, shown by their tests. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:24 | Task 4 (best Task 4 0.75; constraints 0.92) |
| INF-010 | - The installer tests pass with a temporary home folder; nothing is installed on a real home folder. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:25 | Task 1 (best Task 1 0.78; constraints 0.89) |
| INF-011 | - Point 1: "Task 1: delete only line 41 of src/superclaude/cli/user_settings_defaults.json (the default-on entry). The third catalog entry (lines 80 to 90, name, ref and sha) stays byte for byte. The exact-set test then says: eight ids under enabledPlugins; three catalog entries (ponytail, typesafe and the pinned one); every enabledPlugins id of the ironclaude marketplace has a catalog entry (one direction only). The fresh-home test stays as you wrote it (no settings entry, no install command for that plugin)." | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:33 | Task 1 (best Task 1 0.84; constraints 0.74) |
| INF-012 | - Point 2: "Task 3 is dropped whole. `_write_catalog` and its caller are not changed. No new mechanism." (Task 3 of the earlier plan made the installer keep catalog entries that the shipped catalog no longer lists.) | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:34 | Task 1 (best Task 1 0.71; constraints 0.67) |
| INF-013 | - Point 3: "Task 2: read again what an existing pinned copy needs. With the pinned entry still shipped, a user whose settings hold `understand-anything@ironclaude` keeps being moved to the pin as today; show with an existing or new test that this still holds (true stays true and is installed at the pin; false stays false and nothing is installed). Remove only code that exists to switch the plugin on by default or that has no effect once the default is gone, each with its saved reference search, and say for every line you keep why it stays." | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:35 | Task 2 (best Task 2 0.76; constraints 0.65) |
| INF-014 | - Point 4: "Tasks 4 and 5: the guide says the plugin is no longer installed by default, that its pinned entry stays in IronClaude's catalog so a user can switch it on by hand, and how to remove a copy. The changelog says the same. The closing search may find the plugin name in: the pinned catalog entry of the defaults file, the lines kept on purpose (each named with its reason), released changelog lines, the new changelog entry, release test records, and the guide paragraph." | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:36 | Task 4 (best Task 4 0.79; constraints 0.67) |
| INF-015 | Also from the coordinator: "The claim that a plugin missing from its catalog cannot load stays unverified and nothing rests on it now." | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:38 | none (best Task 2 0.38; constraints 0.92) |
| INF-016 | Fact found by the worker in the code, which the plan must handle for point 3: `install_plugins` in `src/superclaude/cli/install_user_setup.py` builds its work list `wanted` (line 460) only from the ids under `enabledPlugins` of the shipped defaults. Once line 41 of the defaults is deleted, a user's `understand-anything@ironclaude: true` is no longer in that list, so the plugin would be neither installed nor moved to its pin, and the catalog would not be written for it. To keep "true stays true and is installed at the pin", the work list must also hold every id of the shipped catalog that the user's settings switch on. This is a change to how `wanted` is built, not to `_write_catalog` or its caller. | .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md:40 | Task 1 (best Task 1 0.71; constraints 0.73) |

## Grounding notes

- Both reviewers were launched on a pinned alias (reviewer 1: sonnet, `claude-sonnet-5-6`; reviewer 2: haiku, `claude-haiku-5-5`), and both cards report another model about themselves (`claude-gw-tier1b[1m]` and `claude-fable-5-2`): identity mismatch (`identity_mismatch_suspected: true`). The helper session records were not read, so which model really ran is not known, and this report makes no claim that the two reviews were independent of each other or of the plan's author.
- The blind calibrators did not run on the opus alias: the owner's word of 2026-12-25, as the coordinator quoted it, is "Opus 5.6 should be avoided in general with sonnet 5.6 being the go to". All three ran on the sonnet alias (`calibrator_diversity: degraded`). Calibrated scores: first-pass card 0.82; reviewer 1's card 0.79 (F1 0.82, F2 0.92); reviewer 2's card 0.60 (F1 0.20). Both reviewer cards are under the 0.85 floor because they are thin.
- The first-pass card's verdict was PASS with one Medium finding (the guide sentences, now M1) and five Notes. Its Notes gave no finding of their own; the point that the work-list change is the approver's decision is carried in the plain-words section and in N3.
- The citation check before the debate looked at 7 citations and flagged 2: reviewer 2's two citations of `artifacts/reflect-1/artifacts/coverage-matrix.json`, a file of this review and not of the input snapshot. The finding they belong to (reviewer 2 F1) concerns the review's own record and is kept as the Note N2 with its source citation only.
- The debate judge is the orchestrating session, which also wrote the plan (`claude-fable-5-2`). The advocates, the fault-finder and the merge executor were launched on the sonnet alias. Executor class not resolved.
- Round 2 of the debate used a fresh advocate per side, because the launch-level guard blocks follow-up messages to a helper session. The copies of the two cards given to the debate keep their header lines with persona and model, so the debate was not strictly blind.
- After Round 2 both advocates gave the same grade on all 7 diff points. The debate's fault-finder returned 15 items, none of them HIGH and unaddressed, so no third round was run. Six were open: one graded MEDIUM by the fault-finder (INV-014: that the real Claude Code installs the entry at its pinned commit is untested), which the judge records as the Note N4 because this part changes neither the pin nor the install commands; one went into M3; four are the Notes N6, N7 and N8 (`adversarial/adversarial/invariant-probe.md`).
- Two of the three Medium findings (M2, M3) come from the debate and not from a reviewer card; the judge graded M2 Medium where the advocate who found it said Note, because the recipe of an acceptance check does not give the number the check compares.
- No test and no installer was run in this review.
- Not verified: what the real `claude plugin uninstall` does and on which scope it acts (taken from the Claude Code documentation); that Claude Code installs a catalog entry at its pinned commit; that the tests named as failing after each step do fail and the others pass; whether `make lint` and `make verify-sync` pass today. All predictions come from reading the code.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 47` = 0.00

## Recommendations

### Recommendation R-001: Repair the three Medium findings on a copy of the plan in one pass and review the result once

- **File:** .dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md
- **Change:** Medium route of the workflow skill: the changes listed for M1, M2 and M3 under "What each finding calls for", on a copy that replaces this package; then one final review.
- **Verifier:** The final review reports M1 to M3 repaired and no blocking finding, and the plan gate of the workflow skill passes.
- **Linked deviation(s):** none (pre-execution review; findings M1 to M3)
- **Priority:** P1

## Findings block

```findings-v2
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Medium: Plan line 111 keeps the guide's existing sentences on what the removal command removes and what it does not touch. One of them calls the update-check file one 'which the pinned copy goes on using' (guide line 486), while the same plan line says the installer no longer adds the pinned copy, so a user who has only the unpinned copy is told about a pinned copy they do not have. Plan line 111 is silent on the paragraph's last sentence (guide lines 488 to 490), which tells the reader to run the command only after the installer has printed the advice line; that line is printed only when both copies are switched on (installer lines 492 to 497).", "refs": ["INF-004", "INF-014"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 111, "line_end": 111}, {"role": "code", "path": "docs/getting-started/installation.md", "line_start": 484, "line_end": 490}, {"role": "code", "path": "src/superclaude/cli/install_user_setup.py", "line_start": 492, "line_end": 497}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md", "line_start": 15, "line_end": 15}]}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Medium: Plan line 119 has the count file hold a count of 'top-level keys without the catalog, `env` names, `modelSettings` models, plugins, marketplaces'. The defaults file has 14 top-level keys without the catalog, so the recipe read literally gives 14 + 3 + 5 + 8 + 1 = 31, not the 27 that plan line 113 requires. The 27 counts the 10 top-level keys that hold a single value.", "refs": ["INF-004"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 113, "line_end": 113}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 119, "line_end": 119}, {"role": "code", "path": "docs/getting-started/installation.md", "line_start": 666, "line_end": 666}, {"role": "code", "path": "src/superclaude/cli/user_settings_defaults.json", "line_start": 1, "line_end": 56}]}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Medium: The test that plan line 46 replaces asserts that the command list is not empty before it asserts that no command names the new id (test file lines 383 and 384). Plan line 46 does not carry the first assertion over, so the new check 'runs no command that names the new id' also passes when the plugin step ran no command at all. The list of starting values at plan line 46 has no case with both ids `true`, the state that the part 03 default produced for a user with the unpinned copy.", "refs": ["INF-008", "INF-013"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 46, "line_end": 46}, {"role": "code", "path": "tests/cli/test_install_user_setup.py", "line_start": 357, "line_end": 384}, {"role": "code", "path": "src/superclaude/cli/install_user_setup.py", "line_start": 450, "line_end": 452}]}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "contradiction", "lens": "reflect-pre", "claim": "Note: The catalog description at defaults file line 58 reads 'Third-party plugins IronClaude installs by default, each pinned to a reviewed commit'. After this part the third catalog entry is not installed by default. Source line 33 allows only line 41 of that file to change, and no task or kept list records the sentence.", "refs": ["INF-011"], "citations": [{"role": "code", "path": "src/superclaude/cli/user_settings_defaults.json", "line_start": 58, "line_end": 58}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md", "line_start": 33, "line_end": 33}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 20, "line_end": 20}]}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: The review's own coverage table has no row for the two execution conditions of source lines 42 to 48 (part 10 merged; not in parallel with another part). This is a gap in the review record, not in the plan; part 10 is merged and the ban on parallel work is an order to the coordinator.", "refs": [], "citations": [{"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md", "line_start": 42, "line_end": 48}]}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: Plan line 140 has the closing file name the change to the work list 'with the coordinator's answer to it'; no task or constraint says to wait for that answer. Plan line 23 names the change to the coordinator with the plan and plan line 30 bars commit and push without the coordinator's word.", "refs": ["INF-016"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 23, "line_end": 23}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 30, "line_end": 30}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 140, "line_end": 140}]}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: That Claude Code installs a catalog entry at its pinned commit rests on its documentation; the tests use a fake `claude` (plan line 47). Plan line 110 has the guide say the plugin 'is then installed at the pinned commit'. The pin and the install commands are not changed by this part, and the real-install check of part 03 lapses by source line 17.", "refs": ["INF-006"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 47, "line_end": 47}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 110, "line_end": 110}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md", "line_start": 17, "line_end": 17}, {"role": "code", "path": "src/superclaude/cli/install_user_setup.py", "line_start": 545, "line_end": 549}]}
{"id": "N5", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: Plan line 55 puts catalog ids after the default ids, so this plugin is the last of the install commands and the first of the catalog installs to be cut when the shared time budget runs out (installer lines 558 to 562); it is then reported by name and a later run retries it. The guide sentence of plan line 110 ('run `superclaude install`; the plugin is then installed') can therefore need a second run.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 55, "line_end": 55}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 110, "line_end": 110}, {"role": "code", "path": "src/superclaude/cli/install_user_setup.py", "line_start": 558, "line_end": 562}]}
{"id": "N6", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: Installer lines 15 and 16 say 'Plugins listed in the defaults are installed with the `claude` CLI'. Plan line 84 rewords lines 17 to 20 only. Wording: the catalog also sits in the defaults file.", "refs": [], "citations": [{"role": "code", "path": "src/superclaude/cli/install_user_setup.py", "line_start": 15, "line_end": 16}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 84, "line_end": 84}]}
{"id": "N7", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: Plan lines 59 and 60 name the tests that must fail after each step. No saved run shows the test file passing before the first edit, so a failure that was there before could not be told apart from the predicted ones.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 59, "line_end": 60}]}
{"id": "N8", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: Two older behaviours of the installer are not changed by this part: a marketplace update that failed is not repeated on the next run when no installed plugin is at an old commit (installer lines 529 to 531), and the advice line is printed only when the install record holds the pinned commit (installer lines 478 to 497). The plan keeps the advice as it is (plan line 89).", "refs": [], "citations": [{"role": "code", "path": "src/superclaude/cli/install_user_setup.py", "line_start": 478, "line_end": 497}, {"role": "code", "path": "src/superclaude/cli/install_user_setup.py", "line_start": 529, "line_end": 531}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md", "line_start": 89, "line_end": 89}]}
```
