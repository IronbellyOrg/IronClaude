# Position paper: opus:architect

Debate: issue 733, decision 4 (what `/sc:implement --unattended` leaves behind when it refuses before any plan exists).
Side argued: YES (write the result record with plan_sha256 null, plan_path null, tasks_total 0, when a usable report directory is known).
Persona: architect (structure, dependencies, long-term impact).

<!-- sections appended below -->

## Terms used

- **Worker**: a Claude session started by the coordinator to run one command for one Task, with no person watching.
- **Coordinator**: the session that hands out Tasks, reads each worker's result and decides what runs next.
- **Result record** (the "contract"): the file `<report-dir>/return-contract.yaml` that a worker command writes so the coordinator can read the outcome.
- **Report directory**: the one folder the brief passes with `--report-dir`; the result record goes there.
- **Pre-plan refusal**: a stop of `/sc:implement --unattended` before source resolution has produced a readable plan file: `E-NO-SOURCE` (no source, or an inline prompt), `E-SOURCE-MISSING` (the named file does not exist), `E-LEGACY` (a removed flag), `E-NO-RULING` (the `--force` flag), and the argument-parse refusals.
- **UI-07**: the field list the issue's source gives for the implement part of the result record.

## Position summary

YES. When `/sc:implement --unattended` refuses before any plan exists, and a usable `--report-dir` is known, it should write the result record with `worker_status` from the closed stop mapping, the stop code in `reason` and `implement.stop_code`, and `implement.plan_sha256: null`, `implement.plan_path: null`, `implement.tasks_total: 0`. When no usable report directory exists (missing, given twice, or failing the directory check), the refusal stays chat-only, exactly as the shared worker rules already say.

The reasons, in one paragraph: the shared worker rules already require this for every command ("including stops before any other output exists", and the person-mode flag rule that writes a `failed` record for a refusal "before any work"); the issue's own requirements already require it (UI-06 "every STOP below included", with `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-NO-RULING` listed in the UI-08 table); the nearest sibling command, `/sc:workflow`, does exactly this for the same stop codes and a test pins it; and the alternative (no record) makes a refusal look the same to the coordinator as a crashed worker, which pushes the coordinator toward resuming or re-running a brief that can never succeed. The null values are the honest encoding of "there is no plan", they collide with no existing reader (no code under `src/superclaude/cli/issue_watch/` reads any implement result record), and the helper cost is a few defaults on flags the plan already makes optional.

## Steelman of the opposing position

The strongest honest case for NO (pre-plan refusals are reported in chat only; a result record exists only once a readable plan exists):

1. **An implement record is a claim anchored to a ledger, and here there is nothing to anchor it to.** The issue says "The contract is a claim and the ledger is the proof" (`.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/source.md:148`, UI-30(e)). Every other implement outcome can be checked against a ledger and a plan hash. A pre-plan record cannot be checked against anything, so it is a claim with no proof, written by a run that never started.
2. **The null and zero values do not fit UI-07 and can be misread.** UI-07 types `plan_path` as `<path as run; ...>` with no null form and `tasks_total` as `<int>` (`source.md:49`, `source.md:52`). A `tasks_total: 0` is a count that was never taken; it looks the same as a real plan with zero tasks (`E-NO-TASKS`, `source.md:77`). A careless reader that compares `tasks_complete` to `tasks_total` sees `0 == 0` and could think "all tasks done". The plan itself admits the departure and lists it for the owner's confirmation (`.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/TASK-WF-implUnattendedR1-20261214-130614.md:28`, last default).
3. **The freeze rule is keyed to a plan.** The coordinator freezes a plan when its latest implement record is `blocked`, or `failed` with a code other than `E-RESUME-NEEDED` (`src/superclaude/core/WORKER-CONTRACT.md:343`). A record with `plan_path: null` belongs to no plan. Either the coordinator ignores it (so the record bought nothing) or it freezes the plan named in the brief because of a brief typo, which then needs a person to lift (`WORKER-CONTRACT.md:349`). `E-NO-RULING` from a stray `--force` maps to `blocked` (`source.md:71`), so this case is real.
4. **There is precedent for chat-only pre-creation stops.** `/sc:workflow`'s own package record says: STOPs before the package exists are "chat only, no package directory, no yaml" (`src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:51-53`).
5. **The coordinator already handles "no record".** WC-5 maps "no contract exists" to `--outcome failed` (`WORKER-CONTRACT.md:68`), and the brief-guard refusal, which also writes no record, is a recognized, safe outcome (`WORKER-CONTRACT.md:337`). A pre-plan refusal is a brief error the coordinator made; it can be handled the same way, from the worker's `worker_done` body.
6. **The helper grows a special case.** `write` must accept a run with no ledger, no plan, no mode, no final review and no archive state (plan Task 3, `TASK-WF-...md:73`), and the parse-refusal path must still extract a usable `--report-dir` from an argument string it just refused to parse. Each special path is code that can write a valid-looking record for a run that did not happen.

