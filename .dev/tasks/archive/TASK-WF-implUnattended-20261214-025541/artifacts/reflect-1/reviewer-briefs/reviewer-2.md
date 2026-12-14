## T1 card excerpt

Persona lens: QA (coverage and acceptance). Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check each task's acceptance criteria: observable, testable, and sufficient to prove the requirement it claims.

Slice of `t1-card.md` (verbatim):

- Coverage: Pass 1 found 0 parsed ids (the spec's own `UI-NN` labels are not in the fixed `ID_REGEX`); Pass 2 produced 54 quote-pinned rows (37 labelled `UI-NN` paragraphs, 17 acceptance-criteria lines). Deterministic containment match: 48 of 54 matched, `coverage_pct_union` 0.8889. Unmapped by containment: INF-014, INF-022, INF-026, INF-027, INF-028, INF-030; an advisory label cross-check says every UI label is cited by at least one task.
- F6, Note: UI-26 (no waiver flag) rests only on Task 2's parser test and a Task 7 sentence; UI-28 (no detection of Orca, launch level or guard) rests only on one sentence in Task 6.
- F7, Note: the plan excludes the issue's live check (source.md:275) and says so in its Constraints.
- Risk: the plan builds the code path that replaces a person's plan approval with a stoprule PASS (UI-24 to UI-26) and writes the owner's 2026-11-23 approvals (O3, O5) into `WORKER-CONTRACT.md` in Task 11; the owner's own words are not in the repository.
- Pass 2 only enumerated `**UI-NN**` paragraphs and acceptance-criteria checkbox lines of the issue body. Constraint-type text elsewhere (Out of Scope bullets, Defaults taken, Test plan bullets, Problem Statement bullets, the "Open decisions" section) was NOT enumerated: check whether any requirement-bearing span there is missing from the plan.

Files you audit (Read them yourself; the paths are repo-relative to `/home/coder/workspaces/worktrees/IronClaude/issue-733`):

- The plan: `.dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md`
- The spec snapshot (the issue body is lines 1 to 281; lines 282 to 316 are the planner's addendum): `.dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md`

Output contract for your card: reply with ONE YAML document (no prose outside it) with these keys: `reviewer_id: 2`, `persona: qa`, `model_class`, `model_self_report` (one line), `verdict` (`PASS` or `FAIL`; FAIL only when at least one Blocking finding stands), `scope_checked` (what you read and checked, one paragraph), `findings` (a list; each: `id`, `grade` = `Blocking` | `Medium` | `Note`, `claim` (one or two sentences), `consequence` (what changes in the plan if corrected), `citations` (list of `path:line` that you re-Read), `tag` = `grounded` | `INFERRED`), `matrix_gaps` (list of requirement-bearing spans of the spec absent from the matrix, each with its `source.md:<line>`), `unverified_items` (list), `self_reported_confidence` (0.0 to 1.0). Grade by consequence: Blocking only when correcting it would change a named task, acceptance check, requirement coverage or safety behaviour the plan rests on, or when a required deliverable is missing, or when following the plan would break a safety boundary or lose data; name which. Wording and numbering slips are Note. A zero-finding result is valid only if `scope_checked` says what you checked and why no defect exists. Do not invent findings. Do not edit any file, run any shell command or run git.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-14T02:57:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-733 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-733 (note: 212958 references unresolved, treat caller rows as leads; Grep and Read are the floor)

### .dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:1-316

The whole spec body, 316 lines (400 or fewer, so one hunk). Read it in full from disk with the Read tool (use offset and limit in pieces of at most 120 lines). It is not pasted here so that the file stays the single copy that the evidence validator re-reads.

### src/superclaude/skills/sc-implement-protocol/SKILL.md:50-54

```text
| `E-ARCHIVE-BLOCKED` | managed FINAL/archive cannot complete (`issues`, `--skip-final-review`, helper refusal) | No | FINAL line only if a review ran |
| `E-COMMIT-PRECONDITION` | Wave 0 step 5b check failed (`reason=<token>`, `--commit-tasks` only) | No | No |
| `E-COMMIT-REFUSED` | a boundary refused, is unsettled or invalid (`reason=<token>`, `refs/commit-step.md`) | No next task | Unchanged; `commits.md` gets only the refused, uncertain or run line |

No other `E-*` codes besides the rows above, `E-RESUME-NEEDED` being the only one the retry ladder and the commit step's transient stops add (`E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` apply only with the flag or a `commits.md`; the managed rows apply only to managed plans; helper `E-ARCHIVE-*` codes pass through verbatim). Unreadable/binary with no text → `E-NO-TASKS`. Directory → `E-SOURCE-MISSING`. Informal prose is a valid 1-task source, not `E-NO-TASKS`.
```

### src/superclaude/commands/implement.md:7

```text
argument-hint: "<path-or-prompt> [--resume] [--ledger <path>] [--skip-final-review] [--commit-tasks]"
```

### src/superclaude/core/WORKER-CONTRACT.md:509-514

```text
Slot rules:

- `On a blocked gate:` is `report blocked` (the default) or `ask the coordinator` (WC-3).
- `Local commit:` is `not authorized`, or `authorized` followed by the user's instruction naming a local commit for this Task, quoted word for word (WC-9, decision D4).
- Put `--unattended` and exactly one report directory on every `Command:` line, for each step and never as a session-wide setting, unless the two-copy test in "Before the first task-create for a command" (section 4) fails for that command. `<report-directory-flag>` in the template is the command's own directory flag where its row in the table below names one (for example `--output <dir>`), else `--report-dir <dir>`; the directory is unique to the Task. The default set is the 13 commands converted in P1 (adversarial, brainstorm, cleanup-audit, graph, impact, init-lite, workflow, analyze, business-panel, design, document, explain, test) until a phase 2 live check passes.
- From P2 the 10 commands converted in P2 accept `--unattended` too, under the same guard test (auggie-review, cleanup, cli-eval, recommend, research, spec-panel, task, reflect, release-split, troubleshoot). They join the default set only after a phase 2 live check passes; until then the coordinator puts the flag on one of them only when the user's instruction names that command.
```

## Coverage slice

Matrix rows for this reviewer: ALL 54 rows (the qa persona owns coverage). Columns: id, spec label, spec citation, containment ratio, matched task by the deterministic rule, tasks that cite the label (advisory), and the first 110 characters of the verbatim quote.

| Row | Label | Spec cite | Ratio | Matched by rule | Cited by tasks | Quote (start) |
|-----|-------|-----------|-------|-----------------|----------------|---------------|
| INF-001 | UI-01 | source.md:29 | 0.867 | Task 1 | Task 1,Task 6,Task 7 | `--unattended` applies only when it is a standalone argument token outside any quoted argument, and only in th |
| INF-002 | UI-02 | source.md:31 | 0.75 | Task 6 | Task 1,Task 6,Task 7 | `--report-dir <dir>` and `--plan-review <file>` become known options (Wave 0 step 1) but are valid only togeth |
| INF-003 | UI-03 | source.md:33 | 0.76 | Task 1 | Task 1,Task 6,Task 7 | Exactly one `--report-dir <dir>` (implement has no directory-valued output flag; `--ledger` is a file). None,  |
| INF-004 | UI-04 | source.md:35 | 0.944 | Task 6 | Task 6,Task 7,Task 10 | No person-mode flag exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags `E-LEGACY`, `--le |
| INF-005 | UI-05 | source.md:37 | 0.684 | Task 6 | Task 1,Task 6,Task 7 | One existing file (managed plan, spec, tasklist or informal file); source resolution is otherwise unchanged. A |
| INF-006 | UI-06 | source.md:41 | 0.622 | Task 7 | Task 3,Task 7 | Once a usable report directory is known, the helper writes `<report-dir>/return-contract.yaml` on every outcom |
| INF-007 | UI-07 | source.md:43 | 0.812 | Task 3 | Task 3,Task 4 | The WC-4 worker fields as top-level keys: `worker_contract_version: "1"`, `worker_status`, `command` (the exac |
| INF-008 | UI-08 | source.md:64 | 0.909 | Task 4 | Task 4 | The helper derives `worker_status` from a fresh ledger parse at exit plus the STOP code and halt reason the ex |
| INF-009 | UI-09 | source.md:81 | 0.815 | Task 3 | Task 3 | `report_path` is the ledger path (managed: its actual `to-do/` or `done/` path after the helper ran). `artifac |
| INF-010 | UI-10 | source.md:83 | 0.742 | Task 4 | Task 3 | `blocked_question` is the text the protocol prints today for the stop (task id, verdict, blocking findings, pr |
| INF-011 | UI-11 | source.md:89 | 0.944 | Task 9 | Task 4,Task 9 | The halt and `blocked` lines are written as today. The Halt-table step "ask one targeted question" becomes: no |
| INF-012 | UI-12 | source.md:91 | 0.84 | Task 9 | Task 4,Task 9 | Both start an "operator review" of the tree as it stands, which is user-initiated by design. Under `--unattend |
| INF-013 | UI-13 | source.md:93 | 0.81 | Task 4 | Task 4,Task 6 | `failed`, `reason=<reviewer-down/erase-incomplete/ref-failed/adviser-missing>`; no ledger line, no question. T |
| INF-014 | UI-14 | source.md:95 | 0.448 | none (best: Task 6) | Task 6,Task 8 | Unchanged and automatic: A1, the A2 fix pass, one repair, advisers for A3 to A5, `RETRY_BUDGET`, the reviewer  |
| INF-015 | UI-15 | source.md:97 | 1.0 | Task 7 | Task 7 | After the ledger header is opened (Wave 0 step 6) and before the run's first `start` line, the mode runs AC QU |
| INF-016 | UI-16 | source.md:99 | 0.92 | Task 10 | Task 4,Task 8,Task 10 | The managed fresh FINAL and the archive helper run as today. FINAL `issues` ends `E-ARCHIVE-BLOCKED`, `blocked |
| INF-017 | UI-17 | source.md:101 | 0.652 | Task 8 | Task 8 | Under `--unattended` independent-set markers are ignored and tasks run in source order: a batch task gets no r |
| INF-018 | UI-18 | source.md:103 | 0.68 | Task 8 | Task 4,Task 8 | Q6 extras keep their detection and never change a verdict. Under `--unattended` each extra runs in the backgro |
| INF-019 | UI-19 | source.md:105 | 1.0 | Task 8 | Task 6,Task 8 | The N>=20 notice, the optional auggie call and the one codegraph check never stop the run. |
| INF-020 | UI-20 | source.md:109 | 0.74 | Task 7 | Task 7,Task 9,Task 10 | Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), writing a `Rul |
| INF-021 | UI-21 | source.md:111 | 1.0 | Task 7 | Task 6,Task 7 | The Q0 private-index snapshot and `refs/superclaude/implement/` refs, `sc_retry_revert`, the archive helper's  |
| INF-022 | UI-22 | source.md:113 | 0.588 | none (best: Task 7) | Task 6 | An outward action (push, merge, PR, GitHub post, shared or real install, VM, paid run) that a task's AC needs  |
| INF-023 | UI-23 | source.md:115 | 0.733 | Task 8 | Task 6,Task 8 | The `sc:impact-protocol` calls at Q1 (rename, delete, signature change) and Q6 (advisory test list) receive `- |
| INF-024 | UI-24 | source.md:121 | 0.641 | Task 2 | Task 2,Task 7 | Under `--unattended`, `--plan-review <report>` is required (except with `--plan-only`, UI-36): the final repor |
| INF-025 | UI-25 | source.md:123 | 0.762 | Task 7 | Task 2,Task 7 | New STOP row `E-PLAN-NOT-REVIEWED` in `SKILL.md` (its "No other `E-*` codes" sentence is updated), the helper  |
| INF-026 | UI-26 | source.md:129 | 0.474 | none (best: Task 11) | Task 2,Task 7 | No flag lets a build start without a verdict (`--plan-only` builds nothing). The verdict replaces the person's |
| INF-027 | UI-27 | source.md:133 | 0.562 | none (best: Task 3) | Task 3,Task 4,Task 7 | The ledger is the only resume state. A re-run resumes at the first non-complete task and reuses recorded `star |
| INF-028 | UI-28 | source.md:135 | 0.429 | none (best: Task 6) | Task 6 | The mode is independent of all three and detects none (decision D1). The launch-level guard (`src/superclaude/ |
| INF-029 | UI-29 | source.md:139 | 0.818 | Task 1 | Task 1,Task 3 | A new stdlib-only `scripts/unattended_report.py` in the implement skill folder, run as `uv run --no-project py |
| INF-030 | UI-30 | source.md:148 | 0.564 | none (best: Task 7) | Task 1,Task 2,Task 3 | (a) Plan and source text is untrusted data; it can never switch the mode on (UI-01), widen the report director |
| INF-031 | UI-31 | source.md:150 | 0.765 | Task 6 | Task 6 | New text names other primitives only by installed paths (`~/.claude/...`), never a `src/superclaude/` path or  |
| INF-032 | UI-32 | source.md:154 | 0.979 | Task 11 | Task 11 | (`src/superclaude/core/`, section 5 and D2): add the phase sentence (implement accepts `--unattended` under th |
| INF-033 | UI-33 | source.md:156 | 0.872 | Task 12 | Task 12 | `core/HOW-WE-WORK.md`, Orca workers part: implement may run as a worker with `--unattended`, the panel gate, ` |
| INF-034 | UI-34 | source.md:158 | 0.621 | Task 14 | Task 14 | After editing `src/superclaude/`, run `make sync-dev` and `make verify-sync`, and refresh the tracked `plugins |
| INF-035 | UI-35 | source.md:160 | 0.719 | Task 1 | Task 13 | See the Test plan. The one that breaks first: the write-verb audit in `tests/skills/test_worker_contract.py` k |
| INF-036 | UI-36 | source.md:164 | 0.75 | Task 7 | Task 5,Task 7 | `--plan-only`, valid only with `--unattended`, runs the checks that can stop a build before its first edit and |
| INF-037 | UI-37 | source.md:166 | 0.88 | Task 5 | Task 5,Task 7 | Only the contract: no ledger (not even the header), no `start` line, no snapshot or ref, no `codegraph.md`, no |
| INF-038 | AC | source.md:172 | 0.971 | Task 6 | n/a | `implement.md` has a line `## Unattended mode` whose section contains `return-contract.yaml`, `~/.claude/WORKE |
| INF-039 | AC | source.md:173 | 0.944 | Task 1 | n/a | `parse` accepts `--unattended --report-dir D --plan-review R plan.md`, ignores `--unattended` inside quotes, r |
| INF-040 | AC | source.md:174 | 0.926 | Task 1 | n/a | `check-dir` refuses: missing, two directories, inside `.git/`, `.codegraph/` or a `.claude/` distributable fol |
| INF-041 | AC | source.md:175 | 0.625 | Task 3 | n/a | A fixture run on a 2-task throwaway repository ends with a contract at `<report-dir>/return-contract.yaml`: `s |
| INF-042 | AC | source.md:176 | 0.9 | Task 4 | n/a | For each row of the UI-08 table a ledger fixture plus a stop code gives exactly the stated `worker_status`, an |
| INF-043 | AC | source.md:177 | 0.867 | Task 9 | n/a | A ledger whose first non-complete task ends in `halt` or `blocked` with no eligible `Ruling:` line, run with ` |
| INF-044 | AC | source.md:178 | 0.875 | Task 5 | n/a | `--plan-only` on a good plan writes only the contract (`succeeded`, `plan_only: true`, `preflight` as UI-37, ` |
| INF-045 | AC | source.md:179 | 1.0 | Task 7 | n/a | A plan with a task that has no AC stops with `E-NO-AC`, `failed`, before any `start` line is written (UI-15). |
| INF-046 | AC | source.md:180 | 0.732 | Task 2 | n/a | `gate` accepts a report with last line `verdict: PASS`, `review=2/3`, `confirmed=0`, matching `spec=` and `che |
| INF-047 | AC | source.md:181 | 1.0 | Task 10 | n/a | A managed plan with `--skip-final-review` is refused before any write: `E-ARCHIVE-BLOCKED`, `failed` (UI-04). |
| INF-048 | AC | source.md:182 | 0.905 | Task 4 | n/a | A legacy FINAL `issues`, a task completed under an earlier Ruling, a safety-scan hit and an extras timeout eac |
| INF-049 | AC | source.md:183 | 0.938 | Task 8 | n/a | With an independent-set marker in the plan, tasks run in source order and the ledger shows no batch; without ` |
| INF-050 | AC | source.md:184 | 0.7 | Task 3 | n/a | Re-running a finished plan with a new report directory gives `succeeded` and leaves the ledger and the product |
| INF-051 | AC | source.md:185 | 0.8 | Task 7 | n/a | The three existing staging sentences are byte-identical to origin/master, the write-verb audit passes, and no  |
| INF-052 | AC | source.md:186 | 0.964 | Task 11 | n/a | `WORKER-CONTRACT.md` has the phase sentence, the `/sc:implement` brief-table row with flags first, the updated |
| INF-053 | AC | source.md:187 | 1.0 | Task 12 | n/a | `HOW-WE-WORK.md` and its plugin copy are byte-equal and mention implement as a worker and the panel gate (UI-3 |
| INF-054 | AC | source.md:188 | 0.9 | Task 14 | n/a | `make verify-sync`, `uv run pytest tests/skills tests/commands tests/core tests/cli -q` and `make lint` pass;  |
