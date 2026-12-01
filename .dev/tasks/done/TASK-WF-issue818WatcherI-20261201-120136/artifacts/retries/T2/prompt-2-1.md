43e6a821eed6cc536ec0609c6d1fe6d891d5b3f8
Review one task for spec compliance.

Task brief: ## Task 2: Move who writes the record to the agent, in the runbook

Depends on: Task 1

Edit `docs/designs/issue-watcher-setup.md` with edits E1, E2 and E3 of the design: in section 8.5 replace `You write that file; the implementation does not.` with the wording that the agent that runs the live test writes the file and the owner gives the go and any acceptance in chat; in section 14.1 replace `record the permission mode the session ran in (section 14.2);` with `record the permission mode of each session kind the test starts (section 14.1.2);`; in section 14.1 replace the first two sentences of the paragraph that starts `You commit the record as` with the agent-writes wording that cites section 6 of `docs/designs/issue-pipeline-fu1.md`, leaving the rest of that paragraph unchanged. Also reword the other sentences that make the owner write or commit the record: in section 8.5 `must be committed`, in section 14.1 `committed its record`, and in section 14.1.1 any `owner-run` wording, so each says the agent writes the record and the owner gives the go in chat.

Acceptance criteria:
T2.AC1: `grep -n "You commit the record\|You write that file" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-7, runbook half).
T2.AC2: `grep -n "committed its record" docs/designs/issue-watcher-setup.md` prints nothing.
T2.AC3: `grep -n "the permission mode the session ran in" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-12, runbook half).
T2.AC4: The paragraph that tells the reader to launch the test by hand with the Orca CLI while `enabled` is `false` is still present.