This is a serious position. Points 2 and 3 are its best: they are about a reader acting wrongly on a record, which is the failure that matters most for an unattended system.

## Evidence for my position (file:line each)

### E1. The shared worker rules already decide this, for every command

- WC-4 says the record is "written on success, failure, blocked and partial outcomes, including stops before any other output exists" (`src/superclaude/core/WORKER-CONTRACT.md:38`). A pre-plan refusal is precisely a stop before any other output exists.
- WC-4 names exactly one chat-only case: no report directory, or two of them; then "the command does no work, writes nothing, and prints in chat the exact error" (`WORKER-CONTRACT.md:39`). The YES rule keeps that carve-out word for word and adds nothing to it.
- The person-mode flag rule is the closest analogue to `E-LEGACY` (a flag the mode refuses): "A refusal is a stop before any work: the command writes its contract with `worker_status: failed` and the refused flag in `reason` (WC-4), or, when no report directory is known, prints the refusal in chat only" (`WORKER-CONTRACT.md:14`). It also says "This one rule applies to every command." The YES rule is this sentence applied to implement.
- The only sanctioned "no record" outcome a coordinator can classify is the brief-guard refusal, which runs before the command is invoked at all and is marked by a `guard refused:` body (`WORKER-CONTRACT.md:16`, `WORKER-CONTRACT.md:337`). A pre-plan refusal happens inside the command, after it has started, so it is not that case.

### E2. The issue's own requirements already decide this

- UI-06: "Once a usable report directory is known, the helper writes `<report-dir>/return-contract.yaml` on every outcome, every STOP below included" (`.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/source.md:41`).
- The UI-08 table that UI-06 points to lists `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY` as `failed` (`source.md:77`) and `E-NO-RULING` as `blocked` (`source.md:71`). UI-05 adds that an inline prompt is refused as `E-NO-SOURCE`, `failed` (`source.md:37`). A status mapping for a stop that never produces a record would be dead text.
- UI-03 restates the chat-only carve-out in the same shape as WC-4: "None, or the flag twice, or an unusable directory: no work, nothing written" (`source.md:33`). It does not extend chat-only to any other refusal.
- UI-36 and UI-37 (the `--plan-only` preflight) list `E-SOURCE-MISSING` among the checks a preflight runs (`source.md:164`) and say the preflight writes "Only the contract" and that "Every refusal keeps the status and reason the real run would give" (`source.md:166`). Under NO, a preflight asked "can this build start?" would return no record for the most basic reason it cannot (the plan file is missing), and the same issue would contradict itself. UI-37 also already uses `report_path: null` for a run with no ledger (`source.md:166`), so a null field meaning "this run made none" is already part of this issue's record shape.

### E3. The nearest sibling command does exactly this, and a test pins it

