# Position paper: sonnet:architect

Position: NO (pre-plan refusals are chat-only; a record is written only once a readable plan exists).

## Position summary

Plain words first. `/sc:implement --unattended` is the mode where a coordinator (an automated Orca session that hands out work) starts a worker and then reads one result file, `<report-dir>/return-contract.yaml`, to decide what happens next. The question is what the worker does when it refuses before it has any readable plan: no source, a source file that does not exist, a banned or removed flag, an inline prompt, or `--force`.

My position (NO): such a refusal is printed in chat only, and the result file is written only once a readable plan exists. My reasons, in one paragraph each:

1. **Structure.** The coordinator's "freeze" rule (the rule that stops all work on a plan after a bad outcome) is keyed to a plan. A result file with no plan would still trigger it, and the freeze can then be lifted only by a person. A mistyped path in a brief would cost a person round trip.
2. **Honesty of the file.** A file whose plan fields are null and whose counts are zero is a record about nothing. For `--force` it would also have to carry a "blocked question" about a task that does not exist.
3. **Cost.** The helper script gets a second way to be called (no plan, no ledger, no mode), and the file is written once and never overwritten, so a mistaken early call cannot be corrected.
4. **Existing path.** The coordinator already has a defined way to handle a worker that ran nothing because its brief was wrong (retry with a fixed brief, at most 2 fixes, then the person). That path is the right one for a brief defect.

I say up front that the text of the shared rules points the other way (see the steelman and the Concessions). I argue NO because it is still the lower-risk answer for this release, not because the text is silent.

## Steelman of the opposing position

The strongest honest case for YES, as I would make it if I were assigned that side:

- **The shared rule says so.** WC-4 is titled "written on every outcome" (`/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/core/WORKER-CONTRACT.md:33`) and says in so many words: "The contract is written on success, failure, blocked and partial outcomes, including stops before any other output exists." (same file, line 38). The only carve-out is "no report directory" (line 39). YES is the literal reading; NO needs an exception written into the rule.
- **The issue says so.** UI-06: "Once a usable report directory is known, the helper writes `<report-dir>/return-contract.yaml` on every outcome, every STOP below included" (`/home/coder/workspaces/worktrees/IronClaude/issue-733/.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/source.md:41`). The UI-08 table maps `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` to `failed` and `E-NO-RULING` to `blocked` (source.md:71, 77). The issue's own mapping assumes a record exists for them.
- **The nearest sibling does it.** `/sc:workflow` writes the worker contract "on every outcome, including each pre-creation STOP (`E-NO-SOURCE`, `E-EMPTY-SOURCE`, `E-BAD-FLAG`, `E-LEGACY`, `E-PACKAGE-COLLISION`)" with the STOP code in `reason` (`/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/commands/workflow.md:91`) and `report_path: null` (`/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:71`). The same pattern holds for person-mode flag refusals in other commands, each "refused before any work (contract `worker_status: failed`, the flag in `reason`)" (for example `/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/commands/test.md:104`, `/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/commands/explain.md:104`).
- **The silent-worker problem.** With no file, the coordinator learns only from the `worker_done` message body. A file gives it a machine-readable code (`reason: E-SOURCE-MISSING`) and a stable place to look, and the kept-copy tool `superclaude contract keep` and the sweep read contracts by path (`/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/cli/contract.py:3-6`).
- **The null values are mostly already legal.** UI-07 itself allows `plan_sha256: <64 hex or null>`, `ledger_path: <path or null>` (source.md:50 and 48); `tasks_total` is an integer and 0 is an integer. Only `plan_path` is a real departure. No code in `src/superclaude/cli/sweep/` or `src/superclaude/cli/issue_watch/` reads `plan_path`, `plan_sha256` or `tasks_total` (searched; zero matches), and the only code reader of the file, `contract keep`, needs only a usable `worker_status` (`/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/cli/sweep/probes.py:837-848`).
- **The plan already built it.** Plan Task 3 and Task 4 already specify the null-plan write and its two fixtures (plan lines 73 and 100, in `/home/coder/workspaces/worktrees/IronClaude/issue-733/.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/TASK-WF-implUnattendedR1-20261214-130614.md`), after a review finding (MF-1) called the writer's inability to report these refusals "Blocking" (`.../artifacts/prior-findings.md:100-105`).

That is a strong case. The rest of this paper explains why I still think NO is the safer answer, and where YES is simply right.

