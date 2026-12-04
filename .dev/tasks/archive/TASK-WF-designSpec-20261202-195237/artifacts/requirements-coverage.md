# Requirement coverage: design spec (./source.md) to tasks (second plan)

Ids are defined in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md`. Ids removed by owner revision 1 or decisions 1 (FR-18 to FR-21, FR-28, TR-10, TR-11, TR-13, TR-14, TR-16, TR-18, WR-01 to WR-11, OD-1, OD-2, OD-5) have no task on purpose. This table is the first plan's table with the changes of section 12 of `./source.md` applied (marked "changed").

| Id | Task(s) |
|---|---|
| FR-01 | Task 2, Task 6 |
| FR-02 | Task 3 |
| FR-03 | Task 3 |
| FR-04 | Task 2 |
| FR-05 | Task 2 |
| FR-06 | Task 3, Task 6 |
| FR-07 | Task 3 |
| FR-08 | Task 11 |
| FR-09 | Task 11 |
| FR-10 | Task 11 |
| FR-11 | Task 7 |
| FR-12 | Task 11, Task 12 |
| FR-13 | Task 9 |
| FR-14 | Task 6, Task 7, Task 9 |
| FR-15 | Task 11 (hash of the final file from step 4a), Task 12 (changed) |
| FR-16 | Task 12 |
| FR-17 | Task 11 (the `Route floor:` line on a passing check, changed), Task 12 |
| FR-22 | Task 12 |
| FR-23 | Task 14, Task 15, Task 16 |
| FR-24 | Task 17 |
| FR-25 | Task 17 |
| FR-26 | Task 18 |
| FR-27 | Task 4, Task 11 |
| FR-29 | Task 4 |
| FR-30 | Task 6, Task 7, Task 9 |
| SK-01 | Task 3, Task 11 |
| SK-02 | Task 1, Task 11, Task 12 |
| TR-01 | Task 5 |
| TR-02 | Task 5 |
| TR-03 | Task 5 |
| TR-04 | Task 5 (the unreadable-Type pair is pinned, changed) |
| TR-05 | Task 8 (a refused handoff writes no record), Task 13 (the claim text says one rewrite then STOP before Wave 6) |
| TR-06 | Task 5, Task 8 |
| TR-07 | Task 8 (verb and handoff-create), Task 10 (launch parity case, changed) |
| TR-08 | Task 9, Task 10 |
| TR-09 | Task 10 |
| TR-12 | Task 8 |
| TR-15 | Task 13 |
| TR-17 | Task 13 |
| TR-19 | Task 13 |
| TR-20 | Task 5 |
| TR-21 | Task 5 |
| TR-22 | Task 19 |
| TR-23 | Task 19 |
| TR-24 | Task 19 |
| TR-25 | Task 18 (the existing mirror test `test_closeout_plugin_mirror_is_a_byte_copy_of_src` must pass) |
| TR-26 | Task 5 |
| TR-27 | Task 1 |
| TR-28 | Task 5 |
| TR-29 | Task 5, Task 8 (handoff-create and the verb without `--launch-prompt`), Task 10 (launch, changed) |
| TR-30 | Task 5, Task 8, Task 10 |
| TR-31 | Task 5 |
| Acceptance criterion 9 (`make sync-dev` and `make verify-sync`) | Task 12 (sync), Task 19 (sync and verify after the last edit, changed) |

Section 12 of `./source.md` (the review of the first plan):

| Finding | Task(s) |
|---|---|
| F-01 test pin at `test_closeout_protocol.py:3858` | Task 17 (changed), Task 19 |
| F-02 eight rows at Task 3, ninth row at Task 4 | Task 3, Task 4 |
| F-03 TR-29 at launch and at the verb | Task 8, Task 10 |
| F-04 hash of the final file | Task 11, Task 12, Task 13 |
| F-05 three-site parity | Task 10 |
| F-06 unreadable Type pair | Task 5 |
| F-07 `make verify-sync` | Task 19 |
| F-08 `--json` prints only the object | Task 6 |
| F-09 held chain carries `--output` and the append | Task 5 |
| F-10 line 23 of the closeout design left alone | Task 17 |
| F-11 malformed-step sentence in the guarantee | Task 11, Task 13 |
| F-12 stub in the same task as the launch change | Task 9 |
| F-13 order of the floor check against `bad-level` | Task 7, Task 8 |
| F-15 every default row parses | Task 2, Task 5 |
| F-14 three user docs | not in this plan (follow-up for the owner, stated in Constraints) |

Owner decisions of `.dev/issues/1083/owner-decisions-1.md`:

| Decision | Task(s) |
|---|---|
| 1 Card moving untouched | Constraints, Task 1, Task 3, Task 11, Task 12 |
| 2 Enforce the design carry, non-stage claims only | Task 4, Task 7, Task 9 |
| 3 `--pipeline none` and a typed `--stage` outside the floor, stated in the guarantee | Task 11, Task 13 |
| 4 Follow-up issue filed by the coordinator | Constraints (not done by this plan) |
| 5 `/sc:task` added to the build set | Task 3, Task 5 |
| 6 One sentence added to `done-check.md` | Task 17, Task 19 |
| 7 Closeout change stays in this fix | Task 17, Task 18, Task 19 |

Readings and deviations recorded for review:

- The design puts the launch tests in `tests/skills/test_launch_prompt_handoff.py`; that file tests `render_prompt` only. The real launch tests are in `tests/skills/test_issue_orca_worktree.py`, so Tasks 9 and 10 use that file (a Necessary deviation).
- Existing tests would break without fixture changes: the `handoff-create` tests write placeholder input files (Task 8), the launch tests could pick up a real `superclaude` on PATH (Task 9, a stub added in the same task as the launch change), and `tests/skills/test_closeout_protocol.py:3858` pins a phrase Task 17 changes (repaired in Task 17).
- Wave 5 step 2a treats exit 2 (unreadable input) or a missing command as a STOP `E-ROUTE-FLOOR`, which the design states for `launch` and `handoff-create` but not for step 2a (fail closed, same as the other two sites). Step 4a repeats the check on the final file only to take its hash.
- `handoff-create` maps a bad-input result to the refusal `route-floor-unchecked`; the design names only `route-floor`.
- TR-05 ("fails step 2a twice") describes a model-run flow and cannot be run as a test; the plan covers it by pinning the claim text and by the handoff refusal test.
- `docs/user-guide/cli-groups.md:84` already omits several `issue-pipeline` verbs (for example `handoff-create`); it is not updated by this plan.