- `/sc:workflow` under `--unattended`: "`<report-dir>/return-contract.yaml` is written on every outcome, including each pre-creation STOP (`E-NO-SOURCE`, `E-EMPTY-SOURCE`, `E-BAD-FLAG`, `E-LEGACY`, `E-PACKAGE-COLLISION`), with the STOP code in `reason`. The package's own rule for those STOPs (no package, no yaml) is unchanged" (`src/superclaude/commands/workflow.md:91`). These are the same codes (`E-NO-SOURCE`, `E-LEGACY`) for the same kind of stop.
- Its reference states the shape: "A pre-creation STOP → `failed` with the STOP code in `reason` and `report_path: null`", and `artifacts` is `[]` "before a package exists" (`src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:66`, `:71`).
- This answers steelman point 4 directly: workflow keeps two records apart. Its own package record stays chat-only before the package exists (`refs/return-contract.md:51-53`), while the worker record is written anyway. The chat-only rule there is about the command's own artifact, never about the worker record.
- A test enforces the worker side: `_check_workflow_ref` fails unless the worker contract section contains `pre-creation STOP → \`failed\`` (`tests/skills/test_worker_contract.py:2336-2343`), and the workflow section must contain the phrase "pre-creation" (`tests/skills/test_worker_contract.py:1077-1080`).
- Other commands refuse flags before any work and still write a `failed` record: `/sc:adversarial` (`src/superclaude/commands/adversarial.md:160`) and `/sc:release-split` (`src/superclaude/commands/release-split.md:117`), both "contract `worker_status: failed`, the flag in `reason`". `/sc:task` refuses EXEMPT `commit` and `push` with a `failed` record (`src/superclaude/commands/task.md:175`).
- Every converted command I checked restricts chat-only refusals to the report-directory case: `task.md:170`, `workflow.md:90`, `reflect.md:260`, `troubleshoot.md:173`, `analyze.md:111`, `spec-panel.md:458`, `release-split.md:115`. I found no converted command whose refusals other than the directory case are chat-only (searched the `## Unattended mode` sections of those files; I did not read all 27 sections in full, so treat "no command anywhere" as UNVERIFIED beyond the files listed).

### E4. Null is the established encoding for "this run produced no such thing"

- UI-07 itself allows null for `ledger_path`, `plan_sha256`, `plan_review`, `halted_task`, `halt_reason` and `stop_code` (`source.md:48`, `:50`, `:51`, `:54`, `:55`, `:56`). Only `plan_path` and `tasks_total` lack a stated null form.
- `/sc:workflow`'s package record uses `plan_path: ./<id>.md | null` and sets it `null` when generation failed (`src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:9`, `:43`). So `plan_path: null` already means "no valid plan" elsewhere in the same pipeline.

### E5. No consumer or existing test reads these fields

- No file under `src/superclaude/cli/issue_watch/` mentions `return-contract`, `worker_status`, `plan_path`, `plan_sha256` or `tasks_total` (Grep over that folder for those five names: no matches). Its implement-related code concerns project Status moves (`implement_level_none`, `implement_source_check`, `implement_mover`; `src/superclaude/cli/issue_watch/cycle.py:1521-1573`, `predicates.py:481-565`), not result records.
- `plan_sha256` and `tasks_total` appear in the repository only in the workflow skill, its remediation script, their plugin copies and plan-gate tests (Grep over `src/`, `tests/`, `plugins/`: 12 files, none an implement reader; the workflow hit is the different key `reviewed_plan_sha256`, `refs/return-contract.md:28`). `tests/skills/test_implement_unattended*.py` does not exist yet (Glob: no match). So the only reader today is the coordinator itself, following `WORKER-CONTRACT.md` section 4.
- The plan already tests the YES shape: Task 4's acceptance line MF-1 requires two no-source fixtures to "produce a failed contract with `plan_sha256` null, `plan_path` null and `tasks_total` 0, and create no substitute source file; a missing and a duplicate `--report-dir` write no contract" (`TASK-WF-...md:100`). Task 7 puts the same rule into the protocol text (`TASK-WF-...md:142`).

## Weighing: safety / silent worker / helper cost / consistency / UI-07 and tests

### Safety: can a null or zero value be read as real?