## Evidence for my position (file:line each)

Short names used below: `WC` = `/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/core/WORKER-CONTRACT.md`; `ISSUE` = `/home/coder/workspaces/worktrees/IronClaude/issue-733/.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/source.md`; `PLAN` = `/home/coder/workspaces/worktrees/IronClaude/issue-733/.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/TASK-WF-implUnattendedR1-20261214-130614.md`; `SKILL` = `/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/skills/sc-implement-protocol/SKILL.md`.

**E1. The freeze rule has no way to say "there was no plan".**
- WC:343: "A plan is frozen when its latest implement contract is `blocked`, or `failed` with any STOP code other than `E-RESUME-NEEDED`." While frozen, the coordinator "dispatches no Task for that plan", and the worktree "is not merged or removed".
- WC:354: "After a stop with no halted task ... only the person's recorded instruction lifts it." A pre-plan refusal has no halted task and no ledger (SKILL:35, 36, 39, 42 give "Ledger? No" and "Product writes? No" for `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`, `E-NO-RULING`).
- ISSUE:79 repeats the rule for the new mapping: "Both `blocked` and `failed` (except `E-RESUME-NEEDED` and every `E-PLAN-NOT-REVIEWED`) freeze the plan under D2, unchanged." The authors saw that a failure before the work starts should not freeze, and exempted exactly one such case (the missing plan review). They did not exempt `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-NO-RULING`. So under YES as written, a typo in the source path writes `failed` + `E-SOURCE-MISSING`, which the freeze rule reads as a frozen plan that only a person can unfreeze. There is no plan to freeze and no ledger for the "ledger must show the matching state" check (WC:349).
- With no record, the coordinator takes a different, lighter path already in the rules (E4 below).

**E2. A `--force` or "inline prompt" record would carry invented content.**
- WC:34: `blocked_question` is required when blocked. ISSUE:71 maps `E-NO-RULING` to `blocked` ("reachable only through `--force`"). Plan line 91 builds `blocked_question` from "task id, unmet criterion or blocking finding, proposed scoped acceptance, reason, cost if wrong" (PLAN:91). Before any plan exists none of those exist. The writer would have to invent a question for a Ruling that no task is waiting for.
- A Ruling is a person's accept-or-reject decision on a halted task (ISSUE:89). `--force` before a plan is a brief defect, not a Ruling situation.

**E3. The "write once, never overwrite" design makes the extra call shape risky.**
- PLAN:73: `write` "writes `<report-dir>/return-contract.yaml` once, atomically ... and refuses to overwrite an existing contract." The same paragraph makes `--plan`, `--tasks-total`, `--mode`, `--final-review` and `--archive` all optional for the pre-source case. ISSUE:143 (UI-29) had written `write` with `--ledger ... --mode ... --final-review ... --archive ...` as required.
- Result: "no plan given" becomes a legal call. The executor is an LLM following prose; if it forgets `--plan` on a later exit, the helper accepts it and writes a permanent null-plan record for a run that had a plan. The only guard is the executor's discipline. (UNVERIFIED: the plan does not say the helper rejects a null-plan call when a ledger exists; Task 3 text at PLAN:73 does not mention such a check.)

**E4. A worker that ran nothing because of a bad brief already has a defined, cheaper path.**
- WC:337: "No contract, and a `worker_done --outcome failed` body that starts `guard refused:` ... nothing ran. The coordinator fixes the brief in a new Task (WC-6), never re-creates it unchanged, and allows at most 2 brief fixes for the same work (3 attempts); a third refusal escalates to the person."
- WC:68 (WC-5): "`--outcome failed` when ... no contract exists." And WC:39 already accepts a chat-only refusal with no file ("WC-5 then gives `failed` because no report exists"). ISSUE:41 accepts the same for a killed run ("A killed run leaves no contract; WC-5 then reports `failed`"). So "no file, `worker_done` failed with the reason in the body" is an established, accepted shape.
- Honest limit: that bullet names only the `guard refused:` case. For a pre-plan refusal that is not a guard refusal the rules say `failed` (WC:68) but give no explicit retry rule. See Concessions.

