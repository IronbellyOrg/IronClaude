6d2603299ea5e7a43321c58515148b7c208cd50b
Review one task for spec compliance.

Task brief: 
## Task 1: Build a hang reproduction harness and keep its captures as fixtures

Add `tests/skills/api_retry_hang_harness.py` and the fixture folder `tests/skills/fixtures/api_retry_hang/` with a `PROVENANCE.md`, following the layout of `tests/skills/fixtures/api_error_halt/PROVENANCE.md`. The harness starts a local scripted gateway with a dummy credential (no model is called and nothing is paid) and one throwaway interactive Claude Code session in a pseudo-terminal that the harness itself owns. The session belongs to the harness and to no agent or person, so none of the three owner decisions applies to it.

The gateway has three behaviours and a control file that switches between them while it runs: `error` (every request gets a retryable server error), `silent` (the request is accepted and never answered) and `answer` (every request gets one short fixed valid answer). A fourth, `tool_request`, returns one fixed valid answer holding one tool call: a shell command that needs permission, or the question tool, as a word in the control file chooses (M-10). The harness runs two hang scenarios, one starting in `error` and one starting in `silent`. In each it saves the session log and the raw terminal bytes at these marks: before the request; during the hang; after one Escape byte (a second one only when the first leaves the session busy, sent after the settle time below); after the control file is switched to `answer` and the fixed resume prompt is typed. The capture during the hang runs until 16 minutes after the first retry record, or 40 minutes in all, and the harness writes down how many seconds each attempt stayed silent and the type and subtype of the record that ended the silence. It calls a number a request timeout only when that record is a retry record (M-01). It also saves a copy of the session log at the first retry record; when the client ended the run before the capture ended, the checks of Tasks 2 and 3 parse that copy (N-02). A further gateway behaviour `slow` (a valid answer sent in small pieces over 20 minutes) is run in a third scenario, one `error` answer and then `slow` (M-01). The harness also writes down how long after an Escape the terminal bytes stop changing (the settle time used by Task 8).

This is the one small real test the coordinator asked for before the build. If the launch guard refuses to start the process, the executor asks the coordinator to run `uv run python tests/skills/api_retry_hang_harness.py --out tests/skills/fixtures/api_retry_hang` and waits for the captures; Tasks 2 and 3 do not start without them.

Acceptance criteria:
- `tests/skills/fixtures/api_retry_hang/` holds, for each of the two hang scenarios, one session log, its first-retry copy if any (N-02), and the terminal captures of the four marks, and `PROVENANCE.md` names the CLI version, the date, the flags and which file is which.
- `./artifacts/t1-escape-reaction.md` states for each scenario, from the captures and not from expectation: which record types and subtypes the log gained during the hang (field names only), the seconds each attempt stayed silent or the words `no retry record`, for the `slow` scenario the longest stretch without an assistant or user record during the healthy reply (when that is 900 seconds or more the mark cannot tell a slow healthy reply from a hang, the file and the sweep report section say so, and Tasks 5 to 9 are not built) (M-01) (a possible result when the client writes no record until the reply ends; report it to the coordinator as a finding) (N-03), whether the capture reaches the mark under the test of Task 3 (M-02), whether Escape returned the session to an empty prompt, how many Escapes that took, the settle time, and whether the session answered the resume prompt after the switch to `answer`.
- A unit test of the gateway shows the control file switches `error` to `answer` and `silent` to `answer` for the next request without a restart, and that `tool_request` returns each of the two tool calls (M-10).
- If a scenario writes no record during the hang, the file says so in one sentence; Task 3 then treats that kind of hang as not detectable from the log and the sweep report says so.
- If Escape does not return the session to a prompt in either scenario, the file says so, the result is reported to the coordinator as a finding, and Tasks 5 to 9 are not built whatever the owner answers.
- When neither the executor nor the coordinator could run the harness, the file's first line is `not run` with the refusal text, and no later task is started.
(AC ids: T1.AC1..ACn, one per bullet under Acceptance criteria, in order.)
Global constraints: 
## Constraints

