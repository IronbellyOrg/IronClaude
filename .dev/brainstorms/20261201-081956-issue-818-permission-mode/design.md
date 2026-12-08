---
issue: 818 (watcher W10, follow-up FU-6)
kind: design (component type, spec format): documentation edit specification
source: .dev/brainstorms/20261201-081956-issue-818-permission-mode/merged-requirements.md
date: 2026-12-01
status: proposed, awaiting the owner's go; no owner approval recorded here
---

# Design: permission-mode record and second-approver decision (issue 818)

Grounding: index_state: fresh (checked_at 2026-12-01T08:47:17Z, worktree_root `/home/coder/workspaces/worktrees/IronClaude/issue-818`); codegraph indexes no Markdown, and this design edits no symbol, so the design rests on Read and Grep of the three documents and the cited code lines. Tools used: `codegraph_status` only.

## 1. What is designed

The merged spec (requirements R-1 to R-16) asks for a documentation change only. This design turns it into an exact edit list: which sentence in which file is replaced, with what text, and how each edit is checked. No code, test or fixture changes (R-16). `launch_argv` stays 12 elements and `retry_argv` 14, both pinned by the T10 tests.

Three files change:

| File | Edits |
|---|---|
| `docs/designs/issue-watcher-setup.md` (the runbook) | E1 to E10 below |
| `docs/designs/issue-watcher.md` (the design of the watcher) | E11 to E14 below |
| `docs/designs/issue-pipeline-fu1.md` | E15, one note only |

## 2. Component view

```
 live test (agent runs it, owner says go in chat)
        |
        v
 runbook 14.1.2 table  ---writes--->  docs/designs/issue-watcher-live-test.md   (does not exist yet; this work does not create it)
        |                                      ^
        | verdict rule                         | cited as the worker row
        v                                      |
 runbook 14.2 pointer paragraph        docs/designs/issue-pipeline-fu1.md  (acceptances live here; worker observed 2026-11-17, line a)
        |
        v
 section 8.6 "Set enabled"  (hand path)      first_run.py  (automatic path: enables without reading the record; documented, not changed)
```

Interfaces that other text depends on and that this design keeps stable: the section numbers 8.5, 8.6, 14.1, 14.1.1, 14.2, 15.1 and 15.3 of the runbook (no heading is renamed except the 15.1 title, and no anchor links to it: checked by grep in `docs/`), the FU ids, and the T10 row id.

## 3. Edit list: `docs/designs/issue-watcher-setup.md`

Line numbers are those of 2026-12-01 at commit 6cc2e8291; apply the edits by text, not by line number, because earlier edits shift later lines.

### E1 Section 8.5, line 266

Replace the sentence `You write that file; the implementation does not.` with:

> The agent that runs the live test writes that file from what it observed, and you give your go and any acceptance in chat; you write no file. The implementation does not write it.

### E2 Section 14.1, line 585

Replace `- record the permission mode the session ran in (section 14.2);` with:

> - record the permission mode of each session kind the test starts (section 14.1.2);

### E3 Section 14.1, line 619 (first two sentences)

Replace `You commit the record as `docs/designs/issue-watcher-live-test.md`. The design and the implementation do not write it.` with:

> The agent that runs the test writes the record as `docs/designs/issue-watcher-live-test.md` from what it observed, and you give your go in chat; you write no file (the precedent is section 6 of `docs/designs/issue-pipeline-fu1.md`). The design and the implementation do not write it.

The rest of the paragraph stays as it is.

### E4 New section 14.1.2, inserted after the line-619 paragraph and before `### 14.2`