**E5. These refusals are argument-parsing errors, not run outcomes, and the helper that decides them is the same one that would write.**
- PLAN:37: `parse` itself produces the refusal text and `stop_code`. It exits 2 when the argument line is not acceptable. Under YES the path from that same unaccepted line (`report_dir`) is then used for a write. `check-dir` (PLAN:39) validates the directory (inside `.dev/`, no symlink, no `..`), which limits the harm, but the rule "an ancestor of, or equal to, the source" cannot be checked properly when the source is missing or is an inline prompt (PLAN:39 lists `--source <f>` as an input to that check; UNVERIFIED how it behaves with a nonexistent file).

**E6. Nothing in the plan or tests forces YES.**
- No code consumer reads the null fields (my search of `/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/cli/sweep/` and `.../cli/issue_watch/` for `plan_path|plan_sha256|tasks_total|halted_task` found zero matches). No existing test pins implement pre-plan records, because implement is not yet registered in `/home/coder/workspaces/worktrees/IronClaude/issue-733/tests/skills/test_worker_contract.py` (PLAN:128 adds it in Task 6). The only things pinning YES are the plan's own MF-1 fixtures (PLAN:100) and its Task 7 intake sentence (PLAN:142). Dropping YES means deleting those, not breaking old code.

## Weighing: safety / silent worker / helper cost / consistency / UI-07 and tests

**1. Safety (a record with null or fabricated values read as real).**
- The null values are honest only to a reader who knows "null means refused before any plan". The coordinator's reading rules do not say that. They key on `worker_status` and the STOP code (WC:336, WC:343). So the record is read as "an implement plan failed", and the freeze rule then treats it as a real plan (E1).
- `blocked_question` for `--force` would be invented (E2). `tasks_total: 0` is a real number that also appears, with a different meaning, for a plan with no recorded tasks (a header-only ledger gives counts of 0, PLAN:73). A reader cannot tell "no plan" from "empty plan" except by `plan_path: null`.
- Weight: moderate. A person reading the file would understand; the risk sits in the rule-reading coordinator and in a mistaken early write that cannot be overwritten (E3).

**2. Coordinator behaviour when a worker leaves no record (silent worker versus failed worker).**
- The worker is not silent. It still sends `worker_done --outcome failed` with a first sentence stating the status (WC:68). "Silent" in the liveness sense means no heartbeat and no `worker_done` (WC:170-171, S8 and S9); a pre-plan refusal ends the turn with a `worker_done`, so the sweep's S9 state ("contract present ... no `worker_done`") cannot trigger either way (WC:171).
- The remaining difference is that the reason is in a message body instead of a field. For a refusal the worker printed in chat anyway, that is acceptable (WC:39 already relies on exactly this for the missing-directory case).
- Weight: low to moderate for NO. This is YES's best practical point, and it is blunted by the fact that the one refusal where the directory is unknown must be chat-only regardless, so the coordinator needs the chat-body path anyway.

**3. Cost and risk of a special case in the helper script.**
- YES adds a second calling mode to `write` (PLAN:73): five arguments become optional, a null-plan branch, a "no ledger" branch, and two extra fixtures (PLAN:100). It also forces the intake step to run `check-dir` and `write` on every parse refusal (PLAN:142), which means a failing `parse` is no longer the end of the run.
- NO needs none of this. The helper's `write` keeps its single mode (a readable plan exists), `check-dir` and `write` run only after source resolution.
- Weight: moderate. The code is small; the risk is the mis-call in E3 and the permanent file.

**4. Consistency with the other worker commands.**
- This is where NO is weakest. Workflow (workflow.md:91), the person-mode flag refusals of explain, test, cleanup, research, recommend, auggie-review, adversarial, brainstorm and others all write the contract on pre-work refusals when a directory is known (examples: `/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/commands/explain.md:104`, `/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/commands/test.md:104`, `/home/coder/workspaces/worktrees/IronClaude/issue-733/src/superclaude/commands/research.md:124`). WC:14 says the same rule "applies to every command".
- But those commands have no freeze rule attached to their contracts. Only `/sc:implement` has D2 (WC:341-365), which treats a `failed`/`blocked` contract as a reason to stop all work on a plan. The consistency that matters here is not "every command writes a file", it is "every command's file means the same thing to the coordinator". For implement it carries an extra consequence the others do not.
- Weight: YES wins on surface consistency; NO wins on semantic consistency, but only if the owner values that over the written rule.