- **Admission is gated on `worker_status`, never on the counts.** WC-5 says the worker sends `--outcome failed` for `failed` or `blocked` and "never reads the command's own `status` field" or anything else for this (`WORKER-CONTRACT.md:68`). The coordinator's admission rules start from `worker_status`: on `failed` or `blocked`, "dependents do not start" (`WORKER-CONTRACT.md:336`). A pre-plan record always carries `failed` or `blocked`, so the `0 == 0` misreading in the steelman needs a reader that ignores `worker_status`, which every rule in section 4 forbids. The null values cannot turn a refusal into a pass.
- **`tasks_total: 0` cannot be confused with `E-NO-TASKS` by a reader that looks at the record.** An `E-NO-TASKS` record has a real `plan_path`, a 64-hex `plan_sha256` and `stop_code: E-NO-TASKS`; a pre-plan record has `plan_path: null`, `plan_sha256: null` and a different stop code. The two null fields are the discriminator, and they are paired with an explicit code in `reason` and `implement.stop_code` (`source.md:56`).
- **Zero counts already mean "nothing counted" in this helper.** Task 3 already gives "counts of 0 for `tasks_complete`" when `--ledger` is absent or header-only, and gives `E-LEDGER-CORRUPT` "and counts of 0" for an empty ledger (`TASK-WF-...md:73`). The pre-plan case reuses that convention; it does not invent one.
- **NO is the less safe choice.** Without a record, the only account of why the run stopped is the free-text `worker_done` body, written from the worker session's memory. The issue forbids exactly that source for status: "never from session memory" (`source.md:64`), and UI-30(e) makes the record a claim to be checked, not prose (`source.md:148`). A coded record (`reason: E-SOURCE-MISSING`) is the safer artifact: fixed vocabulary, written by the helper, and every string double-quoted so no text can add a key (`TASK-WF-...md:73`).

### Coordinator behaviour: a silent worker versus a failed one

This is the strongest structural argument for YES.

- Under NO, a pre-plan refusal leaves: no record, and `worker_done --outcome failed` with a body that does **not** start `guard refused:`. The coordinator's admission list has no bullet for that combination; the only "no contract" bullet is the brief-guard refusal (`WORKER-CONTRACT.md:337`).
- The nearest rule the coordinator will find is the issue's own: "A killed run leaves no contract; WC-5 then reports `failed` and the coordinator reads the ledger" (`source.md:41`), and "A killed run leaves no contract; the next Task resumes from the ledger" (`source.md:133`). So under NO a brief error is indistinguishable on disk from a crash, and the documented reaction to a crash is a resume Task. That resume repeats the same broken `Command:` line and refuses again. WC-6's circuit breaker stops it only after three failed starts of an unchanged command line (`WORKER-CONTRACT.md:89`): up to two wasted Tasks, each a full worker start, before a person hears about a typo.
- Under YES, the record says `failed` with `reason: E-SOURCE-MISSING` (or `E-LEGACY`, `E-NO-SOURCE`) and `plan_path: null`. The coordinator knows at once that nothing ran and the brief is wrong, and can fix the brief in a new Task, the same remedy it already applies to guard refusals (`WORKER-CONTRACT.md:337`).
- Disk is the authoritative channel. If the worker session dies after the refusal but before `worker_done`, YES leaves the record on disk, and liveness state S9 "finished but unreported" ("Contract present ... no `worker_done` within one sweep") lets the coordinator read it and nudge for `worker_done` (`WORKER-CONTRACT.md:171`). Under NO the same death is liveness S8 "exited" (`WORKER-CONTRACT.md:170`) with nothing on disk at all, and the refusal's reason is lost with the session.
- The freeze concern (steelman point 3) cuts toward YES when examined. The freeze rule reads "its latest implement contract" (`WORKER-CONTRACT.md:343`). Under NO there is no new record, so "latest" silently means the previous Task's record, which describes a different run. Under YES the latest record exists and says `plan_path: null`, so the coordinator can see the run never reached a plan. For `E-SOURCE-MISSING` and `E-NO-SOURCE` there is no plan to freeze, so the freeze is empty. For `E-NO-RULING` (a `--force` in the brief), a `blocked` result that sends the case to the person is fail-closed and matches the coordinator's own rule that a resume brief must have no `--force` (`WORKER-CONTRACT.md:362`, condition 7) and the issue's statement that `E-NO-RULING` is blocked (`source.md:71`, `source.md:79`).

