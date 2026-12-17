2084c3ab240a63d5443c1ad47fe5b662e7b91e4f
# family probe for Task 26 attempt 5, finding F6.1 (read-only search of the eleven refs and SKILL.md; no ref edited)

## family: broad-claim

defect form: a ref sentence says how the wait `E-CLK-ITERATION-KEY` is answered (run the start again with the ruling line) or that no run folder is made for it, as if it were one stop, but the wait has two raise points. At intake step 5 (iterclick.py:1431) the ruling is passed to `state.iteration_key` and applies, and no run folder exists yet. At intake step 10, or in the `import --run` verb, `import_receipts` calls `state.iteration_key` for each receipt entry with no ruling (iterclick.py:1167). That call can raise the wait only for a receipt entry of an earlier iteration whose key or dates collide (state.py:638-643); for the run's own id the index entry already exists and state.py:600-601 returns first. A start rerun with the ruling passes it only for the run's own iteration (iterclick.py:1431), so the wait is raised again, and each rerun leaves one more run folder (made at step 6, before step 10; intake.md:36). So these sentences are false for the step-10 case: "run the start again with the ruling line" (intake.md:14, approve.md:8, SKILL.md:57) and "no run folder is made" (intake.md:35).

search command: cd src/superclaude/skills/sc-iteration-clickup-protocol && grep -nE 'ITERATION-KEY|ruling|run folder is made|iteration-key' refs/*.md SKILL.md

before-output: (run now from that folder; a long line is cut at 200 characters here only)
```
refs/approve.md:3:Increment C-2 builds the push approval line and the `adopt` and `recreate` rulings. Increment C-3 builds the rollover and hand-made approval lines and the `handled`, `decided`, `keep` and `reassign` rulings.
refs/approve.md:7:- An approval line, or a ruling other than the iteration-key ruling, in a message is answered with this sentence: "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." The session runs no verb for it.
refs/approve.md:8:- The iteration-key ruling is answered by running `intake` again (`refs/intake.md`).
refs/approve.md:12:Code of this step, not built in this version: `E-CLK-APPROVAL-REFUSED`. In this version `intake` raises it for a refused iteration-key ruling (`refs/intake.md`).
refs/intake.md:12:## The iteration-key ruling
refs/intake.md:14:When the block's `stop` is `E-CLK-ITERATION-KEY`, the approver answers with the ruling line in `escalations`. Run the same start command again with that line and the person's words:
refs/intake.md:16:`intake ... --ruling "iteration-key <iteration id> <key>" --source "<the person's quoted words>" --by <approver person id> --channel chat|relay --at <time>`
refs/intake.md:18:- For a relay add `--relayed-by <coordinator name>`. Without `--ruling` these flags are a usage error; with it `--source`, `--by`, `--channel` and `--at` are required.
refs/intake.md:20:- For an iteration with no key yet, the ruling is recorded in the team's iteration index with its quoted words and binds the iteration to that key. A relay without `--relayed-by`, or a key no iteration has, is `E-CLK-APPROVAL-REFUSED` and nothing is recorded. An iteration that already has a key keeps it and records nothing.
refs/intake.md:21:- No other ruling is built in this version.
refs/intake.md:35:5. The state root exists, is writable and sits in no git checkout (else `E-CLK-STATE-INVALID`). The iteration key is looked up or assigned (a ruling given with the start applies here; a held `writer.lock` is `E-CLK-RUN-LOCKED`). A key or dates that belong to another iteration are the wait `E-CLK-ITERATION-KEY`, and no run folder is made.
refs/return-contract.md:34:`<planning run dir>/clickup/return-contract.yaml` is written whole (temporary file, then rename). Keys: `worker_contract_version` (`"1"`), `worker_status`, `command` (the start command), `report_path` (absolute `preview.md`, else `result.md`, else null; null for the iteration-key stop), `artifacts` (an empty list), `blocked_question` (null), `reason`, then the block above.
refs/return-contract.md:42:| `stopped` | `E-CLK-ITERATION-KEY` | `partial` | null |
refs/rollover.md:11:An approver ruling (`handled`, `decided`; this version records none), live GitHub (state, state reason, the repository it is returned under), the new plan and the old mapping.
refs/rollover.md:15:1. A `handled` ruling names it: `handled-elsewhere`, with its how.
refs/rollover.md:16:2. A `decided` ruling and GitHub shows it closed with no usable reason: `done` or `cancelled` as decided.
refs/rollover.md:21:8. Closed with no reason or another one: `unclear`, until a `decided` ruling.
refs/rollover.md:34:| any story `unclear` or `unknown`, or a `keep` ruling | `leave` | the review names the story and what would settle it |
refs/rollover.md:39:`reassign` is not offered in this version: a `reassign` ruling is not applied and the item is left.
SKILL.md:31:This version is read only: it builds S0 to S4, S9 and `--status`, and it sends no write to ClickUp. S5 to S8 are not built in this version: an approval line, or any ruling but the iteration key, in a message is answered with that sentence and nothing is recorded or written.
SKILL.md:57:- `stop` is `E-CLK-ITERATION-KEY`: relay the `escalations` ruling line. DECISION NEEDED: the line asks whether to bind this iteration to that key, gives the ruling line to send and `next`.
SKILL.md:69:E-CLK-WRITER E-CLK-STATE-INVALID E-CLK-ITERATION-KEY E-CLK-PREVIOUS-MISSING
SKILL.md:97:- Resend a create whose outcome is unknown, except after the approver's `recreate` ruling.
```

coupled sites: (a line counts when it states how this wait is answered, or when a run folder exists for it; the rollover.md ruling lines, approve.md:3 and SKILL.md:69 and :97 matched the grep but are about other rulings or a bare code name, so they are not coupled. Part A is the eleven refs, part B is outside the refs)

Part A, in the refs (18):
1. intake.md:14: "When the block's `stop` is `E-CLK-ITERATION-KEY` ... Run the same start command again with that line" (the F6.1 line; says it for any such stop).
2. intake.md:16: the `intake ... --ruling "iteration-key <iteration id> <key>"` form of the answer.
3. intake.md:18: "Without `--ruling` these flags are a usage error; with it `--source`, `--by`, `--channel` and `--at` are required".
4. intake.md:19: "`--by` must be the team file's `approver`: else `E-CLK-APPROVAL-REFUSED`" (a rule of the answer).
5. intake.md:20: the ruling "binds the iteration to that key" (written about "an iteration with no key yet", which is the run's own iteration).
6. intake.md:21: "No other ruling is built in this version" (what the answer can be).
7. intake.md:25: the run folder path, and "When `resume` prints `next=intake`, S0 did not finish ... start again with `--plan-run`" (when a run folder exists after an S0 stop).
8. intake.md:29: "Before step 6 there is no run folder" (true; step 10 comes after it).
9. intake.md:35: "the wait `E-CLK-ITERATION-KEY`, and no run folder is made" (the other F6.1 phrase; true only for the step-5 raise).
10. intake.md:36: step 6 makes the run folder (so a step-10 wait leaves one).
11. approve.md:7: "a ruling other than the iteration-key ruling ... The session runs no verb for it" (the iteration-key ruling is the one that is run).
12. approve.md:8: "The iteration-key ruling is answered by running `intake` again" (same claim as intake.md:14).
13. approve.md:12: "`intake` raises [`E-CLK-APPROVAL-REFUSED`] for a refused iteration-key ruling" (a refusal that only the step-5 raise can reach).
14. return-contract.md:20: "For `next=intake`, S0 did not finish, so start again with `--plan-run`" (what to do when a run folder is left by a stopped S0).
15. return-contract.md:34: `report_path` "null for the iteration-key stop" (applies to both raise points; check it still reads true).
16. return-contract.md:42: table row `stopped` / `E-CLK-ITERATION-KEY` / `partial` (applies to both raise points).
17. import.md:3: "`intake` runs this step itself (its step 10), so in a normal start the session never calls it" (names step 10 and the verb, with its run folder, as places the import runs).
18. import.md:5: `import --run <run folder>` repeats the step; "an entry added ... is imported by a new `--plan-run` start, not by this verb" (the other way to reach the same call).
Not counted, no claim but the place a fix may need to name: intake.md:40 (step 10, "Each receipt of `receipt_imports` not yet imported is imported").

Part B, outside the refs, SKILL.md (4):
1. SKILL.md:31: "any ruling but the iteration key, in a message is answered with that sentence" (the iteration-key ruling is the one ruling a message may carry; outside the refs because it is the steps summary).
2. SKILL.md:33: "Each takes `--run <run folder>`, except `intake` (the start flags)" (when a run folder is the argument; outside the refs because it is the start-forms list).
3. SKILL.md:41: S0 row, "makes the run folder; imports receipts" (when a run folder exists, and that import is part of S0; outside the refs because it is the steps table).
4. SKILL.md:57: "`stop` is `E-CLK-ITERATION-KEY`: relay the `escalations` ruling line ... gives the ruling line to send and `next`" (the wait list; same claim as intake.md:14, outside the refs because it is the three-waits section).
Not counted, outside both SKILL.md and the refs: data/error-codes.json:123-125 says the wait is raised at "S0 of a plan-run start" and tells the person to "send the same command again" (same claim, in a data file).

coupled sites count: refs 18, outside refs 4 (SKILL.md)
