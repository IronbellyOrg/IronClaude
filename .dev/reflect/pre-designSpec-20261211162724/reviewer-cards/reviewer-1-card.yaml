persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
model_observed: claude-gw-tier1b (the reviewer's own report; the sonnet alias resolves to claude-gw-tier1b[1m] in this environment)
reviewer_id: t5a-1

The plan has two blocking defects and one more that I also graded blocking. All three are acceptance checks that can't pass as written. There is also one non-blocking gate-wording gap and two minor notes. I read the plan, the spec and the cited files, and I ran nothing.

## Analysis

I traced every design decision DD-1 to DD-13 and every gate (0 to 13) to a plan task. The plan implements them faithfully. Gates 0 to 9 map to Tasks 1 and 2 and are tested in Task 8. Gates 10 to 13 map to Tasks 1 and 2 and are tested in Task 9. The token sets map to Task 3. The skill and command text maps to Tasks 4 and 5. The contract edits and their six steps map to Tasks 6 and 7. The test changes map to Tasks 8 to 12, and the documents map to Task 13. The vocabulary test's sentence split is `(?<=\.)\s+` (`tests/skills/test_worker_contract.py:6019`), so `settle.sh terminal` inside a sentence does not break the 13-token pin. The Task 7 mapping sentence keeps `shared-handle` beside `waiting-on-person`.

**F1. The plugin mirror step cannot work (blocking).**
- Plan Task 5 (line 95) says `make build-plugin` makes `plugins/superclaude/commands/closeout.md` and the plugin `SKILL.md` byte copies of the sources.
- The constraint (plan line 19) and Task 5 also forbid editing them by hand.
- `scripts/build_superclaude_plugin.py:16-17` uses `plugins/superclaude` as the input and writes to `dist/plugins/superclaude`, so it never writes into `plugins/`.
- The test at `tests/commands/test_closeout_command.py:155-163` calls `plugins/superclaude/` "a hand-maintained mirror". It compares the whole skill tree, not just two files. That includes `settle.sh`, `refs/result.md`, `refs/settle.md`, `templates/result.md` and `PROVENANCE.md`.
- Those files are all edited in Tasks 1, 2, 3 and 13.
- Task 5's `cmp` check, Task 11's "including the plugin byte-copy test, because Task 5 regenerated the plugin copies" and Task 13's final pytest all fail as written.
- The design carries the same error (`source.md:21`, `:256`, `:373`, `:423`).
- Task 13 also edits `PROVENANCE.md` after the Task 5 build step, so even a working mirror step would go stale.

**F2. Tasks 8 and 9 require a whole-file pass the plan cannot give (blocking).**
- Once Task 2 puts `worker-release` into `settle.sh`, two existing tests fail. `test_settle_script_source_scan` lists `worker-release` as banned in the script (`tests/skills/test_closeout_protocol.py:1438`). `test_scripts_hold_none_of_the_forbidden_commands` is parametrized over `SETTLE` and bans it through `NEVER_IN_A_SCRIPT` (`:4137-4158`).
- Both are changed only in Task 10 (plan line 162), which comes after Tasks 8 and 9.
- The acceptance lines "`uv run pytest tests/skills/test_closeout_protocol.py -q` passes" in Task 8 (line 139) and Task 9 (line 154) cannot pass.
- Task 1's matching claim (line 41) is fine, because no `worker-release` has been added yet.

**F3. Task 10 pins a sentence that no task adds to the skill (blocking).**
- Task 10 (line 162) pins "the never-a-worker sentence of the skill and the command".
- The command has one (`src/superclaude/commands/closeout.md:19`).
- `SKILL.md` has none: a grep for it finds nothing in the skill directory except `PROVENANCE.md`.
- Section 6 of the spec adds none, and Task 4 (line 82) adds none.
- That pin can't pass unless Task 4 adds the sentence or Task 10 narrows the pin.

**F4. Gate 6 leaves an absent `dispatch=` value unspecified (not blocking).**
- DD-5 says "Only `completed` passes" (`source.md:54`).
- The gate table says "other than `completed` (or none)" (`source.md:124`), and the plan says "other than `completed`" (line 49).
- `task_out` prints `dispatch=` only when `DISPATCH_STATE` is non-empty (`settle.sh:1142`).
- A TASK line without `dispatch=` could pass gate 6 on the plan's wording.
- The release is irreversible, and Task 8's tests cover only `dispatched` and `failed`.

**Minor notes:**
- F5: the OI-10 follow-up (a Run past 100 rows keeps the terminal) is in `source.md` section 11 but nowhere in Task 14's body or acceptance (plan lines 220-225).
- F6: the Constraints line 19 says "Edit only under `src/superclaude/`, `tests/` and `docs/`", but Task 14 writes `./artifacts/pr-notes.md` in the task package.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"make build-plugin writes to dist/ and never updates plugins/superclaude, which is a hand-maintained mirror. Task 5's cmp check, Task 11's byte-copy test and Task 13's pytest fail. The test compares the whole skill tree, and Task 13 edits PROVENANCE.md later.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":95,"line_end":101,"quote":"Then run `make build-plugin` so the tracked copies ... become byte copies"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":179,"line_end":179},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":19,"line_end":19},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":423,"line_end":423}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"After Task 2 adds worker-release to settle.sh, test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands fail. They change only in Task 10, so Task 8 and 9 acceptance (whole-file pytest passes) cannot pass.","refs":["REQ-1209004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":139,"line_end":139,"quote":"uv run pytest tests/skills/test_closeout_protocol.py -q"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":154,"line_end":154},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":162,"line_end":162},{"role":"spec","path":"tests/skills/test_closeout_protocol.py","line_start":1433,"line_end":1451}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 10 pins a never-a-worker sentence in both the skill and the command, but SKILL.md has none and neither Task 4 nor spec section 6 adds one. Only closeout.md:19 has it, so the skill half of the pin cannot pass.","refs":["REQ-1209003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":162,"line_end":162,"quote":"the never-a-worker sentence of the skill and the command is pinned"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":82,"line_end":82},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":254,"line_end":270}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Plan gate 6 says dispatch_not_completed only for a dispatch= value other than completed. DD-5 says only completed passes and the gate table says other than completed or none. A TASK line with no dispatch= is not covered by the plan or tested in Task 8, so an irreversible release could proceed.","refs":["REQ-1209001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":49,"line_end":49,"quote":"dispatch_not_completed` for a `dispatch=` value other than `completed`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":54,"line_end":54,"quote":"Only `completed` passes"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":124,"line_end":124}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The OI-10 follow-up (Run past 100 rows makes cmd_task's unpaged lookup keep the terminal) is in source.md section 11 but is not carried in Task 14's body or acceptance.","refs":["REQ-1209005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":220,"line_end":225},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md","line_start":406,"line_end":406}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The constraint says to edit only under src/superclaude/, tests/ and docs/, but Task 14 writes ./artifacts/pr-notes.md in the task package.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":19,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md","line_start":220,"line_end":220}]}
```

reviewer_model_self_report: claude-gw-tier1b (Claude model served via the tier1b gateway, 1M-context variant)
