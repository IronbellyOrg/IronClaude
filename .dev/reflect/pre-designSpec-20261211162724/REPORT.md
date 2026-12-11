```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 76
citations_revalidated: 76
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report: plan review (UC-1) for issue 1209

Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md`. Design: `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md`. Reflect run directory: `.dev/reflect/pre-designSpec-20261211162724/`.

Tier 2, panel engine (template `@wonsol`, anthropic-only, 2 reviewers). The Tier 1 card was calibrated at 0.69, both reviewer cards were calibrated blind (0.81 and 0.78), and the two cards were merged through the adversarial debate (convergence 0.90, base variant: reviewer 1). Citation budget: every cited line was re-read (`full_reread`, stricter than the sampled policy that applies above 20 citations). `confidence_calibrated` is the mean of the two reviewer cards' calibrated scores (0.81 and 0.78). The evidence validator re-read 75 citations and dropped none; it corrected two pointers and two overstated sentences, which are fixed in this text, and one citation (the design's section 6, lines 254 to 279) was added after the validation and re-read by the orchestrator, so 76 citations were re-read in all. All 65 inferred requirement rows matched their cited design lines; the 15 candidate rows that overlapped a parsed requirement were dropped at emission and are not counted as dropped citations.

## Verdict and scope

Verdict: FAIL, five blocking plan defects, five Medium findings, seven notes.

Short names used below, both repo-relative to the repository root:

- P means the plan `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md`.
- S means the design `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md`.

I read the plan, the design and the cited files, and I ran nothing. Runtime behaviour and the live checks remain unverified.

## Analysis

I traced every design decision DD-1 to DD-13 and every gate (0 to 13) to a plan task. The plan maps every one of them to a task; the defects below are where the mapping fails or a check cannot pass. Gates 0 to 9 map to Tasks 1 and 2 and are tested in Task 8. Gates 10 to 13 map to Tasks 1 and 2 and are tested in Task 9. The token sets map to Task 3. The skill and command text maps to Tasks 4 and 5. The contract edits and their six steps map to Tasks 6 and 7. The test changes map to Tasks 8 to 12, and the documents map to Task 13. The vocabulary test's sentence split is `(?<=\.)\s+` (`tests/skills/test_worker_contract.py:6019`), so `settle.sh terminal` inside a sentence does not break the 13-token pin. The Task 7 mapping sentence keeps `shared-handle` beside `waiting-on-person`.

The five parsed requirements all map to tasks, but mapping alone does not prove coverage: the findings below are obligations that a mapped task does not carry, or checks that cannot pass at the point the plan runs them.

## Blocking findings

### M-1. The plugin mirror step cannot work

Grade: Blocking (Decision). Category: unpassable-check.

- Task 5 (P:95) says `make build-plugin` makes `plugins/superclaude/commands/closeout.md` and the plugin `SKILL.md` byte copies of the sources.
- The constraint (P:19) and Task 5 also forbid editing them by hand.
- `scripts/build_superclaude_plugin.py:16-17` uses `plugins/superclaude` as the input and writes to `dist/plugins/superclaude`, so it never writes into `plugins/`.
- The test at `tests/commands/test_closeout_command.py:155-163` calls `plugins/superclaude/` "a hand-maintained mirror". It compares the whole skill tree, not just two files. That includes `settle.sh`, `refs/result.md`, `refs/settle.md`, `templates/result.md` and `PROVENANCE.md`.
- Those files are all edited in Tasks 1, 2, 3 and 13.
- Task 5's `cmp` check, Task 11's "including the plugin byte-copy test, because Task 5 regenerated the plugin copies" and Task 13's final pytest all fail as written.
- The design carries the same error (S:21, S:256, S:373, S:423).
- Task 13 also edits `PROVENANCE.md` after the Task 5 build step, so even a working mirror step would go stale. Reviewer 2 reported this timing part on its own (V2-F2).

Evidence: `Makefile:68-71`; `scripts/build_superclaude_plugin.py:16-17, 76-77`; `tests/commands/test_closeout_command.py:151-167`; P:19, P:95-101, P:179, P:204-211; S:21, S:423.

Repair (to a copy of the plan): replace `make build-plugin` in Task 5 by an explicit byte copy (`cp`) of every changed closeout file into `plugins/superclaude/` (the command, `SKILL.md`, `settle.sh`, `refs/*`, `templates/*`, `PROVENANCE.md` as changed), keeping the executable bit; check with `cmp` over the whole skill tree; repeat the copy at the end of Task 13 after the last edit under `src/superclaude/`; change P:19 to allow the byte copy into `plugins/superclaude/` and to say the copies are not generated by `make build-plugin`. Task 11's byte-copy acceptance then holds because Task 5 already copied, and Task 13 repeats it.