> #### 14.1.2 Permission-mode record
>
> The live test records the permission mode of every session kind it starts, in a table in `docs/designs/issue-watcher-live-test.md`. The agent that runs the test writes the rows from what it observed. You give your go and any acceptance in chat and write no file.
>
> Session kinds: `claim` (started by the launch command, `orca agent launch --agent claude`), `worker` (started by the coordinator with `orca orchestration worker-start`), and `coordinator` (`COORD-<RepoName>`) when the test starts one. A row for one kind never covers another kind.
>
> Write one row for each session kind and each observation, with these fields:
>
> - session kind;
> - session id, or another demonstrated terminal or session association; write "unavailable" when there is none, and never infer one from timing;
> - timestamp with timezone;
> - launch method: `hand` or `poll`;
> - evidence reference: the argv line, the in-session indicator text or the raw hook value, exactly as seen;
> - acceptance reference: the line of `docs/designs/issue-pipeline-fu1.md` that covers this kind, or "none";
> - verdict.
>
> The verdict is exactly one of these:
>
> - `bypass (at launch)`: the argv of the live `claude` process (for example `ps -o args= -p <pid>`) holds the token `--dangerously-skip-permissions` or the token pair `--permission-mode bypassPermissions`, or the in-session indicator shows bypass. It says nothing about later changes.
> - `default`: only an explicit in-session observation of default mode on that session, or a raw hook payload of that session that holds `permission_mode: "default"`.
> - `other: <mode>`: an explicit other mode read from the argv or the indicator, for example `acceptEdits` or `plan`.
> - `conflict`: two sources you read disagree. Record both values and pick neither.
> - `unobserved`: no acceptable source was read. Say what was tried.
>
> Never take a verdict from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. Match tokens exactly: `--allow-dangerously-skip-permissions` is not bypass. Do not read the process environment, because it can carry auth tokens; both ccsession knobs (`CCSESSION_PERMISSIONS`, `CC_CLAUDE_FLAGS`) end up on the argv.
>
> A `hand` row answers only the hand launch. The watcher's own launch is a `poll` launch, which this test must not run (section 14.1). The record therefore keeps a `claim` row with launch method `poll` and verdict `unobserved` until the first real cycle after `enabled` is `true`, and says so.
>
> The worker already has a row from 2026-11-17: kind `worker`, launch method `hand`, verdict `bypass (at launch)`, cited from `docs/designs/issue-pipeline-fu1.md` section 6, line a (Orca 1.4.245, throwaway issue 452). The claim row starts as `unobserved`.

### E5 Section 14.2, line 623

Replace the paragraph with:

> The launch command carries no permission flag; a test pins it to its 12 elements with nothing extra (threat T10), and the retry command to 14. That pins the argv, not the mode. The mode comes from Orca's Claude command and its environment (when that command is `ccsession-orca`, ccsession adds `--dangerously-skip-permissions` unless `CCSESSION_PERMISSIONS=default` is set), from `CC_CLAUDE_FLAGS`, and from Claude Code settings. The worker the coordinator starts was observed with `--dangerously-skip-permissions` on 2026-11-17 (`docs/designs/issue-pipeline-fu1.md`, section 6, line a). The mode of the claim session that the watcher launches has not been read. That matters because the session reads text that anyone with comment access can write: the claim reads the issue's title, body and comments (risks R13 and R18). The rules are:

### E6 Section 14.2, line 626

Replace the bullet with:

> - **A bypass mode needs your written acceptance.** Any mode that skips permission prompts is allowed only after you have accepted the risk, in chat. The agent records the acceptance in `docs/designs/issue-pipeline-fu1.md`, which is the one home for acceptances.

Line 625 (no override) and line 627 (the 2026-11-14 acceptance, first test claim only) stay unchanged.

### E7 Section 14.2, line 628

Replace the bullet with:

> - **Record the mode you saw.** Read the mode off each session kind in the live test with the rule of section 14.1.2, and do not assume it. Tracing whether Orca applies its own default arguments to a launched agent is part of FU-1 (section 15.3).

### E8 Section 14.2, line 629 and the new pointer paragraph

Delete the bullet `- **Do not add a second approver before FU-6.** ...`. Add this paragraph after the bullet list:

> Before `enabled` changes to `true` (section 8.6), each session kind needs a row with launch method `hand` whose verdict is `default`, or whose verdict is `bypass (at launch)` or `other: <mode>` together with an acceptance of yours that covers that kind. `conflict` and `unobserved` in that row give no mode pass. The `poll` row of the `claim` kind cannot exist before `enabled` is `true` (section 14.1.2), so it is not part of this condition: it stays `unobserved` until the first real cycle. The claim's `hand` row is the only evidence available before enabling: it answers the hand launch only (section 14.1.2) and says nothing about the poll launch, so your go to enable is given knowing that the poll-launched mode is still unread. This is a manual condition. The automatic path (section 17) sets `enabled` to `true` after its first-run check (`src/superclaude/cli/issue_watch/first_run.py`) without reading the live-test record, so the condition binds only the hand path, and sections 14.1 and 17 disagree on when `enabled` becomes `true`. The owner decided on 2026-11-18 that switching on is automatic and that the live-test record stays an owner check before the first real cycle (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, lines 106 and 107). Whether to accept this gap or to ask for a check in `first_run` is an open decision of the owner; this runbook neither accepts nor fixes it.

### E9 Section 15.1, lines 633 and 635, new row, R13 and R18

