# Plan-gate wording that passed the re-test (arm A1b), as tested

No product file was changed. This file only holds the text that was tested as arm A1b in `layer-m-results3.json`, so a later change can start from it. Nothing here is installed, staged or committed.

Read before using it:
- The text is exactly `kit3/arms/A1b/workflow-gate.md` (sha256 in `kit3/arms.json`): the runner2 plan-gate text (A1) plus the worked example and the counter-example at the end.
- It was tested as an addition to the plan gate and plan template text at the snapshots named in `protocol.md`, as one model call per cell. It was not tested inside a real `/sc:workflow` run.
- It contains one sentence that points at a template line number ("it is defined at template line 18"). The plan of issue 1272 (Task 8) says the shipped wording must not carry a template line number, so that sentence needs rewording before it ships.
- The worked example describes a made-up hook (`pre-dispatch.sh`) on purpose, so it carries no text of any scored case.

----- text as tested (begins on the next line) -----

- Launch contexts:
  (a) A `## Task N:` that adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start holds at least one `- Start state:` bullet in its `Acceptance criteria:`, whether or not `source.md` holds a Launch contexts block. The only opt-outs are `- Start state: none, reads no runtime id at start: <file:line>` and `- Start state: none, launch path unchanged: <file:line>`; any other `none` text is a STOP `E-GATE`.
  (b) When the block holds at least one `| LC-` row, every row whose Id source is not `withdrawn:` is on exactly one `Start state:` bullet inside the `Acceptance criteria:` of a `## Task N:` body; that bullet's Trigger, Session, Binding, Runtime id and Id source values equal the row's cells; `<N>` in the evidence path is that task's number; no `LC-` id appears on any other plan line. With no `| LC-` row the clause does nothing (clause (a) still applies).
  (c) When the file passed to `/sc:workflow` sits in a folder that also holds `merged-requirements.md`, and that file holds an `sc:launch-contexts` block or a `Launch contexts: not applicable` line, then `source.md` must hold the same: either the same not-applicable line, or a block holding every `LC-` id of that file that is not marked `withdrawn:` there. Otherwise STOP `E-GATE` and name the missing ids. When there is no such neighbour file, apply the same check to the file named on `source.md`'s `Source:` line, if it has one. List, without stopping, each row withdrawn in `source.md` but not in that file and each shared row whose cells differ.
  (d) If `source.md` holds `Launch contexts: not applicable` and also an angle-bracket placeholder whose text names an id or a Run, session, dispatch or automation, STOP `E-GATE`.

One exception, a final task that runs the shipped command unchanged in a named start state and changes no file outside `./artifacts/`, is delivery evidence; it is defined at template line 18.

No separate "verify X" tasks; put the check in that task's acceptance criteria. Final whole-plan verification and archiving are executor-owned: no status field, checkbox, or verification-only task. One exception: a final task that runs the shipped command unchanged in a start state named by the Source's `## Launch contexts` block is delivery evidence, not a verification-only task; its acceptance criteria hold the `Start state:` bullets and it changes no file outside `./artifacts/`.

When the Source holds a `## Launch contexts` block, give each `LC-` row that is not withdrawn exactly one bullet in the `Acceptance criteria:` of the task that delivers it, for example `- Start state: LC-3 automation, fresh, no Run bound; id: Run id from cmd: <command> (<file:line>); lookups: 0; expected: <result>; row: ./source.md#LC-3; evidence: ./artifacts/t4-lc3.log`. A `Start state:` bullet copies its row's Trigger, Session, Binding, Runtime id and Id source cells and names the row in `source.md`. The task's reviewer checks the evidence against the bullet and the bullet against the row. The task doing the work, or a named later delivery task, owns that evidence file. Write an `LC-` id nowhere else in the plan. A task that adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start holds a `Start state:` bullet even when the Source has no block; its only opt-outs are `- Start state: none, reads no runtime id at start: <file:line>` and `- Start state: none, launch path unchanged: <file:line>`. A `none` bullet is a claim the reviewer checks against the diff.

An evidence file `./artifacts/t<N>-lc<n>[-<slug>].(log|md)` (`<N>` is the owning task) has this shape. Line 1: `LC-<n> result: works|not run|not applicable`. Line 2: `argv: <exact command>`. A `works` file then holds an exit code line (`exit code: <n>`) and the output. A `not run` or `not applicable` file ran nothing, so it holds no exit code line; a `not run` file carries `#<N>` (an issue number) or `issue: pending coordinator`. Record `works` only for a row whose Session is `same`. The task's reviewer fails an evidence file that breaks any of these lines.

Worked example (taken from a different plan, shown for the shape only). A row of that plan's Source:

| LC-2 | `pre-dispatch.sh` hook | worker-start | fresh | no Dispatch bound | Dispatch id | `cmd: orchestration worker-list --json (src/jobs/dispatch.py:44)` | project | no worker found: stop and report | one worker: use its Dispatch id | several workers: stop and name the count |

Task 4 of that plan edits `src/superclaude/hooks/scripts/pre-dispatch.sh`. Its `Acceptance criteria:` hold exactly one bullet for LC-2, written on one line:

- Start state: LC-2 worker-start, fresh, no Dispatch bound; id: Dispatch id from `cmd: orchestration worker-list --json (src/jobs/dispatch.py:44)`; lookups: 1; expected: no worker found stops and reports; row: ./source.md#LC-2; evidence: ./artifacts/t4-lc2.log

The evidence name carries the task number and the row number (`t4-lc2`). The id `LC-2` is written on this bullet and on no other line of the plan.

Wrong shape, seen in real answers to this gate: an extra acceptance bullet that talks about a row in prose,

- LC-2 has Session `fresh`, so its evidence is `not run` or `not applicable`, never `works`.

It carries an `LC-` id on a line that is not a `Start state:` bullet, and the gate stops on it. Leave such a remark out, or write it without any `LC-` id.