### Cost and risk of the special case in the helper

- The special case is small because the plan already built most of it. The `write` signature already makes `--ledger`, `--plan`, `--tasks-total`, `--mode`, `--final-review` and `--archive` optional (`TASK-WF-...md:73`), and the no-ledger path is already required and tested for other reasons (Task 3 acceptance: "for a header-only ledger and for no ledger", `TASK-WF-...md:76`). What YES adds is: no `--plan` gives `plan_sha256: null` and `plan_path: null`; no `--tasks-total` gives `tasks_total: 0`. Two defaults and the MF-1 fixtures (`TASK-WF-...md:100`).
- The parse-refusal risk (extracting `--report-dir` from arguments that just failed to parse) is bounded by `check-dir`. The plan writes the record only "when its `--report-dir` is present exactly once and readable", after `check-dir` (`TASK-WF-...md:142`), and `check-dir` enforces every UI-03 condition: inside `.dev/`, no `..`, no symlink, not in `.dev/tasks/` or `.dev/implement/`, no existing `return-contract.yaml` (`source.md:33`). The worst case is a record in a directory the coordinator did not expect, which leaves the coordinator with no record at its path: the NO outcome. YES therefore degrades to NO at worst; it never does worse.
- The helper refuses to overwrite an existing record and writes atomically (`TASK-WF-...md:73`), so a pre-plan record can never replace a real run's record.

### Consistency with the other worker commands

- Every reference point agrees with YES: the shared rule (`WORKER-CONTRACT.md:14`, `:38`, `:39`), the sibling `/sc:workflow` with the same stop codes (`workflow.md:91`, `refs/return-contract.md:71`), the flag refusals of `/sc:adversarial` and `/sc:release-split` (`adversarial.md:160`, `release-split.md:117`), and `/sc:task`'s refused operations (`task.md:175`).
- The issue's design sentence says implement's section is "shaped like the ones in `analyze.md`, `task.md`, `troubleshoot.md` and `workflow.md`" (`source.md:23`). All four keep chat-only for the report-directory case alone (`analyze.md:111-112`, `task.md:170-171`, `troubleshoot.md:173-174`, `workflow.md:90-91`). NO would make implement the first converted command, among those I read, whose non-directory refusals leave no record, so the coordinator would need an implement-only rule for reading "no contract".

### Departure from UI-07, consumers and tests

- `plan_sha256: null` is within UI-07 as written (`source.md:50`). `tasks_total: 0` is a valid `<int>` (`source.md:52`). The only real departure is `plan_path: null`, where UI-07 gives `<path as run; ...>` (`source.md:49`). The plan records this departure for the owner's confirmation (`TASK-WF-...md:28`), which is the right handling.
- Nothing breaks: no code reader exists (E5), no test under `tests/` asserts the implement record's fields today (Glob for `tests/skills/test_implement_unattended*.py`: no match), and the MF-8 key-set test the plan adds checks keys, not values ("holds no key outside the UI-07 set", `TASK-WF-...md:98`; "has the `implement:` keys exactly", `TASK-WF-...md:78`), so null values pass it.
- The issue's own pattern already accepts a `plan_path`-like null: UI-37 writes `report_path: null` for a preflight with no ledger (`source.md:166`), and the workflow record uses `plan_path: ... | null` (`refs/return-contract.md:9`).

## Concessions