- Title `### 15.1 Residual risks R10 to R18` becomes `### 15.1 Residual risks R10 to R19`.
- The sentence `The design accepts these.` becomes `The design accepts R10 to R18. R19 (this runbook) is proposed and awaits your acceptance.` The rest of the paragraph stays.
- R13 mitigation `The deployment gate and the permission mode (section 14)` becomes `The deployment gate and the permission mode recorded per session kind in the live-test record (section 14.1.2)`.
- R18 mitigation becomes `The deployment gate, the permission mode recorded per session kind in the live-test record (section 14.1.2; a verdict of `default` still runs allow-listed tools without a prompt), and the rule "unchanged since approval"; accepted`.
- New last row of the table:

> | R19 (this runbook) | An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753) | The `Approved` field is set by hand (section 13), the `approver_is_launch_account` warning of `check-config`, and the verdict of section 14.1.2; proposed, awaits your acceptance |

The id `R19` also names a different item in `docs/designs/issue-watcher-status-pipelines.md` (lines 68 and 70); the suffix "(this runbook)" keeps them apart. If the owner prefers a new id, any unused id works because nothing links to this row.

### E10 Section 15.3, FU-1 and FU-6 (lines 669 and 674)

- FU-1: `Live test; replace every `_assumed_shape` fixture` becomes `Live test; replace every `_assumed_shape` fixture; trace whether Orca applies default agent arguments to a launched agent`. Column "When" unchanged.
- FU-6: `Per-actor permission checks in the launched session; trace whether Orca applies default agent arguments | Before a second approver` becomes `Per-actor permission checks in the launched session | After #722 gives agents their own login`. The new "when" does not claim that #722 alone builds actor checks; FU-6 is still the work that builds them.
- FU-9 (line 677, "When the approver set grows") is not changed. Its trigger has already fired (two built-in logins, `defaults.py:28`), and R10 cites it; this design only notes that.

## 4. Edit list: `docs/designs/issue-watcher.md`

### E11 Line 33, deployment gate

- `records the session's permission mode` becomes `records the permission mode of each session kind it starts`.
- `The owner commits that record as `docs/designs/issue-watcher-live-test.md`; neither this design nor its implementation writes it.` becomes `The agent that runs the test writes that record as `docs/designs/issue-watcher-live-test.md` from what it observed, with the owner's go given in chat; neither this design nor its implementation writes it.`

### E12 Line 673, T10 row

`Deployment gate; no permission flag in the argv` becomes `Deployment gate; no permission flag in the argv; the mode itself is the recorded verdict per session kind (runbook section 14.1.2)`. The test column (launch argv equality test, 12 elements) is unchanged.

### E13 FU-1 row (near line 861)

`Live test; replace every `_assumed_shape` fixture` becomes `Live test; replace every `_assumed_shape` fixture; trace Orca's default agent arguments`.

### E14 FU-6 row, line 865

`| FU-6 | Launched-session permissions | before a second approver |` becomes `| FU-6 | Per-actor permission checks in launched sessions | after #722 gives agents their own login |`.

## 5. Edit list: `docs/designs/issue-pipeline-fu1.md`

### E15 Precondition a (line 83), one note, history kept

The test of 2026-11-17 was run with the environment read and its record (line 151) stays as written. After the `Failure means:` bullet of precondition a, add one line:

> Note (2026-12-01): later runs follow section 14.1.2 of `docs/designs/issue-watcher-setup.md`: read the argv only and do not read the process environment, because it can carry auth tokens; both ccsession knobs end up on the argv.

This satisfies spec R-6 by saying why the two runbooks differ, and leaves the recorded observation untouched.

## 6. Order of edits and validation

Order: E4 first (the other edits point at section 14.1.2), then E1 to E3, E5 to E10, E11 to E14, E15. All edits are text replacements in three Markdown files.

Checks, run after the edits (the numbers are those of the spec, section 6.1):

