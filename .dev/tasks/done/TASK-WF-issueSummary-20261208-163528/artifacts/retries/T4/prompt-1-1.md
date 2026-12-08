e5c1db21f9e9aadff7dc93eed23eb4a282977b4c
Review one task for spec compliance.

Task brief: Task T4 (Task 4). Section of the plan:

## Task 4: Write the title and sweep capture reading for the U3 gate

Depends on: Task 2

Read `titles/` and `sweeps/` in the attempt folder in which C4 ran to completion, `./artifacts/paid-run/` or `./artifacts/paid-run/attempt-2/` (MF-3) (written by `Suite.capture_titles` and `Suite.capture_sweep`, `tests/paid/harness.py:659` and `:691`) against the gate of design section 5.6, and write `./artifacts/paid-run/u3-gate-reading.md`, naming that attempt folder (MF-3). State for the at-ask and at-end `worker-show` files whether `terminal.title` still begins with `paid-test:<run id>:` (V1); for capture (a), the default sweep, and capture (b), `sweep run --run <run id>`, whether a person-visible row for the suite's Run appears, and which of `waiting_signal.agent_wait`, `waiting_signal.ready_task` or `terminal_ask` it shows; and what the captures say for V4 and V7 (design section 8.3). A failed or incomplete capture is "deferred", a complete capture with no actionable row is "not reproduced in this capture". Do not write U3 code, and do not post the decision: the coordinator posts it.

Acceptance criteria:
T4.AC1: `./artifacts/paid-run/u3-gate-reading.md` gives one of three outcomes for the gate (gate open with the suppression set from design section 5.6, deferred, or not reproduced in this capture), each backed by named capture files in the named attempt folder (MF-3).
T4.AC2: Every statement about V1, V4 and V7 cites the capture file it comes from or says "not captured".
T4.AC3: `src/superclaude/cli/sweep/testsession.py` is not created and no file under `src/superclaude/cli/sweep/` is changed.
Global constraints: ## Constraints

- The four original findings (marker comparison, C5 command match, C5 busy window, automation budget timing), the `[ASK-RELAY]` harness printing (U1) and the turn-end marker guard (U2) are already merged (PRs 1145, 1225, 1226). Do not implement them again, and do not run a brainstorm: the design is `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md` (PR 1205).
- This is the single paid rerun of issue 1142 U1 (design section 8.1, step 2). It is not repeated by a second plan. Issue 1142 reuses its evidence.
- No change to `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py` or `src/superclaude/core/WORKER-CONTRACT.md`. The U3 sweep flag (`src/superclaude/cli/sweep/testsession.py`) is not built here: it is gated and owned by issue 1142.
- The owner lifted the paid budget for this issue (issue comment 7370823371, 2026-12-03) and live model runs that are part of an approved plan need no further go. No Opus model id may appear in any session. Any flip of a setting still needs its own card.
- A recorded FAIL is never relabeled as a pass, and an early failure is not proof that later assertions of that case ran. No rerun is made only to chase a green result.
- Evidence and generated output go under `./artifacts/` in this package. Never stage anything under `.claude/`; stage only what the executor's repository rules allow. No Orca link flags (`--issue`, `--pr`).
- Only the coordinator writes to GitHub issues, labels and Projects: this plan produces files, not issue comments.
Start sha: e5c1db21f9e9aadff7dc93eed23eb4a282977b4c
Diff against the start snapshot: Codegraph context
index_state: stale
checked_at: 2026-12-08T19:01:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b: Grep/Read floor; no product file changed.
Tracked diff against the start snapshot in src/ and tests/: 
Files under src/superclaude/cli/sweep/ now: __init__.py __pycache__ asks.py classify.py commands.py ledger.py models.py probes.py report.py scope.py 

Package folder: /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261208-163528
Evidence it reads: ./artifacts/paid-run/titles/*, ./artifacts/paid-run/sweeps/*/result.json, and the two sweep reports /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/sweeps/paid-run-default/20261208-193424-sweep.json and /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/sweeps/paid-run-run/20261208-193524-sweep.json (rows[] entry with row_id orca:ctx_8b4d753b337f).

===== ./artifacts/paid-run/u3-gate-reading.md =====
     1	# U3 gate reading (design section 5.6), run of 2026-12-08
     2	
     3	Attempt folder read: `./artifacts/paid-run/` (attempt 1). C4 ran to completion there (`C4.json`, PASS), so its captures are complete. Attempt 2 reran only C5 and C6 and holds no title or sweep captures. Files read: `./titles/at-ask-worker-show-ctx_8b4d753b337f.json`, `./titles/at-end-worker-show-ctx_8b4d753b337f.json`, `./titles/at-ask-worker-list.json`, `./titles/at-end-worker-list.json`, `./sweeps/default/result.json`, `./sweeps/run/result.json`, and the two sweep reports they name (`.dev/sweeps/paid-run-default/20261208-193424-sweep.json`, `.dev/sweeps/paid-run-run/20261208-193524-sweep.json`; these folders are gitignored and outside the package, so they are cited here by path and copied nowhere).
     4	
     5	## Gate outcome: not reproduced in this capture
     6	
     7	Both captures are complete (exit code 0, every source `coverage: read`), and neither shows an actionable row for the suite's Run, so the gate does not open on this evidence.
     8	
     9	## V1: does the title prefix survive?
    10	
    11	Yes, in both moments. `terminal.title` of dispatch `ctx_8b4d753b337f` is `paid-test:run_3f058860fb55:c4-worker` in `./titles/at-ask-worker-show-ctx_8b4d753b337f.json` and in `./titles/at-end-worker-show-ctx_8b4d753b337f.json`. The `worker-list` files carry no title (`title: null`), as the design says: the title comes from `worker-show` only. This covers the C4 worker only: the coordinator terminal is created before the Run exists and carries `paid-test:pending:coordinator` by design, and the C5 automation sessions carry no title (not captured).
    12	
    13	## Capture (a), the default sweep
    14	
    15	`sweeps/default/result.json`: exit code 0, scope lists 11 Runs including `run_3f058860fb55`. The Dispatch row `orca:ctx_8b4d753b337f` is class `working` with no `waiting_kind`, no notes; `waiting` is `{"a": [], "b": []}` and `asks` is empty. None of `waiting_signal.agent_wait`, `waiting_signal.ready_task` or `terminal_ask` appears for it. Summary counts show 661 rows of `could not determine`, 1 `working`, 1 `finished`, 0 `waiting on a person` (from `summary.counts`; these are other sessions on the machine and are not claimed to be paid-test rows: no title containing `paid-test` is present in the report).
    16	
    17	## Capture (b), `sweep run --run run_3f058860fb55`
    18	
    19	`sweeps/run/result.json`: exit code 0, scope is that one Run. The Dispatch row `orca:ctx_8b4d753b337f` is again class `working`, no `waiting_kind`, `waiting` empty, `asks` empty.
    20	
    21	## V4 and V7
    22	
    23	- V4 (where the issue comment's fake paid-test asks were seen): not reproduced here. Neither sweep shows a paid-test ask. The C5 automation's real-HOME sessions were not captured (not captured), so this capture does not say whether those produce fake asks.
    24	- V7 (does an unscoped sweep list another Run's Dispatch rows): the default sweep's `scope.runs` includes the suite's Run `run_3f058860fb55` and its Dispatch row appears, so an unscoped sweep does see the suite's Run in this capture.
    25	
    26	## What is not decided here
    27	
    28	This file does not open U3 and does not post any decision: the coordinator posts it. `src/superclaude/cli/sweep/testsession.py` was not created and nothing under `src/superclaude/cli/sweep/` was changed.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