**5. Do the null values depart from UI-07 in a way that breaks a consumer or an existing test?**
- Departure size: `plan_sha256` null and `ledger_path` null are already allowed by UI-07 (ISSUE:48, 50). `tasks_total` 0 is an integer. Only `plan_path` null departs from the block as written (ISSUE:49 lists it as `<path as run; ...>` without null). The plan itself records this as a departure for the owner to see (PLAN:28).
- Consumers: none in code (E6). Tests: none exist for implement yet; the new ones are written by this same plan. So the departure breaks nothing today.
- Weight: neutral. This weighing does not favour NO. I do not claim it does.

## Concessions

1. **The written rules say YES.** WC:38 ("including stops before any other output exists") and ISSUE:41 (UI-06, "every STOP below included") both cover these refusals once a usable directory is known. Choosing NO means writing an exception into WORKER-CONTRACT.md for implement, and the issue's own UI-06 text has to be narrowed. That is a real cost and a real departure from the issue as the owner wrote it.
2. **Sibling commands do it, including the closest one.** Workflow writes the contract for `E-NO-SOURCE` and `E-LEGACY` (workflow.md:91). A coordinator that learns "every command leaves a file when it can" would find implement the odd one out.
3. **The no-contract path is under-specified for non-guard refusals.** WC:337 names only the `guard refused:` body. For a pre-plan refusal that is not a guard refusal, the rules say `failed` (WC:68) but state no retry rule. NO leaves that gap open. It needs one sentence in the coordinator section, or the coordinator has to improvise. (This is a cost of NO, and I count it.)
4. **A record is more machine-readable than a chat body.** A coordinator that has to parse a sentence for `E-SOURCE-MISSING` is doing the fragile thing that WC-4 was written to avoid.
5. **My strongest argument (the freeze, E1) is a gap in YES's draft, not a proof against YES.** The owner could keep YES and close the gap by adding the pre-plan codes to the freeze exemption already given to `E-PLAN-NOT-REVIEWED` (ISSUE:79). That is a small edit. If the owner would do that, my E1 argument largely disappears, and only E2 and E3 remain.
6. **No consumer breaks and no test fails under YES** (E6, weighing 5). The harm I describe is one of coordinator reading and one mis-call risk, not a present failure.
7. **UNVERIFIED items.** I did not read the not-yet-written helper, so E3's claim that nothing blocks a null-plan call after a ledger exists rests on the plan text only (PLAN:73). I did not verify how `check-dir` behaves with a nonexistent `--source` (E5). I did not open `HOW-WE-WORK.md` or the docs under `docs/` for any statement about pre-work refusals.

## Recommended answer

**NO, stated as a narrow rule.** For `/sc:implement --unattended`: a refusal that happens before source resolution has produced a readable plan file (`E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`, the `--force` refusal `E-NO-RULING`, and the parse refusals) is printed in chat and reported through `worker_done --outcome failed` with the STOP code in the first sentence. No `return-contract.yaml` is written. The helper's `write` keeps one mode: a readable plan exists. From that point (a plan file that can be read and hashed, including `E-NO-TASKS`, `E-NO-AC`, `E-MANAGED-*`, `E-LEDGER-*`), the record is written on every outcome as UI-06 says.

Two edits come with it, so NO is not left half-done: (a) one sentence in the WC-4 text and in the implement `## Unattended mode` section naming this exception; (b) one sentence in the coordinator section (WC:337 area) saying a pre-plan refusal with no contract is handled like a brief fix (new Task, at most 2 fixes, then the person), and is never a freeze.

If the owner rejects NO, the closest acceptable alternative is **YES with a freeze carve-out**: write the record, but add `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-NO-RULING` raised before a plan exists to the freeze exemption beside `E-PLAN-NOT-REVIEWED` (ISSUE:79 and WC:343), and make `--force` before a plan `failed`, not `blocked`, so no invented question is needed. Plain YES, with the freeze rule untouched, is the one option I advise against.

## Conditions under which my answer would change

- The owner adds the freeze carve-out above, or states that a null `plan_path` means "nothing to freeze". Then E1 is closed and I would move to YES, because the written rules (WC:38, ISSUE:41) and the sibling commands favour it.
- The helper's `write` is shown to reject a null-plan call when a ledger or plan file exists in the checkout for the same run. Then E3 is closed.
- Evidence that coordinators in practice cannot act on a `worker_done` body alone for non-guard refusals (for example a test or a real run where the coordinator stalls on "no contract"). Then the gap in Concession 3 outweighs my cost arguments and I would move to YES.
- The owner decides that consistency of "every command leaves a file" matters more than coordinator semantics. That is a value choice, not an evidence point, and it decides for YES.