### M-2. Tasks 8 and 9 require a whole-file pass the plan cannot give

Grade: Blocking. Category: unpassable-check.

- Once Task 2 puts `worker-release` into `settle.sh`, two existing tests fail. `test_settle_script_source_scan` lists `worker-release` as banned in the script (`tests/skills/test_closeout_protocol.py:1438`). `test_scripts_hold_none_of_the_forbidden_commands` is parametrized over `SETTLE` and bans it through `NEVER_IN_A_SCRIPT` (`tests/skills/test_closeout_protocol.py:4137-4158`).
- After Task 3 adds the `terminal:` group to `templates/result.md`, a third test, `test_result_template_holds_every_field_and_parses`, fails on its exact key set.
- All three are changed only in Task 10 (P:162), which comes after Tasks 8 and 9.
- Task 10 depends on Task 9 (P:158), so following the stated dependencies cannot reach the fix first.
- The acceptance lines "`uv run pytest tests/skills/test_closeout_protocol.py -q` passes" in Task 8 (P:139) and Task 9 (P:154) cannot pass.
- Task 1's matching claim (P:41) is fine, because no `worker-release` has been added yet.

Evidence: `tests/skills/test_closeout_protocol.py:1433-1451, 3919-3941, 4137-4165`; P:139, P:154, P:158, P:162.

Repair (to a copy of the plan): move the three test edits (scan list, `NEVER_IN_A_SCRIPT` split, template key set) from Task 10 to the start of Task 8; make Task 8 depend on Tasks 2 and 3; Task 10 keeps its other edits and drops these.

### M-3. Task 10 pins a sentence that no task adds to the skill

Grade: Blocking. Category: unpassable-check.

- Task 10 (P:162) pins "the never-a-worker sentence of the skill and the command".
- The command has one (`src/superclaude/commands/closeout.md:19`).
- `SKILL.md` has none: a grep for it finds nothing in the skill directory except `PROVENANCE.md`.
- Section 6 of the design (S:254-279) adds none, and Task 4 (P:82) adds none; the pin itself comes from the design's test section (S:361).
- The skill half of the pin therefore cannot pass.

Evidence: `src/superclaude/commands/closeout.md:19`; `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (no hit); P:82, P:162; S:361.

Repair (to a copy of the plan): narrow the pin in Task 10 to the command sentence (`src/superclaude/commands/closeout.md:19`, test `tests/commands/test_closeout_command.py:124`) and the contract's never-as-worker clause that Task 7 keeps; do not add a sentence to `SKILL.md`.

### M-4. The O9 pin of Task 12 cannot match the O9 text through a backtick

Grade: Blocking. Category: unpassable-check.

- Task 12 (P:189-192) pins the literal `/sc:closeout itself ends`.
- The O9 text that Task 6 copies (P:109) has a backtick after `/sc:closeout` (S:310).
- The checker uses plain `in bullet` substring tests and does not remove Markdown backticks, so the pin cannot match, and Task 12's required full worker-contract test run cannot pass.
- The O9 row is `(oid, date, phrase, limits)` with one phrase string, so a second key phrase can only be an added limit.
- The mismatch comes from the design (S:310-312); it is reported as a plan defect because the plan makes the check unpassable.

Evidence: `tests/skills/test_worker_contract.py:4585-4620, 4636`; P:109, P:189-192; S:310-312.

Repair (to a copy of the plan): in Task 12, add the pin as a limit of the O9 row with the backticks as in the text, `` `/sc:closeout` itself ends ``, and the second limit as written; remove the words "key phrase"; the existing key phrase stays unchanged.

### M-5. The new `gh pr view` line is missing from the write-verb table

Grade: Blocking. Category: unpassable-check. Found by the invariant probe (INV-005), not by a reviewer; both advocates accepted it.

- Task 2 (P:49) copies the merged check `gh pr view "$PR" --repo "$GH_REPO" --json mergedAt ...` into `cmd_terminal` with a different failure handler.
- `WRITE_VERB_CLASSIFICATION` lists every `gh pr` or `gh api` line of the skills, commands and agents by exact stripped text, so the new line is unlisted and `test_every_write_verb_hit_is_classified` fails.
- Tasks 12 and 13 need `tests/skills/test_worker_contract.py` to pass in full (P:192, P:211).
- No task adds the entry.

Evidence: `tests/skills/test_worker_contract.py:2815-2887, 4296-4313`; P:49, P:192, P:211.

Repair (to a copy of the plan): in Task 12, add a `WRITE_VERB_CLASSIFICATION` entry (category `never-worker`, reason `_CLOSEOUT_REASON`) for the exact text of every new `gh pr` or `gh api` line in `settle.sh` (and any new prose line holding those verbs in the skill, command or agents), after Task 2 fixes their text; no stale entry may remain.

## Medium findings

These are real defects that no named task, acceptance check or decision rests on. They are reported, not repaired.

### M-6. Gate 6 leaves an absent `dispatch=` value unspecified

Grade: Medium: correcting it changes no named task, decision or acceptance check (it aligns Task 2 with DD-5). Category: missing-requirement.

- DD-5 says "Only `completed` passes" (S:54).
- The gate table says "other than `completed` (or none)" (S:124), and the plan says "other than `completed`" (P:49).
- `task_out` prints `dispatch=` only when `DISPATCH_STATE` is non-empty (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1142`).
- A TASK line without `dispatch=` could pass gate 6 on a literal reading of the plan's wording.
- Task 8's tests cover only `dispatched` and `failed` (S:352).
- Gates 10 to 12 still require one `reclaimable` row.