| Check | Command or reading | Expected |
|---|---|---|
| AC-1, AC-2 | `grep -n "default, interactive mode\|keeps a human between" docs/designs/issue-watcher-setup.md` | prints nothing |
| AC-3 | `grep -in "second approver" docs/designs/issue-watcher-setup.md docs/designs/issue-watcher.md` | prints nothing |
| AC-4 | `grep -n "^| FU-6 |" docs/designs/issue-watcher-setup.md docs/designs/issue-watcher.md`; `grep -n "^| FU-1 |" docs/designs/issue-watcher-setup.md` | two FU-6 lines with `#722` and without `default agent arguments`; the FU-1 line holds `default agent arguments` |
| AC-5 | `grep -n "/proc/" docs/designs/issue-watcher-setup.md`; read the E15 note in `issue-pipeline-fu1.md` | nothing in the runbook; the note says why the two differ |
| AC-6 | one `grep -c` each for `session id`, `timezone`, `launch method`, `evidence reference`, `acceptance reference`, `bypass (at launch)`, `other: `, `conflict`, `unobserved`, `allow-dangerously-skip-permissions` in `issue-watcher-setup.md`; the table names `claim`, `worker`, `coordinator` | each at least 1 |
| AC-7 | `grep -n "You commit the record\|You write that file" docs/designs/issue-watcher-setup.md`; `grep -n "owner commits that record" docs/designs/issue-watcher.md` | prints nothing |
| AC-8, AC-9, AC-11 | read 14.1.2 and 14.2 | `poll` row stays `unobserved`; `2026-11-17` cited; the pointer paragraph names section 8.6, `conflict`, `unobserved`, `first_run` and the 2026-11-18 decision |
| AC-10 | `grep -n "recording that acceptance in the live-test record" docs/designs/issue-watcher-setup.md` | prints nothing |
| AC-12 | `grep -n "the permission mode the session ran in" docs/designs/issue-watcher-setup.md`; `grep -n "the session's permission mode" docs/designs/issue-watcher.md` | prints nothing |
| AC-13 | `grep -n "Residual risks R10 to R18" docs/designs/issue-watcher-setup.md` | prints nothing; the R19 row cites `#722` and `#753` and says proposed |
| AC-14 | read the R13 and R18 rows | both contain `live-test record`; neither contains `interactive` |
| AC-15 | `git diff --stat` | only the three design documents (plus `.dev/` folders); nothing under `src/` or `tests/` |
| AC-16 | `uv run pytest tests/issue_watch/` | passes, no test file modified |
| AC-17 | `ls docs/designs/issue-watcher-live-test.md` | does not exist |

The manual live-test checks T-12 to T-15 of the spec (section 6.2) are run by the agent that runs the live test, not by this change.

## 7. Open owner decisions that change the text

None of these is decided by this design. The edits above follow the spec's defaults.

| Decision | If the owner answers the default | If the owner answers otherwise |
|---|---|---|
| D-1 Delivery route | All edits E1 to E15 land in one docs-only change under #818 | Fold into #823: no edit lands now, and #823 applies this list. Split: E5, E9 (R13, R18, R19) land now; E4, E1 to E3, E6 to E8, E10 to E15 wait for #823 and line 629 stays until then |
| D-2 Does a settings-only `bypassPermissions` entry prove bypass? | Supporting evidence only; E4 stays as written | E4 gains a third bypass source: the session's settings files (`permissions.defaultMode: bypassPermissions`) |
| D-3 The automatic path enables without the record | E8 paragraph stays as written (documents the gap, accepts nothing) | Accept: E8 says that the automatic path switches on without the record as decided on 2026-11-18, and reconciles sections 14.1 and 17. Separate code issue: E8 names that issue, and the change to `first_run.py` is that issue's work, not this one |
| D-4 Acceptance for later claims, the worker and production launches | No text change: E6 and line 627 stay; a bypass or other mode has no mode pass without its own acceptance | Withhold: add one sentence to E8 that a kind with no covering acceptance does not pass, and name the alternative of setting `CCSESSION_PERMISSIONS=default` for those launches (an environment change for a separate issue) |

## 8. Risks of the edits themselves

| Risk | Mitigation |
|---|---|
| A later edit by #823 undoes section 14.2 | Name #823 in the change description; the coordinator posts it (no GitHub write from this work) |
| A reader takes the new R19 row as accepted | Row text and the 15.1 sentence both say "proposed, awaits your acceptance" |
| A reader takes the worker row of 2026-11-17 as covering the claim | E4 says a row never covers another kind; the claim row starts `unobserved` |
| Section 14.1.2 numbering collides with a later section | 14.1.1 is the only sibling; checked by `grep -n "^#### 14" docs/designs/issue-watcher-setup.md` before the edit |
| The edit list drifts from line numbers | Edits are by text; the check list uses greps, not line numbers |

## 9. Not designed here

Code that reads or enforces the mode, a `first_run` check of the record, per-actor permission checks (blocked by #722), approver role checks (FU-9), the live-test record itself, and any GitHub write. The next step after the owner approves this design is `/sc:implement` on this file.