- This plan replaces the plan of package `TASK-WF-issueSummary-20261225-021416`, which failed its first review. The section "Review of the first plan" in `./source.md` lists what had to be fixed.
- Three owner decisions gate Phase 3 and Phase 4. Each was sent to the coordinator as an ask on 2026-12-25 and none is assumed. The Escape decision (ask msg_53ffa365d45b): may a program press Escape in a busy session. The person-started decision (ask msg_006d63827b79): are sessions a person started, coordinators included, acted on or only reported. The sender decision (ask msg_cd90e362cfa9): does an engine job or a coordinator session send the Escape and the resume prompt. The coordinator wrote on 2026-12-25 (message msg_e312fe604157): "Build no sender and change no rule until his answers arrive, which I send you word for word."
- Stop-and-ask rule: the owner's answers are recorded in `./artifacts/owner-decisions.md`, one line per decision, each quoting the owner's reply word for word with its message id and date. A recommendation of the Decide tool or of the coordinator is not an answer and is never written there. A task whose `Gate:` line names a decision is not started while that line is absent: the executor ends its message with an ask block for that decision, builds nothing that depends on it and edits no file that task names. Tasks 1 to 4 have no gate and are built first.
- An answer of no to the Escape decision means Tasks 5 to 9 are not built. Each of them then writes the one line `not built: the owner answered no to the Escape decision` to its own `./artifacts/t<N>-not-built.md` and changes no other file.
- Until the owner answers, sessions a person started, coordinators, and hung helpers (subagents) are report only. Tasks 1 to 4 never type, never interrupt, and change no line of `src/superclaude/core/WORKER-CONTRACT.md`, of `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or of `src/superclaude/commands/coordinator.md`.
- Detection is read-only and lives in the existing sweep job. It adds no engine job, no terminal read, no terminal send and no new entry to `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` or to the observer in `src/superclaude/cli/observe/adapter.py`.
- Session logs and terminal text are untrusted. Detection reads only fixed fields of a record (`type`, `subtype`, `timestamp`, `retryAttempt`, `maxRetries`, `retryInMs`, and `message.model` of an assistant record). The sender types only the fixed resume prompt written in the worker contract, never text taken from a log or a terminal.
- Words used below. A retry record is a log record with `type` `system`, `subtype` `api_error` and integer `retryAttempt`, `maxRetries` and `retryInMs`. A run of retries is the retry records after the newest record that ends a run. A record ends a run when its `type` is `assistant` or `user`, whatever it holds: a real answer, the error notice Claude Code writes as an assistant record with model `<synthetic>`, a tool result, an interrupt notice, a typed nudge. A reply is an assistant record whose `message.model` is not `<synthetic>`. An incident is the stretch of one session, from one reply to the next, in which a run of retries was marked; for the attempt limit it is named by the session id, and a new incident begins only after a reply newer than the last attempt (M-05).
- The executor's launch guard may refuse to start a Claude Code process or to type into a terminal. Where a task needs either, the executor does not work around the refusal: it asks the coordinator to run the one named command and records the result it gets back.
- `.dev/tasks/` is always staged. The tests named in each task are run with `uv run pytest <file>`; the full suite, `make lint` and `make verify-sync` run once before the commit.
Start sha: 6d2603299ea5e7a43321c58515148b7c208cd50b
Diff against the start snapshot: 
The task changed no tracked file: `git diff <start sha>` is empty for tracked paths. Every file below is new (untracked, absent from the start snapshot), so its full current content is the diff. Read each one at its absolute path.

New files under /home/coder/workspaces/worktrees/IronClaude/issue-1264/ :
- tests/skills/api_retry_hang_harness.py
- tests/skills/test_api_retry_hang_harness.py
- tests/skills/fixtures/api_retry_hang/PROVENANCE.md
- tests/skills/fixtures/api_retry_hang/run.json
- tests/skills/fixtures/api_retry_hang/error-1-before.pty
- tests/skills/fixtures/api_retry_hang/error-2-hang.pty
- tests/skills/fixtures/api_retry_hang/error-3-after-escape.pty
- tests/skills/fixtures/api_retry_hang/error-4-after-resume.pty
- tests/skills/fixtures/api_retry_hang/error-session.jsonl
- tests/skills/fixtures/api_retry_hang/error-final.jsonl
- tests/skills/fixtures/api_retry_hang/error-result.json
- tests/skills/fixtures/api_retry_hang/silent-1-before.pty
- tests/skills/fixtures/api_retry_hang/silent-2-hang.pty
- tests/skills/fixtures/api_retry_hang/silent-3-after-escape.pty
- tests/skills/fixtures/api_retry_hang/silent-4-after-resume.pty
- tests/skills/fixtures/api_retry_hang/silent-session.jsonl
- tests/skills/fixtures/api_retry_hang/silent-final.jsonl
- tests/skills/fixtures/api_retry_hang/silent-result.json
- tests/skills/fixtures/api_retry_hang/slow-1-before.pty
- tests/skills/fixtures/api_retry_hang/slow-2-after-reply.pty
- tests/skills/fixtures/api_retry_hang/slow-session.jsonl
- tests/skills/fixtures/api_retry_hang/slow-result.json
- .dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md

The reference layout the task names is tests/skills/fixtures/api_error_halt/PROVENANCE.md (already in the start snapshot).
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
