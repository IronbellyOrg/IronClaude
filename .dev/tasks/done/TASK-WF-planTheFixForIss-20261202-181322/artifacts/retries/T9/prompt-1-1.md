4469c2378f2f921b51f1fc41093290806028fe22
Review one task for spec compliance.

Task brief: Task 9: Bind asks from claimed sessions to the Run and state the delivery time (depends on Task 2). Edit `src/superclaude/core/WORKER-CONTRACT.md` (adoption and handoff rows H1 to H9, near lines 332 to 347, and the Run rule near lines 87 to 99) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: a session started by `/sc:issue --claim` has its asks bound to the project's one Run, so an ask sent with the preamble's `ask` carries the ask id and arrives in the coordinator's inbox, and a session without a live Dispatch ends its message with the marker line as the fallback. State the delivery time for each channel from Task 1 in both files. Edit `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` only if the launch or hand-over step must pass the Run binding; read its `launch` function and the handoff rows first and keep PR 968's coordinator-owned start unchanged.
Acceptance criteria:
- T9.AC1: The contract and the launch prompt state the channel for a claimed session, the ask id rule and the delivery time, in words that match each other (a test in Task 10 compares them).
- T9.AC2: `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py -q` passes.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): the ask id rule is the one of WC-19 in the contract and the "Marker rule" paragraph of the launch prompt (the id is built from the transcript, never typed), already in both files from Tasks 2 to 4; the new text adds the claimed-session channel and the delivery time, and two sentences are meant to be word-for-word equal in both files (the claimed-session sentence and the delivery sentence), because Task 10 compares them. `orca_worktree.py` `cmd_launch` was read: the claim session is launched with `orca agent launch` and the Run binding comes only from the coordinator's `worker-start` (H8), so no change to `orca_worktree.py` is needed and none was made. The delivery limit is the owner-approved 10 minutes (15 when degraded), `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md` sections 3 and 9. Evidence log: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/t9-test.log` (the two named test files plus tests/skills/test_launch_prompt_handoff.py: 1308 passed).
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: 4469c2378f2f921b51f1fc41093290806028fe22
Diff against the start snapshot: Diff against the start snapshot (the two tracked files this task changed):
```diff
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 5096e6eca..fa03913b6 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -387,6 +387,7 @@ These duties apply only to an issue that the issue watcher claimed with `/sc:iss
   10. **H10 Verify.** Count again as in H4 (the handoff's own Dispatch is the expected agent, not a foreign one): governed starts for the issue at most 1 and live agent sessions reported (expected 1), then `handoff-mark --to cleaned-up`. Later, when `complete` ran or the worktree is gone, `handoff-mark --to settled`. A count of 2 is reported with the terminal handles; nothing is closed automatically.
 
   A handoff whose `outcome` is `failed` or `blocked` is reported and starts nothing. When the coordinator is down the records wait. A coordinator that returns cannot start twice: the start-intent file is an exclusive create and the adoption row refuses a second start.
+- **Asks from a claimed session (issue 980).** A session started by `/sc:issue --claim` is bound to the project's one Run once the coordinator starts it with `worker-start` (H8), so an ask sent with the preamble's `ask` arrives in the coordinator's inbox; a session without a live Dispatch has no `ask`, and ends its message with the marker line instead (WC-19). An ask reaches the owner within 10 minutes of the message that holds it (15 minutes when degraded), on the push channel and on the polling channel alike. The claim session itself is launched by `orca agent launch` and has no Dispatch, so before H8 its asks go by the marker line; no handoff step, record or state changes, and the start stays coordinator-owned. A handoff whose Dispatch H9 could not read back (`uncertain`) is reported to the person, and its asks reach the person through the marker line only.
 - **Closure clause.** The coordinator may close another session's terminal only when all four hold: its handle is recorded in the handoff; the handle differs from the coordinator's own handle; the handoff is `handed-off`; and the terminal shows an idle empty prompt on two reads 5 minutes apart. Then it runs `orca terminal close --terminal <handle> --tab --json`, and nowhere else. It never closes a terminal whose handle is unrecorded, and it never takes a handle from a list filter.
 - **Run rule.** The coordinator holds exactly one Run for the work it starts. After a restart it rebinds with `run-use` to the `run_id` of the last open handoff's `execution`; it never runs `run-create` because of a claim wake. For a Dispatch in another Run it reads `worker-list --run <id>` and `task-list --run <id>` (read-only, no bind) at each wake, so a finished worker in an unbound Run is seen and routed to a person. The Run id always comes from Orca, never from the handoff or the brief. Issues 755 and 786 own the Run lifecycle; this rule is the minimum until they settle it.
 - **Closeout.** The Dispatch id the coordinator records in `handoff.execution` and in the adoption row is the id it passes to `/sc:closeout --dispatch`. A handoff no coordinator ever acted on has no Task; closeout then ends the task item as `not_reached`, which is stated and is not a fault.
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
index cbb38ba4f..8f3084772 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
@@ -23,6 +23,8 @@ Only the coordinator writes to an issue, a label or a Project. You never post an
 
 Marker rule: whenever you need a decision, an approval or an answer from the owner or the coordinator, end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. Never type an ask id; it is built from your transcript. Where you have a Dispatch, still ask with the preamble's `ask` and put the same line first in the body. A grey suggestion, the startup placeholder and text typed into the prompt are not asks.
 
+Claimed-session asks: a session started by `/sc:issue --claim` is bound to the project's one Run once the coordinator starts it with `worker-start`, so an ask sent with the preamble's `ask` arrives in the coordinator's inbox; a session without a live Dispatch has no `ask`, and ends its message with the marker line instead. An ask reaches the owner within 10 minutes of the message that holds it (15 minutes when degraded), on the push channel and on the polling channel alike.
+
 Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
 
 At the start of every stage, including a stage a person tells you in this session to begin, first delete `.dev/issues/<N>/result.md` if it exists, then write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.
```
No untracked files in the touched set.
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: both files are Markdown read by tests/skills/test_worker_contract.py, tests/skills/test_issue_orca_worktree.py and tests/skills/test_launch_prompt_handoff.py (all run).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