Evidence: S:54, S:124, S:352; P:49; `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1142`.

### M-7. "No send ever targets a released terminal" is not carried

Grade: Medium. Category: missing-requirement. Refs: REQ-1209003, INF-060.

- The design adds the acceptance requirement that no send ever targets a released terminal (S:329).
- No task or acceptance line of the plan carries it; Tasks 7 and 12 (P:121, P:189-194) preserve and test the contract changes but not this check.
- Task 14 carries the three owner questions OI-1 to OI-3 (P:220-225), not this requirement.

Evidence: S:329; P:121, P:189-194, P:220-225.

### M-8. `make lint` and the other format checks are not run

Grade: Medium. Category: missing-requirement.

- `make lint`, listed in the design's final checks (S:423), is not in Task 13's checks (P:206-212).
- CI also runs `ruff format --check` and pre-commit runs ruff-format and shellcheck; the plan runs none of them.

Evidence: S:423; P:206-212; INV-008 (`Makefile:48-50`, `.github/workflows/test.yml:104-106`, `.pre-commit-config.yaml:118-134`).

### M-9. New wording can fail the repo-flag scans

Grade: Medium. Category: other. Found by the invariant probe (INV-006), not by a reviewer.

- New text naming `gh pr view` or `gh issue view` without `--repo` in `settle.sh` comments or in the skill and command markdown fails the repo-flag scans.
- The plan does not ask for `gh` text itself, but the comment that Task 2 asks for (a note that the checks mirror `cmd_task`, P:49) and the gate meanings that Task 3 writes into `refs/settle.md` (P:67) are likely to name `gh pr view` or `gh issue view`, and the plan does not warn of the scans.

Evidence: `tests/skills/test_closeout_protocol.py:1461-1464, 4124-4132`; P:49, P:67.

### M-10. The re-check of issues 869 and 881 before the final push is not carried

Grade: Medium. Category: missing-requirement.

- The design asks for a re-check of neighbouring issues 869 and 881 before the final push (S:426).
- The plan only rereads files before editing (P:20).
- Neither Task 13's final checks (P:206-212) nor Task 14's notes (P:220-225) hold the pre-push re-check.

Evidence: S:426; P:20; P:206-212; P:220-225.

## Notes

