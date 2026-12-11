# Refactoring Plan: Merge into Base (Variant 1)

Step 4 of the adversarial protocol (template `artifact-templates.md` Section 4). Step 5 (the merge) is not done here; the merge executor applies this plan to a copy of the base.

Short names: V1 is `variant-1-original.md` (the base). V2 is `variant-2-original.md`. ADJ is `adjudication.md`. INV is `invariant-probe.md`. P is the plan `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md`; S is the design `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md` (both repo-relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1209`). Test and script paths below are the ones ADJ verified (ADJ line 5: "Every fact below was checked by the orchestrator").

## Overview

- Base: Variant 1 (sonnet: analyzer, reviewer 1 card), selected by tiebreaker level 1 (`base-selection.md`)
- Incorporating strengths from: Variant 2 (haiku: qa, reviewer 2 card), plus the orchestrator's adjudication and the invariant probe (sources neither card holds)
- Planned changes: 15
- Risk level: Medium overall (the base is restructured and three findings are added that neither card wrote; every added statement has a named source)

## Required content of the merged card (hard requirement)

The merged card must carry all ten adjudicated findings and all seven notes, each with the final grade of ADJ, its evidence (file:line), and, for the five blocking ones, the repair of ADJ:

- Blocking, all five must be present: M-1, M-2, M-3, M-4, M-5 (findings-v2: `severity` MAJOR, `blocking` true).
- Medium, all five must be present: M-6, M-7, M-8, M-9, M-10 (findings-v2: `severity` MAJOR, `blocking` false). ADJ reports them and does not repair them; the card states the defect and no repair.
- Notes, all seven must be present: N-1 to N-7 (findings-v2: `severity` MINOR, `blocking` false).
- Final counts the merged card states: blocking 5, medium 5, note 7 (ADJ "Finding counts").

A merged card missing any of M-1 to M-10 fails this plan.

### Provenance map (which source each statement comes from)

| Merged id | Grade | Statement source | Evidence source | Repair source |
|---|---|---|---|---|
| M-1 | Blocking | V1-F1 (V1:13-21), root cause and whole-tree compare; V2-F2 (V2:30) only for the `PROVENANCE.md` timing it shares | V1:16-21; ADJ M-1 row | ADJ M-1 (with INV-003 and INV-014 copy timing) |
| M-2 | Blocking | V1-F2 (V1:23-27), the two named tests; V2-F5 (V2:33), the Task 10 dependency on Task 9; INV-013, the template key-set test | V1:24; V2:33; ADJ M-2 row | ADJ M-2 |
| M-3 | Blocking | V1-F3 (V1:29-34) | V1:30-33; ADJ M-3 row | ADJ M-3 |
| M-4 | Blocking | V2-F4 (V2:32) and supporting check 2 (V2:39); INV-012 for the one-phrase row | V2:32, V2:39; ADJ M-4 row | ADJ M-4 |
| M-5 | Blocking | ADJ M-5 (INV-005); in neither card | ADJ M-5 row; INV-005 | ADJ M-5 |
| M-6 | Medium | V1-F4 (V1:36-41); qualification "gates 10 to 12 still require one `reclaimable` row" from ADJ M-6 | V1:37-41; ADJ M-6 row | none (Medium) |
| M-7 | Medium | V2-F1 (V2:29) | V2:29; ADJ M-7 row | none (Medium) |
| M-8 | Medium | V2-F3 (V2:31); INV-008 for ruff format and shellcheck | V2:31; ADJ M-8 row; INV-008 | none (Medium) |
| M-9 | Medium | ADJ M-9 (INV-006); in neither card | ADJ M-9 row; INV-006 | none (Medium) |
| M-10 | Medium | V2-F6 (V2:34) | V2:34; ADJ M-10 row | none (Medium) |
| N-1 | Note | V1-F5 (V1:44); ADJ note C-009 | V1:44 | none |
| N-2 | Note | V1-F6 (V1:45); ADJ note C-010 | V1:45 | none |
| N-3 | Note | INV-014 dependency part; ADJ note | INV-014 | none |
| N-4 | Note | INV-007; ADJ note | INV-007 | none |
| N-5 | Note | INV-016; ADJ note | INV-016 | none |
| N-6 | Note | INV-018; ADJ note | INV-018 | none |
| N-7 | Note | X-003 of `diff-analysis.md` (V2's labels); ADJ note | V2:31, V2:34, V2:61, V2:64 | none |

## Planned Changes

### Change 1: Restructure the card into separated sections (form from Variant 2)
- **Source**: V2 layout (V2:7-56): verdict line, defined short names, separate findings and notes sections, a scope statement.
- **Target**: Base, whole card (restructure). New order: persona header block; `## Verdict and scope`; `## Analysis`; `## Blocking findings`; `## Medium findings`; `## Notes`; `## Not checked`; `## Findings block` (last section).
- **Rationale**: base-selection Structure 3/5 against 5/5 (separation of concerns, navigation aids NOT MET for V1); debate S-002 won by V2 (65%); Clarity "actionable next steps" NOT MET for V1.
- **Integration point**: keep V1's header lines 1 to 5 and add a line `merged_from: t5a-1 (analyzer, base), t5b-1 (qa)`; drop V2's `reviewer_model_self_report` line. `## Verdict and scope` holds: "Verdict: FAIL, five blocking plan defects, five Medium findings, seven notes." then V2's short-name definitions (V2:20-23, rewritten to repo-relative P and S) and V1's method line "I read the plan, the spec and the cited files, and I ran nothing" (V1:7) merged with V2:52 "Runtime behaviour and the live checks remain unverified." Every finding becomes its own `###` subsection.
- **Risk**: Low. Layout only; no finding text depends on the old headings.

### Change 2: Narrow the coverage sentence of the Analysis (base, modified)
- **Source**: V1:11.
- **Target**: Base `## Analysis` (replace one sentence).
- **Rationale**: IC contradiction found in base-selection (V1:11 "implements them faithfully" against V1-F4); V2 advocate weakness 2 (debate Round 1).
- **Integration point**: replace "The plan implements them faithfully." by "The plan maps every one of them to a task; the defects below are where the mapping fails or a check cannot pass." Keep the rest of V1:11 (task mapping, sentence split at `tests/skills/test_worker_contract.py:6019`, the 13-token pin, `shared-handle` beside `waiting-on-person`). Add V2:18 in short: the five parsed requirements all map to tasks, but mapping alone does not prove coverage.
- **Risk**: Low.

### Change 3: M-1, plugin mirror step (base V1-F1, repair from ADJ)
- **Source**: V1-F1 (V1:13-21); ADJ M-1; INV-003, INV-014.
- **Target**: `## Blocking findings`, `### M-1` (replace V1-F1).
- **Rationale**: debate C-001 and X-001, V1 at 95%; V2's advocate conceded the cause.
- **Integration point**: keep V1's bullets (V1:14-21). Add evidence `Makefile:68-71`, `scripts/build_superclaude_plugin.py:16-17, 76-77`, `tests/commands/test_closeout_command.py:151-167`, P:19, P:95-101, P:179, P:204-211, S:21, S:423. Add the repair of ADJ M-1 word for word in substance: replace `make build-plugin` in Task 5 by an explicit byte copy (`cp`) of every changed closeout file into `plugins/superclaude/` (the command, `SKILL.md`, `settle.sh`, `refs/*`, `templates/*`, `PROVENANCE.md` as changed), keeping the executable bit; check with `cmp` over the whole skill tree; repeat the copy at the end of Task 13 after the last edit under `src/superclaude/`; change P:19 to allow the byte copy into `plugins/superclaude/` and to say the copies are not generated by `make build-plugin`; Task 11's byte-copy acceptance then holds because Task 5 already copied, and Task 13 repeats it. Grade line: "Blocking (Decision)".
- **Risk**: Low. The text exists in V1 and ADJ.

### Change 4: M-2, whole-file runs in Tasks 8 and 9 before Task 10 (base V1-F2 widened)
- **Source**: V1-F2 (V1:23-27); V2-F5 (V2:33); INV-013; ADJ M-2.
- **Target**: `### M-2` (replace V1-F2).
- **Rationale**: debate C-002, V1 at 85%; V2 adds the dependency edge; the probe adds the third test (accepted by both advocates, Round 2.5).
- **Integration point**: keep V1:24-27. Add "Task 10 depends on Task 9 (P:158), so following the stated dependencies cannot reach the fix first" (from V2:33). Add the third test: after Task 3 adds the `terminal:` group, `test_result_template_holds_every_field_and_parses` fails on its exact key set. Evidence: `tests/skills/test_closeout_protocol.py:1433-1451, 3919-3941, 4137-4165`; P:139, P:154, P:158, P:162. Repair from ADJ M-2: move the three test edits (scan list, `NEVER_IN_A_SCRIPT` split, template key set) from Task 10 to the start of Task 8; make Task 8 depend on Tasks 2 and 3; Task 10 keeps its other edits and drops these.
- **Risk**: Low.

### Change 5: M-3, never-a-worker pin with no sentence in SKILL.md (base V1-F3)
- **Source**: V1-F3 (V1:29-34); ADJ M-3.
- **Target**: `### M-3` (replace V1-F3).
- **Rationale**: debate C-003, V1 at 90%; both advocates graded it blocking.
- **Integration point**: keep V1:30-33. Evidence: `src/superclaude/commands/closeout.md:19`; `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (no hit); P:82, P:162; S:361. Replace V1's either-or ending (V1:34) by the ADJ repair: narrow the pin in Task 10 to the command sentence (`closeout.md:19`, test `test_closeout_command.py:124`) and the contract's never-as-worker clause that Task 7 keeps; do not add a sentence to `SKILL.md`. Change the block category from `missing-requirement` to `unpassable-check` (V2 advocate, Round 1 weakness 4; the finding is that a check cannot pass).
- **Risk**: Low.

### Change 6: M-4, O9 pin through a backtick (from Variant 2)
- **Source**: V2-F4 (V2:32), V2 supporting check 2 (V2:39); INV-012; ADJ M-4.
- **Target**: `### M-4` (insert after M-3).
- **Rationale**: debate C-007, V2 at 95%; V1's advocate conceded it blocking (Round 2).
- **Integration point**: state the defect: Task 12 pins the literal `/sc:closeout itself ends`, but the O9 text Task 6 copies has a backtick after `/sc:closeout` (S:310); the checker uses plain `in bullet` substring tests; the row is `(oid, date, phrase, limits)` with one phrase string, so a second key phrase can only be an added limit. Evidence: `tests/skills/test_worker_contract.py:4585-4620, 4636`; P:109, P:189-192; S:310-312. Keep V2's remark that the mismatch comes from the design and is reported as a plan defect because the plan makes the check unpassable (V2:32). Repair from ADJ M-4: in Task 12, add the pin as a limit of the O9 row with the backticks as in the text, `` `/sc:closeout` itself ends ``, and the second limit as written; remove the words "key phrase"; the existing key phrase stays unchanged.
- **Risk**: Low. Additive; text and repair both verified by ADJ.

### Change 7: M-5, new `gh pr view` line missing from the write-verb table (from the adjudication)
- **Source**: ADJ M-5; INV-005 (accepted by both advocates, Round 2.5). In neither card.
- **Target**: `### M-5` (insert after M-4).
- **Rationale**: INV-005 HIGH UNADDRESSED; both advocates accepted it as a new blocking defect.
- **Integration point**: state the defect: Task 2 copies the merged check `gh pr view "$PR" --repo "$GH_REPO" --json mergedAt ...` into `cmd_terminal` with a different failure handler; `WRITE_VERB_CLASSIFICATION` lists every `gh pr` or `gh api` line of the skills, commands and agents by exact stripped text, so the new line is unlisted and `test_every_write_verb_hit_is_classified` fails; Tasks 12 and 13 need `test_worker_contract.py` to pass in full; no task adds the entry. Evidence: `tests/skills/test_worker_contract.py:2815-2887, 4296-4313`; P:49, P:192, P:211. Repair from ADJ M-5: in Task 12, add a `WRITE_VERB_CLASSIFICATION` entry (category `never-worker`, reason `_CLOSEOUT_REASON`) for the exact text of every new `gh pr` or `gh api` line in `settle.sh` (and any new prose line holding those verbs in the skill, command or agents), after Task 2 fixes their text; no stale entry may remain. Tag it as found by the invariant probe, not by a reviewer.
- **Risk**: Medium. The only blocking finding with no reviewer text; the wording must stay inside ADJ's verified statement.

### Change 8: M-6, gate 6 with no `dispatch=` (base V1-F4, regraded Medium)
- **Source**: V1-F4 (V1:36-41); ADJ M-6.
- **Target**: `## Medium findings`, `### M-6`.
- **Rationale**: debate C-004 and X-002 won by V1; grade left open between advocates (V1 MEDIUM, V2 BLOCKING), resolved by the orchestrator as Medium (transcript, Convergence Assessment).
- **Integration point**: keep V1:37-41 (DD-5 at S:54, the table at S:124, P:49, `settle.sh:1142`, Task 8 tests only `dispatched` and `failed`, S:352). Replace "an irreversible release could proceed" in the block claim by ADJ's qualification: gates 10 to 12 still require one `reclaimable` row. Grade line: "Medium: correcting it changes no named task, decision or acceptance check (it aligns Task 2 with DD-5)". No repair.
- **Risk**: Low.

### Change 9: M-7, "no send ever targets a released terminal" (from Variant 2, regraded Medium)
- **Source**: V2-F1 (V2:29); ADJ M-7.
- **Target**: `### M-7`.
- **Rationale**: debate C-005, V2 at 85%; both advocates agreed Medium (Round 2).
- **Integration point**: state: S:329 adds the acceptance requirement that no send ever targets a released terminal; no task or acceptance line carries it; Task 14 carries only the owner question OI-1 (P:220-225). Evidence: S:329; P:121, P:189-194, P:220-225. Keep `INF-060` in refs (V2:59). No repair.
- **Risk**: Low.

### Change 10: M-8, `make lint` and the other format checks (from Variant 2, widened, regraded Medium)
- **Source**: V2-F3 (V2:31); INV-008; ADJ M-8.
- **Target**: `### M-8`.
- **Rationale**: debate C-006, V2 at 65%; orchestrator grade Medium.
- **Integration point**: state: `make lint` (S:423) is not in Task 13's checks (P:206-212); CI also runs `ruff format --check` and pre-commit runs ruff-format and shellcheck, none of which the plan runs. Evidence: S:423; P:206-212; INV-008 (`Makefile:48-50`, `.github/workflows/test.yml:104-106`, `.pre-commit-config.yaml:118-134`). No repair.
- **Risk**: Low.

### Change 11: M-9, repo-flag scans on new wording (from the adjudication)
- **Source**: ADJ M-9; INV-006. In neither card.
- **Target**: `### M-9`.
- **Rationale**: INV-006 MEDIUM UNADDRESSED; listed by ADJ as Medium.
- **Integration point**: state: new text naming `gh pr view` or `gh issue view` without `--repo` in `settle.sh` comments or in the skill and command markdown (Task 2's comment, Task 3's `refs/settle.md`) fails the repo-flag scans. Evidence: `tests/skills/test_closeout_protocol.py:1461-1464, 4124-4132`; P:49, P:67. Tag as found by the invariant probe. No repair.
- **Risk**: Low.

### Change 12: M-10, re-check of 869 and 881 before the final push (from Variant 2, regraded Medium)
- **Source**: V2-F6 (V2:34); ADJ M-10.
- **Target**: `### M-10`.
- **Rationale**: debate C-008, V2 at 70%; V2's advocate withdrew blocking; ADJ grade Medium.
- **Integration point**: state: S:426 asks for a re-check of issues 869 and 881 before the final push; the plan only rereads before editing (P:20). Evidence: S:426; P:20; P:206-212; P:220-225. Drop V2's "potentially changed" wording (Clarity finding of base-selection). No repair.
- **Risk**: Low.

### Change 13: Notes N-1 to N-7
- **Source**: V1-F5, V1-F6 (V1:43-45); ADJ "Notes"; INV-014, INV-007, INV-016, INV-018; diff X-003.
- **Target**: `## Notes` (replace V1's "Minor notes").
- **Rationale**: ADJ lists seven notes; X-003 was ruled a label difference (scoring matrix, V2 60%).
- **Integration point**: one bullet each:
  - N-1 (V1-F5): OI-10 is in design section 11 (S:77, S:406) but not in Task 14 (P:220-225).
  - N-2 (V1-F6): P:19 says edit only under `src/superclaude/`, `tests/` and `docs/`; Task 14 writes `./artifacts/pr-notes.md` in the package (P:220).
  - N-3 (INV-014): Task 13 depends only on Tasks 7 and 5 (P:200) but runs all three test files (P:211), which also need Tasks 10 to 12.
  - N-4 (INV-007): terminal wording added to `SKILL.md` in Task 4 (P:82) must not hold a `why=<token>` outside the 16 tokens and `gh_failed` (`tests/skills/test_closeout_protocol.py:3844-3845`).
  - N-5 (INV-016): naming `worker-release` in the `settle.sh` header Writes line Task 2 edits (P:51) would make two occurrences against P:21 and P:57.
  - N-6 (INV-018): `docs/user-guide/commands.md:107` still describes closeout without a terminal release; Task 13 edits only lines 392 to 432 (P:204).
  - N-7 (X-003): reviewer 2 labelled its `make lint` and pre-push rows MEDIUM while flagging them blocking (V2:31, V2:34, V2:61, V2:64); a label difference only; their grade is Medium (M-8, M-10).
- **Risk**: Low.

### Change 14: `## Not checked` section
- **Source**: V1:7; V2:52; INV-019; debate A-003.
- **Target**: new section before the block.
- **Integration point**: state that no command, test or edit was run; the live checks V-1 and V-2 remain unverified; the repairs of M-1 to M-5 together answer INV-019 (the original four repairs were not sufficient without M-5 and the third test of M-2), but their sufficiency is shown only when the repaired plan's checks run; citations are as re-read on 2026-12-11 (A-003).
- **Risk**: Low.

### Change 15: Replace the findings block
- **Source**: V1 block (V1:49-56) and V2 block (V2:58-65), re-graded by ADJ.
- **Target**: `## Findings block`, the closing section of the merged card (replace).
- **Rationale**: the merged card's ids, grades and categories must match ADJ.
- **Integration point**: write exactly the 17 lines below inside a fenced `findings-v2` block. Mapping rule: blocking findings are MAJOR with `blocking` true; Medium findings are MAJOR with `blocking` false; Notes are MINOR with `blocking` false. Every claim is at most 300 characters (checked when this plan was written). Citations use only `role` plan or spec and repo-relative paths; code and test evidence stays in the prose of each finding (this drops V1's `role: spec` on a test file, V1:51). Every `quote` is an exact substring of the cited line.

```findings-v2
{"id":"M-1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"make build-plugin writes only dist/plugins/superclaude; nothing writes the tracked plugins/superclaude copies the byte-copy test compares over the whole closeout skill tree. Tasks 5, 11 and 13 rely on the build, P:19 forbids hand edits, and Task 13 edits PROVENANCE.md after Task 5.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":95,"line_end":101,"quote":"Then run `make build-plugin` so the tracked copies"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":19,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":179,"line_end":179},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":204,"line_end":211},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":21,"line_end":21},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":423,"line_end":423}]}
{"id":"M-2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"After Task 2 adds worker-release and Task 3 adds the terminal: group, three existing tests fail (source scan, NEVER_IN_A_SCRIPT, template key set). Task 10 fixes them only after Tasks 8 and 9, whose whole-file pytest runs must pass, and Task 10 depends on Task 9.","refs":["REQ-1209004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":139,"line_end":139,"quote":"uv run pytest tests/skills/test_closeout_protocol.py -q"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":154,"line_end":154},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":158,"line_end":162},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":365,"line_end":366}]}
{"id":"M-3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 10 pins the never-a-worker sentence of the skill and the command, but SKILL.md holds no such sentence and neither Task 4 nor design section 6 adds one; only commands/closeout.md:19 has it, so the skill half of the pin cannot pass.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":162,"line_end":162,"quote":"the never-a-worker sentence of the skill and the command is pinned"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":82,"line_end":82},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":361,"line_end":361}]}
{"id":"M-4","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 pins the literal /sc:closeout itself ends, but the O9 text Task 6 copies has a backtick after /sc:closeout and the checker uses plain substring tests; the O9 row holds one phrase string, so the second pin can only be an added limit.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":189,"line_end":192,"quote":"the key phrase `/sc:closeout itself ends`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":109,"line_end":109},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":310,"line_end":312}]}
{"id":"M-5","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 2 copies the gh pr view --json mergedAt check into cmd_terminal with a new failure handler. WRITE_VERB_CLASSIFICATION lists every gh pr line by exact text, so test_every_write_verb_hit_is_classified fails; Tasks 12 and 13 need the file to pass and no task adds the entry.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":49,"line_end":49},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":192,"line_end":192},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":211,"line_end":211}]}
{"id":"M-6","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 2 applies dispatch_not_completed only to a dispatch= value other than completed; DD-5 says only completed passes and the gate table adds (or none). A TASK line without dispatch= could pass gate 6 on a literal reading; Task 8 tests only dispatched and failed. Gates 10 to 12 still apply.","refs":["REQ-1209001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":49,"line_end":49,"quote":"`dispatch_not_completed` for a `dispatch=` value other than `completed`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":54,"line_end":54,"quote":"Only `completed` passes"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":124,"line_end":124},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":352,"line_end":352}]}
{"id":"M-7","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The design adds the acceptance requirement that no send ever targets a released terminal; no task, acceptance line or test of the plan carries it, and Task 14 carries only the owner question OI-1.","refs":["REQ-1209003","INF-060"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":329,"line_end":329,"quote":"no send ever targets a released terminal"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":121,"line_end":121},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":220,"line_end":225}]}
{"id":"M-8","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"make lint, listed in the design's final checks, is absent from Task 13; CI also runs ruff format --check and pre-commit runs ruff-format and shellcheck, none of which the plan runs.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":423,"line_end":423},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":206,"line_end":212}]}
{"id":"M-9","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"New text naming gh pr view or gh issue view without --repo, in settle.sh comments (Task 2) or in the skill and command markdown (Task 3's refs/settle.md), fails the repo-flag scans of test_closeout_protocol.py; the plan does not warn of it.","refs":["REQ-1209001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":49,"line_end":49},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":67,"line_end":67}]}
{"id":"M-10","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The design's re-check of issues 869 and 881 before the final push is not carried; the plan only rereads files before editing, and neither Task 13's checks nor Task 14's notes hold the pre-push re-check.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":426,"line_end":426,"quote":"Neighbouring work to re-check before the final push"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":20,"line_end":20},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":206,"line_end":212}]}
{"id":"N-1","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Follow-up OI-10 (a Run past 100 rows makes cmd_task's unpaged lookup keep the terminal) is in design section 11 but not in Task 14's body or acceptance.","refs":["REQ-1209005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":220,"line_end":225},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":77,"line_end":77},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":406,"line_end":406}]}
{"id":"N-2","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The constraint says to edit only under src/superclaude/, tests/ and docs/, but Task 14 writes ./artifacts/pr-notes.md in the task package.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":19,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":220,"line_end":220}]}
{"id":"N-3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 13 depends only on Tasks 7 and 5 but runs all three test files, which also need Tasks 10, 11 and 12 done.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":200,"line_end":200},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":211,"line_end":211}]}
{"id":"N-4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Terminal wording added to SKILL.md in Task 4 must not hold a why=<token> outside the 16 tokens and gh_failed, or the token test of test_closeout_protocol.py fails; Task 4 does not say so.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":82,"line_end":87}]}
{"id":"N-5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 2 edits the settle.sh header Writes line; naming worker-release there would make two occurrences against the once-only count the plan requires.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":51,"line_end":51},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":21,"line_end":21},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":57,"line_end":57}]}
{"id":"N-6","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"docs/user-guide/commands.md:107 still describes closeout without a terminal release; Task 13 edits only lines 392 to 432 of that file.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":204,"line_end":204}]}
{"id":"N-7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Reviewer 2 labelled its make lint and pre-push re-check rows MEDIUM while flagging them blocking; a label difference only. Their adjudicated grade is Medium (M-8, M-10), with no change to the plan.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":423,"line_end":423},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":426,"line_end":426}]}
```

- **Risk**: Medium. N-7 is a note about a reviewer card, not about the plan, so its citations point at the design lines the two relabelled findings concern; the merge executor must keep it as written and not re-target it.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| X-001, C-001 | V2-F2: the build regenerates the plugin copies; the defect is only that the last run precedes the `PROVENANCE.md` edit (V2:30) | False premise: the build writes only `dist/plugins/superclaude` (ADJ M-1; V2's advocate conceded, Round 1); V1's cause is kept |
| C-005 | V2-F1 graded blocking (V2:29, V2:59) | Both advocates agreed Medium in Round 2; ADJ M-7 Medium; no named task or check rests on it |
| C-006 | V2-F3 graded blocking (V2:61); V2 advocate kept blocking in Round 2 | Orchestrator grade Medium (Convergence Assessment): adding one line to a final check list changes no named task, decision or acceptance check |
| C-008 | V2-F6 graded blocking (V2:64) | V2's advocate withdrew blocking (Round 2); ADJ M-10 Medium |
| C-004 | V2 advocate's proposal to make the gate 6 gap blocking (Round 2) | Orchestrator grade Medium; ADJ M-6 notes gates 10 to 12 still require one `reclaimable` row |
| S-004 | V2's HIGH / MEDIUM labels and "Drift" category on every row (V2:27-34) | The merged card uses one vocabulary (blocking, Medium, note; MAJOR / MINOR in the block) as V1 does; "Drift" is a post-execution category and this is an unexecuted plan |
| S-001 | V2's single deviation table | Kept V1's per-finding bullet evidence (easier to verify, scoring matrix "Both" 60%); only V2's section separation is taken (Change 1) |
| (block) | V1's `role: spec` on a test file (V1:51) | Citations carry only plan and spec documents; test evidence moves into the finding prose (Change 15) |
| (header) | V2's `reviewer_model_self_report` line ("OpenAI ChatGPT", V2:67) | Not a property of the merged card; the header keeps V1's model fields and a `merged_from` line |
| (repairs) | Repairs for M-6 to M-10 and the notes | ADJ says Medium findings are "reported, not repaired"; only M-1 to M-5 carry repairs |
| A-004 | Repair the defects in the design (`source.md`) | The design is a read-only source; every repair targets a copy of the plan (ADJ header) |
| V2:18, V2:44-48 | V2's adherence summary (65 inferred rows, 0 regressions) as a section | Its one useful point (mapping is not coverage) goes into the Analysis (Change 2); the rest is UC-2 taxonomy that does not apply |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Headings in wrong order; no content lost | Restore V1's two-section layout and keep the findings |
| 2 | Low | Contradiction of V1:11 stays | Revert to V1:11 and add the narrowing as a note |
| 3 | Low | M-1 without its repair | Re-copy ADJ M-1 repair cell |
| 4 | Low | M-2 lacks the third test or the dependency edge | Re-add from INV-013 and V2:33 |
| 5 | Low | M-3 keeps V1's either-or ending | Re-copy ADJ M-3 repair |
| 6 | Low | M-4 missing: the merged card fails the hard requirement | Re-insert from V2:32 and ADJ M-4 |
| 7 | Medium | M-5 missing or worded beyond ADJ's verified statement | Re-insert ADJ M-5 text verbatim |
| 8 to 12 | Low | A Medium finding missing or carrying a repair | Re-insert from the provenance map; remove the repair |
| 13 | Low | A note missing | Re-insert from the Change 13 list |
| 14 | Low | Scope statement missing | Re-insert V1:7 and V2:52 |
| 15 | Medium | Block ids, grades or claims drift from ADJ; a claim over 300 characters; a wrong quote | Re-copy the 17 lines of Change 15 verbatim |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-11