1. **`plan_path: null` is a real departure from UI-07's text** (`source.md:49`). It is small and breaks nothing today, but it should be written into the UI-07 block and the implement section as an explicit `| null (no plan was read)` form, not left as an implicit exception. The plan only lists it for owner confirmation (`TASK-WF-...md:28`); it does not yet amend the field description.
2. **`tasks_total: 0` is less honest than `null`.** Zero is a count; nothing was counted. I argue for 0 because UI-07 types the field `<int>`, because Task 3 already uses 0 for "no ledger" counts, and because `plan_path: null` plus the stop code disambiguates. But `tasks_total: null` would carry the same meaning with less room for an arithmetic misreading, and I would not oppose it.
3. **The freeze rule was written for records tied to a plan.** As written (`WORKER-CONTRACT.md:343`, `source.md:79`), a `failed` pre-plan record "freezes the plan", and the text does not say which plan when `plan_path` is null. In practice the freeze is empty (no plan) or fail-closed (`E-NO-RULING`), but a coordinator reading the rule literally could freeze the brief's named plan over a brief typo and wait for a person. One sentence in Task 9's `WORKER-CONTRACT.md` update would close this (see the recommended rule).
4. **The parse-refusal path is the weakest part.** Pulling a `--report-dir` out of an argument string the parser refused is a heuristic. `check-dir` bounds the damage, and the worst case equals NO, but it is still a branch that exists only for this decision and must be tested (it is: MF-1, `TASK-WF-...md:100`).
5. **The coordinator could cope with NO.** It already maps "no contract" to `failed` (`WORKER-CONTRACT.md:68`) and has the WC-6 circuit breaker (`WORKER-CONTRACT.md:89`). NO is not unsafe in the sense of admitting bad work; it is wasteful and ambiguous, and it costs up to two extra Task starts plus the loss of a coded reason.
6. **I did not read every converted command's `## Unattended mode` section in full**; my consistency claim covers the ten files cited above. The broader claim "no converted command makes non-directory refusals chat-only" is UNVERIFIED beyond them.

## Recommended answer

**YES, stated exactly:**

> Under `--unattended`, once `parse` has found exactly one `--report-dir` and `check-dir` accepts it, every pre-plan refusal (`E-NO-SOURCE` including an inline prompt, `E-SOURCE-MISSING`, `E-LEGACY`, `E-NO-RULING`, and the parse refusals) ends with one `write` call, once and last, that produces `<report-dir>/return-contract.yaml` with `worker_status` from the closed UI-08 mapping (`failed`, or `blocked` for `E-NO-RULING`), the stop code in `reason` and `implement.stop_code`, `report_path: null`, `artifacts: []`, and in the `implement:` mapping `plan_path: null`, `plan_sha256: null`, `ledger_path: null`, `tasks_total: 0`, `tasks_complete: 0`, with no substitute source file created. A missing, duplicated or unusable `--report-dir` stays chat-only and writes nothing (WC-4, UI-03).

Two small companions, both inside the plan's existing tasks:

- Amend the UI-07 description of `plan_path` in the implement section and `refs/unattended.md` to `<path as run ...> | null (no plan was read)` (Tasks 6 and 7), so the departure the plan lists for confirmation is documented rather than implicit.
- In Task 9's `WORKER-CONTRACT.md` update, add one sentence to "After an `/sc:implement` stop": an implement record with `plan_path: null` and a `failed` code freezes no plan; the coordinator fixes the brief in a new Task (WC-6), as for a guard refusal. `E-NO-RULING` stays `blocked` and goes to the person.

## Conditions under which my answer would change

- If a code or test reader of implement result records appears (for example in `src/superclaude/cli/issue_watch/`) that uses `plan_path`, `plan_sha256` or `tasks_total` without first checking `worker_status`, I would want `tasks_total: null` and a separate explicit marker (for example `implement.preplan: true`) before writing these records, or I would accept NO until that reader is fixed.
- If the owner rules that WC-4's "including stops before any other output exists" (`WORKER-CONTRACT.md:38`) and the person-mode refusal rule (`WORKER-CONTRACT.md:14`) are to be narrowed for all commands, then implement should follow the narrowed rule, and `/sc:workflow` (`workflow.md:91`) and its pinned test (`tests/skills/test_worker_contract.py:2341`) would change with it. Changing implement alone would break consistency.
- If `parse` cannot report the `--report-dir` together with a refusal without re-implementing argument parsing (that is, if the parse-refusal branch turns out to need more than returning the already-scanned token), I would narrow YES to the refusals that happen after a successful parse (`E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`, `E-NO-RULING`) and keep malformed-argument refusals chat-only.
- If the coordinator design changes so that "no contract with a non-guard body" gets its own admission rule that reliably separates a refusal from a crash without a disk artifact, the silent-worker argument would weaken, though the consistency and UI-06 arguments would remain.