- N-1: the OI-10 follow-up (a Run past 100 rows makes `cmd_task`'s unpaged lookup keep the terminal) is in design section 11 (S:77, S:406) but not in Task 14's body or acceptance (P:220-225).
- N-2: the constraint (P:19) says to edit only under `src/superclaude/`, `tests/` and `docs/`, but Task 14 writes `./artifacts/pr-notes.md` in the task package (P:220).
- N-3: Task 13 depends only on Tasks 7 and 5 (P:200) but runs all three test files (P:211), which also need Tasks 10 to 12 done.
- N-4: terminal wording added to `SKILL.md` in Task 4 (P:82) must not hold a `why=<token>` outside the 16 tokens and `gh_failed`, or the token test fails (`tests/skills/test_closeout_protocol.py:3844-3845`); Task 4 does not say so.
- N-5: Task 2 edits the `settle.sh` header Writes line (P:51); naming `worker-release` there would make two occurrences against the once-only count the plan requires (P:21, P:57).
- N-6: `docs/user-guide/commands.md:107` still describes closeout without a terminal release; Task 13 edits only lines 392 to 432 of that file (P:204).
- N-7: reviewer 2 labelled its `make lint` and pre-push re-check rows MEDIUM while flagging them blocking (`.dev/reflect/pre-designSpec-20261211162724/adversarial/adversarial/variant-2-original.md:31`, `:34`, `:61` and `:64`). This is a label difference only; their adjudicated grade is Medium (M-8, M-10).

## Not checked

- No command, test, Git operation or edit was run. The live checks V-1 and V-2 remain unverified.
- The repairs of M-1 to M-5 together answer INV-019: the original four repairs were not sufficient without M-5 and the third test of M-2. Their sufficiency is shown only when the repaired plan's checks run.
- Citations are as re-read on 2026-12-11; that the files did not change between the snapshot and the reviewers' reads is not established (A-003), and no drift was found.

## Findings block (merged, findings-v2)

```findings-v2
{"id":"M-1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"make build-plugin writes only dist/plugins/superclaude; nothing writes the tracked plugins/superclaude copies the byte-copy test compares over the whole closeout skill tree. Tasks 5, 11 and 13 rely on the build, P:19 forbids hand edits, and Task 13 edits PROVENANCE.md after Task 5.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":95,"line_end":101,"quote":"Then run `make build-plugin` so the tracked copies"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":19,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":179,"line_end":179},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":204,"line_end":211},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":21,"line_end":21},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":423,"line_end":423}]}
{"id":"M-2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"After Task 2 adds worker-release and Task 3 adds the terminal: group, three existing tests fail (source scan, NEVER_IN_A_SCRIPT, template key set). Task 10 fixes them only after Tasks 8 and 9, whose whole-file pytest runs must pass, and Task 10 depends on Task 9.","refs":["REQ-1209004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":139,"line_end":139,"quote":"uv run pytest tests/skills/test_closeout_protocol.py -q"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":154,"line_end":154},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":158,"line_end":162},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":365,"line_end":366}]}
{"id":"M-3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 10 pins the never-a-worker sentence of the skill and the command, but SKILL.md holds no such sentence and neither Task 4 nor design section 6 adds one; only commands/closeout.md:19 has it, so the skill half of the pin cannot pass.","refs":["REQ-1209003"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":254,"line_end":279},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":162,"line_end":162,"quote":"the never-a-worker sentence of the skill and the command is pinned"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":82,"line_end":82},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":361,"line_end":361}]}
{"id":"M-4","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 pins the literal /sc:closeout itself ends, but the O9 text Task 6 copies has a backtick after /sc:closeout and the checker uses plain substring tests; the O9 row holds one phrase string, so the second pin can only be an added limit.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":189,"line_end":192,"quote":"the key phrase `/sc:closeout itself ends`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":109,"line_end":109},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":310,"line_end":312}]}
{"id":"M-5","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 2 copies the gh pr view --json mergedAt check into cmd_terminal with a new failure handler. WRITE_VERB_CLASSIFICATION lists every gh pr line by exact text, so test_every_write_verb_hit_is_classified fails; Tasks 12 and 13 need the file to pass and no task adds the entry.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":49,"line_end":49},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":192,"line_end":192},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":211,"line_end":211}]}
{"id":"M-6","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 2 applies dispatch_not_completed only to a dispatch= value other than completed; DD-5 says only completed passes and the gate table adds (or none). A TASK line without dispatch= could pass gate 6 on a literal reading; Task 8 tests only dispatched and failed. Gates 10 to 12 still apply.","refs":["REQ-1209001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":49,"line_end":49,"quote":"`dispatch_not_completed` for a `dispatch=` value other than `completed`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":54,"line_end":54,"quote":"Only `completed` passes"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":124,"line_end":124},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":352,"line_end":352}]}
{"id":"M-7","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The design adds the acceptance requirement that no send ever targets a released terminal; no task, acceptance line or test of the plan carries it, and Task 14 carries the owner questions OI-1 to OI-3 but not this requirement.","refs":["REQ-1209003","INF-060"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":329,"line_end":329,"quote":"no send ever targets a released terminal"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":121,"line_end":121},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":220,"line_end":225}]}
{"id":"M-8","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"make lint, listed in the design's final checks, is absent from Task 13; CI also runs ruff format --check and pre-commit runs ruff-format and shellcheck, none of which the plan runs.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":423,"line_end":423},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":206,"line_end":212}]}
{"id":"M-9","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"New text naming gh pr view or gh issue view without --repo fails the repo-flag scans of test_closeout_protocol.py; the plan does not ask for gh text, but Task 2's comment and Task 3's refs/settle.md gate meanings are likely to name those commands, and it does not warn of the scans.","refs":["REQ-1209001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":49,"line_end":49},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":67,"line_end":67}]}
{"id":"M-10","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The design's re-check of issues 869 and 881 before the final push is not carried; the plan only rereads files before editing, and neither Task 13's checks nor Task 14's notes hold the pre-push re-check.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":426,"line_end":426,"quote":"Neighbouring work to re-check before the final push"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":20,"line_end":20},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":206,"line_end":212}]}
{"id":"N-1","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Follow-up OI-10 (a Run past 100 rows makes cmd_task's unpaged lookup keep the terminal) is in design section 11 but not in Task 14's body or acceptance.","refs":["REQ-1209005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":220,"line_end":225},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":77,"line_end":77},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":406,"line_end":406}]}
{"id":"N-2","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The constraint says to edit only under src/superclaude/, tests/ and docs/, but Task 14 writes ./artifacts/pr-notes.md in the task package.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":19,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":220,"line_end":220}]}
{"id":"N-3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 13 depends only on Tasks 7 and 5 but runs all three test files, which also need Tasks 10, 11 and 12 done.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":200,"line_end":200},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":211,"line_end":211}]}
{"id":"N-4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Terminal wording added to SKILL.md in Task 4 must not hold a why=<token> outside the 16 tokens and gh_failed, or the token test of test_closeout_protocol.py fails; Task 4 does not say so.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":82,"line_end":87}]}
{"id":"N-5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 2 edits the settle.sh header Writes line; naming worker-release there would make two occurrences against the once-only count the plan requires.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":51,"line_end":51},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":21,"line_end":21},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":57,"line_end":57}]}
{"id":"N-6","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"docs/user-guide/commands.md:107 still describes closeout without a terminal release; Task 13 edits only lines 392 to 432 of that file.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":204,"line_end":204}]}
{"id":"N-7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Reviewer 2 labelled its make lint and pre-push re-check rows MEDIUM while flagging them blocking; a label difference only. Their adjudicated grade is Medium (M-8, M-10), with no change to the plan.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":423,"line_end":423},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":426,"line_end":426}]}
```


## Inferred requirements (Pass 2)

| id | quote | citation | match result |
|---|---|---|---|
| INF-001 | After a done closeout of a merged pull request, `/sc:closeout` itself ends the finished worker's terminal with Orca's `worker-release`, reports what it did in a new `terminal` field of its result, and keeps the terminal, saying why, in every other case. | source.md:10 | Task 13 (containment, 0.8) |
| INF-002 | closeout releases on the done path, and the coordinator releases only a terminal that closeout kept, before a hand-back round or on the person's own order (decision D2 of the owner's block). | source.md:10 | Task 7 (containment, 0.75) |
| INF-003 | new `cmd_terminal`, helpers, header, usage line, dispatcher | source.md:14 | Task 2 (containment, 0.857) |
| INF-004 | wave 2 step (e); Will Not line 118; Orca scope line 124; Will Do line; files row line 41 | source.md:15 | Task 4 (containment, 0.9) |
| INF-005 | option `--handback-clear`; `--dispatch` row; Usage and argument-hint; Will Not line 75; Orca scope line 81; Will line | source.md:16 | Task 5 (containment, 1.0) |
| INF-006 | `closeout.terminal` field, the `TERMINAL` line, token rows, direct-script route | source.md:17 | Task 3 (containment, 0.889) |
| INF-007 | O9 (326); Closeout (451); Merge check (458); Terminal settlement (461) | source.md:18 | Task 6 (containment, 0.8) |
| INF-008 | regenerated, never hand-edited (they hold the old lines at 75, 81, 118 and 124) | source.md:21 | none (none, 0.5) |
| INF-009 | Not touched: `scripts/worktree_cleanup.py` (the lock file is never whitelisted, #881), `cmd_task` output, `check` (still two items), the coordinator's Terminal accounting duty (WC:462). | source.md:23 | none (none, 0.429) |
| INF-010 | An empty value, a leading `-` (so `--run` and `--json` can never become an Orca flag), or any other character is `SETTLE_FAIL usage`, exit 2. | source.md:90 | Task 1 (containment, 0.615) |
| INF-011 | Stdout: exactly one line. Stderr: details. Exit 0 for `released`, `already_gone`, `not_applicable` and `kept`; exit 1 for `failed`; exit 2 for usage. | source.md:91 | Task 2 (containment, 0.769) |
| INF-012 | `merge_differs`, `receipt_invalid`, `not_done`, `unclear`, `done_unproven`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open`, `dispatch_not_completed`, `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed`, `no_orca`, `no_orca_run`, `identity_uncertain`, `shared_handle`, `not_releasable` (19 printed by the script), and `not_reached` (set only by the skill, never printed by the script) | source.md:107 | Task 2 (containment, 0.654) |
| INF-013 | One token per gate; the person's keep order and an open S14 ask have no token of their own because the attestation covers them (DD-9). | source.md:110 | none (none, 0.4) |
| INF-014 | First match wins. Nothing is read or written past the gate that matched. | source.md:114 | none (none, 0.333) |
| INF-015 | receipts malformed: a line that is not `ISSUE`, `TASK` or `AUDIT`; no `ISSUE` line; more than two `ISSUE` lines or more than one `TASK` or `AUDIT` line | source.md:121 | Task 2 (containment, 0.778) |
| INF-016 | final `ISSUE` line: `settled how=left_open` is `not_done`; any `escalated` line is `unclear`; no done proof (4.4) is `done_unproven` | source.md:122 | Task 2 (containment, 0.909) |
| INF-017 | audit: `AUDIT flagged` is `handback_pending`; `AUDIT escalated` is `audit_escalated`; a final `ISSUE` with `links=closing` and no `AUDIT` line is `audit_missing` | source.md:123 | Task 2 (containment, 0.727) |
| INF-018 | task: no `TASK` line, `escalated`, `none_found`, or `already_final how=already_failed` is `task_open`; a `dispatch=` value on the `TASK` line other than `completed` (or none) is `dispatch_not_completed` | source.md:124 | Task 2 (containment, 0.667) |
| INF-019 | \| 7 \| no `--handback-clear` \| none \| `kept why=handback_unknown` \| | source.md:125 | Task 2 (containment, 0.8) |
| INF-020 | fresh reads: `gh pr view <PR> --repo <R> --json mergedAt` as at `settle.sh:1192-1194` (empty is `not_merged`; failed or malformed is `lookup_failed`) | source.md:126 | Task 2 (containment, 0.882) |
| INF-021 | snapshot (4.5): any page failed, not `ok`, not `bound`, total changed, cursor cycle, over 10 pages, or rows collected not equal to the total is `lookup_failed`; zero rows or more than one row for the Dispatch, or an empty handle is `identity_uncertain` | source.md:128 | Task 9 (containment, 0.909) |
| INF-022 | the row: `terminalState` `released` is `already_gone how=already_released` with no release call; another row with the same handle and a `terminalState` other than `released` is `shared_handle` | source.md:129 | Task 1 (containment, 1.0) |
| INF-023 | re-read all pages right before the release and run gates 10 and 11 again; a change is reported by the gate it trips | source.md:130 | none (none, 0.538) |
| INF-024 | Gates 0 to 7 make no `gh` and no `orca` call. Gates 3 to 7 never authorize a release; they only keep. | source.md:133 | Task 2 (containment, 0.7) |
| INF-025 | No title, issue number, worktree name or first-row fallback identifies the target. A remote row never authorizes the release of a local terminal (no `--include-remote`). | source.md:135 | none (none, 0.412) |
| INF-026 | (a) `settled` with `how=closed_now`; | source.md:141 | Task 1 (containment, 1.0) |
| INF-027 | (b) `already_final` with `how=already_closed` and `note=posted` or `note=already_there`; | source.md:142 | Task 1 (containment, 1.0) |
| INF-028 | (c) `already_final` with `how=already_closed` and an `AUDIT clear` line with `how=done` and the same `n=`. | source.md:143 | Task 1 (containment, 1.0) |
| INF-029 | In every case the line must not carry `reason=NOT_PLANNED` (the line prints `reason=` at `settle.sh:858`), and gate 8 re-reads the issue. | source.md:145 | Task 2 (containment, 0.615) |
| INF-030 | Every page must have `ok` true, `scope.source` `bound`, the same `page.total` as page 1, and a cursor not seen before (matching `^[A-Za-z0-9_=-]+$` and not starting with `-`). At most 10 pages. | source.md:152 | Task 1 (containment, 0.938) |
| INF-031 | `orca orchestration worker-release --dispatch <ID> --json`, once. Exit 1 is `failed why=release_unknown`; any other non-zero exit is `failed why=release_failed`; the answer is not parsed. | source.md:154 | Task 2 (containment, 0.867) |
| INF-032 | A row showing `terminalState` `released` is `released how=released state=released`; an unreadable or incomplete snapshot is `failed why=readback_failed`; any other state is `failed why=release_failed state=<state>`. | source.md:155 | Task 2 (containment, 0.636) |
| INF-033 | No retry and no `--retry-request`. The only flags passed are those above. | source.md:157 | Task 1 (containment, 0.6) |
| INF-034 | Never `--run`, `--terminal-state`, `--include-remote`, `--limit`, `--retry-request`, `--pairing-code`, `--environment`, `--issue` or `--pr`. | source.md:157 | Task 1 (containment, 0.643) |
| INF-035 | `settle.sh` may call exactly `run-current`, `worker-list`, `task-list`, `task-update` and `worker-release`; `worker-release` appears once in the file, inside `cmd_terminal`. | source.md:157 | Task 10 (containment, 0.8) |
| INF-036 | Second, `cmd_task` is not refactored: the merged check and the Orca-run check (`settle.sh:1190-1201`) are copied into `cmd_terminal` with a comment that they mirror `cmd_task` | source.md:250 | Task 2 (containment, 0.812) |
| INF-037 | the usage block (`:14-18`) gains the `terminal` line | source.md:252 | Task 2 (containment, 0.857) |
| INF-038 | the main usage string (`:1256`) and the dispatcher (`:1259-1266`) gain `terminal`. | source.md:252 | none (none, 0.556) |
| INF-039 | Pass `--dispatch` and `--handback-clear` exactly when the command received them. | source.md:260 | Task 1 (containment, 0.625) |
| INF-040 | Run it on every run that did not stop, so the block always says what happened to the terminal. | source.md:260 | Task 3 (containment, 0.714) |
| INF-041 | Stop, abandon or message a worker or its Dispatch, or release a worker's terminal in any way other than `settle.sh terminal`. | source.md:266 | Task 4 (containment, 0.9) |
| INF-042 | Under the owner's standing order of 2026-12-04 (O9) that step releases only the one Dispatch passed as `--dispatch`, with Orca's release operation, only after a done closeout of a merged pull request with no hand-back pending, and never ends a terminal with the terminal close command. | source.md:266 | Task 6 (containment, 0.929) |
| INF-043 | Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`. | source.md:268 | Task 4 (containment, 1.0) |
| INF-044 | Release the finished worker's terminal after a done closeout, or keep it and say why, in the `terminal` field of the result. | source.md:270 | Task 4 (containment, 1.0) |
| INF-045 | Attests that you read the coordinator's run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order to keep or not release this terminal or issue, and no open terminal ask. Without it closeout keeps the terminal. | source.md:274 | Task 7 (containment, 0.64) |
| INF-046 | The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal | source.md:275 | Task 5 (containment, 1.0) |
| INF-047 | Line budget: 98 lines today; the option row and the Will bullet make exactly 100, the cap tested at `tests/commands/test_closeout_command.py:107-108`. | source.md:277 | Task 5 (containment, 0.737) |
| INF-048 | gains, after `closeout.task`: `\| closeout.terminal \| status, detail, dispatch_id, handle, state \|` | source.md:283 | Task 3 (containment, 0.889) |
| INF-049 | A skill STOP prints all five keys `null` (no terminal step ran, so nothing is observed). A usage stop still prints no block. | source.md:286 | Task 3 (containment, 0.714) |
| INF-050 | The terminal is not an item, like `closeout.audit` (`refs/result.md:26`): it adds no `escalations` entry and never turns `complete` into `partial`, also when it is `failed`. | source.md:287 | Task 3 (containment, 0.765) |
| INF-051 | after the `task:` group (`:22-26`) and before `escalations` (`:27`) | source.md:291 | Task 3 (containment, 1.0) |
| INF-052 | Rule for all of them: every phrase a test pins stays word for word, and the closed vocabulary of the Terminal settlement lines stays exactly the 13 backticked hyphenated tokens of `tests/skills/test_worker_contract.py:5995-6034`. | source.md:306 | none (none, 0.522) |
| INF-053 | it never uses the terminal close command, closeout does not either | source.md:310 | Task 6 (containment, 1.0) |
| INF-054 | It passes `--handback-clear` with it only after it read its run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order of the person to keep that terminal or issue, and no open terminal ask. | source.md:314 | Task 7 (containment, 0.65) |
| INF-055 | The release asks the person nothing. It happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. | source.md:321 | Task 7 (containment, 1.0) |
| INF-056 | a Dispatch whose field shows `released` or `already_gone` is never released again by the coordinator. | source.md:322 | Task 7 (containment, 1.0) |
| INF-057 | `/sc:closeout` stays on the never-as-worker list: a worker never runs it, so closeout never releases a worker's own terminal. | source.md:323 | Task 7 (containment, 1.0) |
| INF-058 | A terminal kept this way is released by the coordinator only before a hand-back round starts, or on the person's own order. | source.md:324 | Task 7 (containment, 1.0) |
| INF-059 | `not_applicable` writes no mark and is reported once. | source.md:325 | none (none, 0.5) |
| INF-060 | it adds the acceptance requirement that no send ever targets a released terminal. | source.md:329 | none (none, 0.5) |
| INF-061 | `scripts/worktree_cleanup.py` never names `scheduled_tasks` (true today, a static test keeps it true) | source.md:361 | Task 10 (containment, 0.818) |
| INF-062 | `test_settle_script_source_scan` (`:1433`): drops `worker-release` from its list (`:1438`) and asserts it occurs once, inside `cmd_terminal`. | source.md:365 | Task 10 (containment, 1.0) |
| INF-063 | The closed vocabulary test (`:6030`) must pass unchanged. No existing pin or mutation (`:5691-5700`) is removed. | source.md:377 | none (none, 0.417) |
| INF-064 | one end-to-end done closeout on a test Run with `--dispatch` and `--handback-clear`. | source.md:400 | Task 5 (containment, 1.0) |
| INF-065 | Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. | source.md:424 | none (none, 0.556) |

Postscript: no inferred row was dropped by the evidence validator (65 of 65 quotes matched their cited design lines). `coverage_pct_union` 0.8286, `unmapped_requirements_union` and `S_dev_density` 0.1714 stand as computed.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 76` = 0.00

No claim in this report carries the `[INFERRED]` tag; every finding rests on a cited line that was read. The inferred requirement rows above are spec-extraction rows, a separate thing.

## Recommendations

### Recommendation R-1: Replace the plugin build step by an explicit byte copy

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md` (Constraints, Task 5, Task 11, Task 13)
- **Change:** Replace `make build-plugin` in Task 5 by a `cp` of every changed closeout file into `plugins/superclaude/`, keeping the executable bit; repeat the copy at the end of Task 13; change the constraint that forbids edits under `plugins/` to allow this copy.
- **Verifier:** `cmp` over the whole `plugins/superclaude/skills/sc-closeout-protocol/` tree and `plugins/superclaude/commands/closeout.md` against `src/superclaude/`; `uv run pytest tests/commands/test_closeout_command.py -q` passes.
- **Linked deviation(s):** M-1
- **Priority:** P0

### Recommendation R-2: Move the three test edits that Tasks 2 and 3 break to the start of Task 8

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md` (Tasks 8 and 10)
- **Change:** Move the source-scan list edit, the `NEVER_IN_A_SCRIPT` split and the template key-set edit from Task 10 to the start of Task 8, and make Task 8 depend on Tasks 2 and 3.
- **Verifier:** `uv run pytest tests/skills/test_closeout_protocol.py -q` passes at the end of Task 8 and Task 9.
- **Linked deviation(s):** M-2
- **Priority:** P0

### Recommendation R-3: Narrow the never-a-worker pin to the command and the contract

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md` (Task 10)
- **Change:** Pin the never-a-worker sentence of `src/superclaude/commands/closeout.md` and the contract's never-as-worker clause; do not add a sentence to `SKILL.md`.
- **Verifier:** `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -q` passes.
- **Linked deviation(s):** M-3
- **Priority:** P0

### Recommendation R-4: Pin the O9 phrase with its backticks as a limit

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md` (Task 12)
- **Change:** Add the pin with the backticks, `` `/sc:closeout` itself ends ``, as a limit of the O9 row, and drop the words "key phrase".
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py -q` passes.
- **Linked deviation(s):** M-4
- **Priority:** P0

### Recommendation R-5: Classify the new `gh pr view` line in the write-verb table

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md` (Task 12)
- **Change:** Add a `WRITE_VERB_CLASSIFICATION` entry (category `never-worker`, reason `_CLOSEOUT_REASON`) for the exact text of every new `gh pr` or `gh api` line in `settle.sh`.
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries`.
- **Linked deviation(s):** M-5
- **Priority:** P0

### Recommendation R-6: State the gate 6 rule for an absent `dispatch=` value

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md` (Task 2, Task 8)
- **Change:** Say in Task 2 that only `completed` passes and add a Task 8 case for a TASK line without `dispatch=`.
- **Verifier:** the new Task 8 test asserts `TERMINAL kept ... why=dispatch_not_completed`.
- **Linked deviation(s):** M-6
- **Priority:** P1

### Recommendation R-7: Add the lint, format and shellcheck checks and the no-send and recheck notes

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md` (Task 13, Task 14)
- **Change:** Add `make lint`, `uv run ruff format --check src/ tests/` and `shellcheck --severity=warning` on `settle.sh` to Task 13; carry the "no send targets a released terminal" requirement and the pre-push recheck of issues 869 and 881 in Task 14's notes; warn in Tasks 2 and 3 that new `gh` text needs `--repo`.
- **Verifier:** those commands exit 0; `./artifacts/pr-notes.md` names the requirement and the recheck.
- **Linked deviation(s):** M-7, M-8, M-9, M-10
- **Priority:** P1