Global constraints: - Documentation only. Nothing under `src/` or `tests/` changes. `launch_argv` stays 12 elements and `retry_argv` 14 (`src/superclaude/cli/issue_watch/launch.py`), and every T10 assertion in `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py` stays byte-identical (spec R-16).
- The edit text comes from `.dev/brainstorms/20261201-081956-issue-818-permission-mode/design.md` (edits E1 to E15, each applied by text, not by line number) and the requirements R-1 to R-16 in `.dev/brainstorms/20261201-081956-issue-818-permission-mode/merged-requirements.md`.
- Open owner decision on item 2: the issue asks that a second approver be refused or flagged, but the merged brainstorm recommends DROP (no block, no flag; the rule is deleted, the real risk is written down as a proposed residual risk, and FU-6 is re-keyed to #722). The owner said yes to DROP in chat on 2026-12-01 at 13:37, so the second-approver rule is dropped as this plan is written and the owner gates on Tasks 4, 5, 6 and 8 are cleared. The DROP edits are Task 4, the heading, sentence and R19 row of Task 5, Task 6 and Task 8.
- Open owner decisions D-1 to D-4 of the merged requirements (delivery route, whether a settings-only bypass entry proves bypass, the automatic path that enables without the record, acceptance for later session kinds) follow the spec defaults in every task. None is decided here.
- Item 1 is met by the rule and table the runbook defines; the live-test record file `docs/designs/issue-watcher-live-test.md` is not created by this work (the agent that runs the live test creates it), and no observation or acceptance is written on the owner's behalf.
- No GitHub write is made. `.dev/issues/` is not staged by this work.
Start sha: 43e6a821eed6cc536ec0609c6d1fe6d891d5b3f8
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index 055addb2c..67d4df04e 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -263,7 +263,7 @@ Wire up the alert of section 12. No real cycle has completed yet, so `status` ex
 
 ### 8.5 The live-test record
 
-The live test (follow-up FU-1, section 14) must have passed, and its record `docs/designs/issue-watcher-live-test.md` must be committed. You write that file; the implementation does not.
+The live test (follow-up FU-1, section 14) must have passed, and its record `docs/designs/issue-watcher-live-test.md` must be written and committed. The agent that runs the live test writes that file from what it observed, and you give your go and any acceptance in chat; you write no file. The implementation does not write it.
 
 The coordinator handoff has its own first live test, run by you and recorded in `docs/designs/issue-pipeline-fu1.md` (one `RECORDED:` line for each of the preconditions a to k, and the line `RUN BY OWNER:`). It needs: a separate live-test grant for the one test issue, a reachable Orca, a named owner of the watcher worktree, and your acceptance for that one issue, given in chat and recorded by the agent (you write no file), which must cover the loss of the launch-level guard itself (the worker runs with no block on commit, push, merge, GitHub writes or `/sc:implement`; you write that issue's text). Before any other issue runs through the flow, the guard is changed for a bound worker (`docs/designs/issue-pipeline-guard-g2.md`).
 
@@ -579,16 +579,16 @@ gh issue edit 42 --repo IronbellyOrg/IronClaude --remove-label issue-watch:trigg
 
 ### 14.1 The live test (follow-up FU-1)
 
-No cron entry is enabled and `enabled` stays `false` until you have run one live test on a test issue and committed its record. The test must:
+No cron entry is enabled and `enabled` stays `false` until one live test has been run on a test issue (you give the go in chat) and its record has been written and committed. The test must:
 
 - show that a prompt that begins with `/sc:issue` runs as a slash command in the launched session; if it does not, nothing works (risk R1);
-- record the permission mode the session ran in (section 14.2);
+- record the permission mode of each session kind the test starts (section 14.1.2);
 - capture Orca's real replies for a successful launch and for an `unknown` outcome, and the real shapes of the issue events, the `lastEditedAt` field and the `projectItems` field;
 - replace every `_assumed_shape` fixture in `tests/issue_watch/` with those captured replies, with `uv run pytest tests/issue_watch/` still passing.
 
 #### 14.1.1 Capture sheet
 
-These are owner-run commands, not commands run by the implementation. Replace angle-bracket placeholders before running them; `<orca>` is the binary accepted in section 1.2. The query and projection placeholders `<EDITS_QUERY>`, `<PROJECT_ITEMS_QUERY>`, `<EVENTS_JQ>`, `<MARKER_JQ>` and `<REREAD_JQ>` mean the exact string constants of those names in `src/superclaude/cli/issue_watch/github.py`, not the placeholder text itself. For another page, use `<page>` or append `-f 'after=<cursor>'` to the GraphQL commands, as their builders do. The Project query returns all items; compare `<project id>` locally, not as an extra command argument. Capturing gaps does not waive the deployment gate above.
+These are commands for the agent that runs the live test, not commands run by the implementation. Replace angle-bracket placeholders before running them; `<orca>` is the binary accepted in section 1.2. The query and projection placeholders `<EDITS_QUERY>`, `<PROJECT_ITEMS_QUERY>`, `<EVENTS_JQ>`, `<MARKER_JQ>` and `<REREAD_JQ>` mean the exact string constants of those names in `src/superclaude/cli/issue_watch/github.py`, not the placeholder text itself. For another page, use `<page>` or append `-f 'after=<cursor>'` to the GraphQL commands, as their builders do. The Project query returns all items; compare `<project id>` locally, not as an extra command argument. Capturing gaps does not waive the deployment gate above.
 
 | Fixture file | What it stands for | Command or situation producing the reply | On demand? |
 |---|---|---|---|
@@ -607,7 +607,7 @@ These are owner-run commands, not commands run by the implementation. Replace an
 | `gh_stderr_rate_429.json` | HTTP 429 rate-limit stderr | `gh api user --include` when rate limited with HTTP 429; capture stderr | No: capture if seen; otherwise the record says it stayed assumed |
 | `gh_stderr_http_502.json` | HTTP 502 transient-failure stderr | `gh api --method GET 'repos/IronbellyOrg/IronClaude/issues/<test issue>/events' -F per_page=100 -F 'page=<page>' --jq '<EVENTS_JQ>'` during a gateway failure; capture stderr | No: capture if seen; otherwise the record says it stayed assumed |
 | `gh_stderr_scope_read_project.json` | Missing read:project scope stderr | `gh api graphql -f 'query=<PROJECT_ITEMS_QUERY>' -F 'number=<test issue>'` with a separate test credential lacking Project read access; capture stderr | With a controlled test credential, if GitHub returns this form |
-| `orca_launch_success.json` | Successful launch JSON, outcome, receipt detail and non-empty operation id | `<orca> agent launch --agent claude --worktree 'path:<worktree>' --surface terminal --prompt '/sc:issue --claim <test issue>' --json` | Yes: the single owner-run test launch |
+| `orca_launch_success.json` | Successful launch JSON, outcome, receipt detail and non-empty operation id | `<orca> agent launch --agent claude --worktree 'path:<worktree>' --surface terminal --prompt '/sc:issue --claim <test issue>' --json` | Yes: the single test launch |
 | `orca_launch_unknown.json` | Lost-reply error JSON on stderr, unknown-outcome code and error operation id | `<orca> agent launch --agent claude --worktree 'path:<worktree>' --surface terminal --prompt '/sc:issue --claim <test issue>' --json` if the launch reply is lost; preserve the actual error channel | No: capture if seen; otherwise the record says it stayed assumed |
 | `orca_launch_no_operation_id.json` | Exit-0 launch JSON with no operation id, treated as unknown | `<orca> agent launch --agent claude --worktree 'path:<worktree>' --surface terminal --prompt '/sc:issue --claim <test issue>' --json` if its exit-0 reply omits the id | No: capture if seen; otherwise the record says it stayed assumed |
 | `orca_launch_empty_operation_id.json` | Exit-0 launch JSON with an empty operation id, treated as unknown | `<orca> agent launch --agent claude --worktree 'path:<worktree>' --surface terminal --prompt '/sc:issue --claim <test issue>' --json` if its exit-0 reply has an empty id | No: capture if seen; otherwise the record says it stayed assumed |
@@ -616,7 +616,7 @@ These are owner-run commands, not commands run by the implementation. Replace an
 - Before handing a file over, replace real logins, numeric ids, node ids, issue titles, bodies and any token with placeholder values of the same type, keeping JSON numbers numeric and nulls unchanged.
 - List every fixture that was not captured in the live-test record, explicitly saying it stayed assumed; never manufacture an error reply or repeat a launch to fill the sheet.
 
-You commit the record as `docs/designs/issue-watcher-live-test.md`. The design and the implementation do not write it. The design says only "one owner-run launch on a test issue" and does not say how to run it while `enabled` is `false`. Launch it by hand with the Orca CLI while `enabled` is still `false`, and say in the record exactly how you did it. Do not run a real `once` with `enabled` set to `true` for the test: such a cycle examines up to 10 candidates and launches the first eligible one, which need not be the test issue, and the safeguards of section 8.6 (list the issues that carry both labels first, keep the kill switch of section 9 at hand) apply only once the test has passed. `enabled` changes to `true` only in section 8.6.
+The agent that runs the test writes the record as `docs/designs/issue-watcher-live-test.md` from what it observed, and you give your go in chat; you write no file (the precedent is section 6 of `docs/designs/issue-pipeline-fu1.md`). The design and the implementation do not write it. The design says only "one owner-run launch on a test issue" and does not say how to run it while `enabled` is `false`. Launch it by hand with the Orca CLI while `enabled` is still `false`, and say in the record exactly how you did it. Do not run a real `once` with `enabled` set to `true` for the test: such a cycle examines up to 10 candidates and launches the first eligible one, which need not be the test issue, and the safeguards of section 8.6 (list the issues that carry both labels first, keep the kill switch of section 9 at hand) apply only once the test has passed. `enabled` changes to `true` only in section 8.6.
 
 #### 14.1.2 Permission-mode record
 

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
