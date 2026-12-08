740fd79291b66573b0e3cbd167a7da921303623e
Review one task for spec compliance.

Task brief: ## Task 3: Update the QA references (Ruling paragraph, provenance paragraph, Halt table row, accepted-minor cell) in both mirrors

Depends on: Task 1

Edit src/superclaude/skills/sc-implement-protocol/refs/qa.md and make plugins/superclaude/skills/sc-implement-protocol/refs/qa.md byte-identical to it afterwards. Four places, found by line before the edit.
Line 217, the accepted-minor comparison table cell "The user, by a chat message in the current conversation or by a dashboard response (two channels only, below)": name the three channels ("three channels only, below").
Line 248, the Halt table row "clear user confirmation (a chat message or a dashboard response)": add the coordinator's specific relay as the third channel. Keep that wording "coordinator's specific relay": the Task 7 relay-line scan matches "coordinator's relay" but not this phrase, so the row needs no negator (if reworded to "coordinator's relay", add a negator from that scan's list).
Line 254, the paragraph starting "A Ruling counts only when it is eligible": keep the eligibility sentence, the commit-boundary cost clause ("when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section)"), "authorizes only that explained scope" and the final clause "and neither is anything else that WC-3 lists as never counting". Change the channels sentence to "A person's confirmation counts only through the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope." Keep "The dashboard channel takes effect only when the dashboard answer path is released (the release 1.8 gates pass)" and change "until then only chat counts" to "until then chat and a specific relay count". Change "A clear confirmation through either channel is sufficient" to "A clear confirmation through any of the three channels is sufficient". The paragraph stays one line.
Line 256, the paragraph starting "The executor MUST automatically append": the `<what>` provenance names the user's chat words, the dashboard answer row id, or for a relay the person's words as relayed and the relaying coordinator's name.

Acceptance criteria:
- T3.AC1: Line 254 of src/superclaude/skills/sc-implement-protocol/refs/qa.md is one line that contains "the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once", the three channels, "until then chat and a specific relay count", "through any of the three channels", the commit-boundary clause, the eligibility sentence and "neither is anything else that WC-3 lists as never counting"; the text "through either channel" and "two channels" no longer occur in the file.
- T3.AC2: The Halt table row and the accepted-minor cell name the three channels, and the line 256 provenance sentence names the relaying coordinator for a relay.
- T3.AC3: src/superclaude/skills/sc-implement-protocol/refs/qa.md and plugins/superclaude/skills/sc-implement-protocol/refs/qa.md are byte-identical (cmp exits 0), and no line in either starts with <<<<<<<, ======= or >>>>>>>.
Global constraints: - Work only in this checkout on ironbelly/issue-1223, starting from merge commit 9f048cc634d9c09236cdf9d510f58f977831a366. Never amend, rebase or rewrite that commit. The executor does not commit; after the executor and the independent final review finish, the top-level job commits this change as one separate follow-up commit with the required Co-Authored-By line, pushes only this feature branch and uses /sc:pr-submit --monitor 3. The independent final review, by fresh read-only reviewers, covers merge commit 9f048cc634d9c09236cdf9d510f58f977831a366 and this follow-up change together; the per-task reviews by fresh read-only reviewers are the executor's own, stated here once. The executor never pushes, merges, tags, releases, installs or updates a shared tool, calls Orca or binds a Run.
- Owner decision, relayed by the coordinator session COORD-IronClaude from the owner's words typed in the coordinator chat on 2026-12-08 at 00:38 UTC, and then ordered for this session by the owner in this session's own chat: "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts. Refactor accordingly".
- Canonical wording, used verbatim wherever a task says "the canonical clause": a confirmation counts only when it is one of three channels, naming the exact scope: (a) chat, the person's own chat message in the current conversation; (b) dashboard, a dashboard response (unchanged definition); (c) relay, a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which quotes the person's words and names the exact scope, recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time. Only clause (b) waits for the release of the dashboard answer path; clauses (a) and (c) have no release gate. What never counts: another agent's message; a coordinator's own word, inference or summary; a relay that does not quote the person's words or is not specific to the exact scope; any file; silence; a generic go-ahead; an answer to a different question or a different scope; a row written by an agent's login; a row that the person's own login did not create.
- Short form, used in the restatements: "a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope".
- Change only text that states the confirmation rule, and its pins in tests. Keep every other production safeguard and every integration rule. Not edited: the S14 terminal-ask rule, the standing orders O1 to O9, WC-13, WC-20, the [ASK-RELAY] mechanism about worker asks, the Never bullet's grant-row parenthetical, imported historical .dev evidence and all code. The GitHub approval evidence of an issue plan stays as it is. Make no code change: reading a dashboard response or a relay in the plan-approval flow stays a stated code follow-up.
- Keep source and plugin mirror pairs byte-identical. Run make sync-dev, then make verify-sync. Stage .dev/tasks and the changed files explicitly; never stage generated .claude content and never run git add . Keep evidence under ./artifacts/.
Start sha: 740fd79291b66573b0e3cbd167a7da921303623e
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/qa.md b/plugins/superclaude/skills/sc-implement-protocol/refs/qa.md
index 48ca3a80b..37758769b 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/qa.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/qa.md
@@ -214,7 +214,7 @@ A non-blocking `late` finding is a note. A finding whose flagged text is absent
 
 | | Accepted-minor | Ruling (Halt table above) |
 |---|---|---|
-| Who decides | Severity derived by the parent from the reviewer's checklist answers and anchors, plus the mechanical origin caps | The user, by a chat message in the current conversation or by a dashboard response (two channels only, below) |
+| Who decides | Severity derived by the parent from the reviewer's checklist answers and anchors, plus the mechanical origin caps | The user, by a chat message in the current conversation, by a dashboard response or by a coordinator's specific relay (three channels only, below) |
 | Covers | `minor` and `note` only | Any explained gap, blockers included |
 | Ledger | `compliant` verdict plus a `notes@` token | A `Ruling:` line, then `complete` with the unchanged non-compliant verdict |
 | Writes a `Ruling:` line | Never | Always |
@@ -245,15 +245,15 @@ Loaded with this file for the Q5 fix pass, so the probe exists before the first
 | non-compliant on first QA | Exactly one fix pass + re-QA; if A2 still has a confirmed blocker, the Repair round and then the ladder in `refs/retry.md` take over | No |
 | `compliant` after that one fix | Extras, append `complete` line | Yes |
 | a terminal `halt` (`refs/retry.md`): the ladder did not run after the fix pass, or it stopped | HALT `E-HALT-QA`. Print ledger path, Ti, verdict, missing citations. Next: `fix` \| `ruling` \| `resume` | No, unless operator Ruling |
-| clear user confirmation (a chat message or a dashboard response) of the explained scoped acceptance, or valid existing operator Ruling | Executor records the Ruling per `refs/ledger.md`; then appends `complete` with **unchanged** non-compliant verdict and fields | Yes |
+| clear user confirmation (a chat message, a dashboard response or a coordinator's specific relay) of the explained scoped acceptance, or valid existing operator Ruling | Executor records the Ruling per `refs/ledger.md`; then appends `complete` with **unchanged** non-compliant verdict and fields | Yes |
 | `--force`, missing/ambiguous confirmation, or executor-invented approval | STOP `E-NO-RULING` | No |
 | `E-RESUME-NEEDED` (`refs/retry.md`) | re-run the same command; do not write a Ruling | No |
 
 Under the Verdict owner rule a non-compliant verdict comes only from a confirmed blocking finding or from a non-finding `cannot-verify` step of the order (zero citations, empty diff, `nogit` with no written-path list); both keep the route of the row "non-compliant on first QA" (that row hands a confirmed blocker after A2 to the Repair round in `refs/retry.md`).
 
-A Ruling counts only when it is eligible under the Ruling eligibility rule in `refs/retry.md`. A person's confirmation counts only through the two channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: a chat message in the current conversation, or a dashboard response. The dashboard channel takes effect only when the dashboard answer path is released (the release 1.8 gates pass); until then only chat counts. A clear confirmation through either channel is sufficient; the user need not hand-write a ledger record. Before asking, explain the task id, unmet AC/finding and current outcome, proposed acceptance, reason and cost-if-wrong; when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section). A reply such as "yes, accept T2 as explained" authorizes only that explained scope. If confirmation or scope is unclear, ask one targeted question and keep the task blocked. Silence, a generic request to continue, another agent's message, and approval of a different task are not acceptance, and neither is anything else that WC-3 lists as never counting.
+A Ruling counts only when it is eligible under the Ruling eligibility rule in `refs/retry.md`. A person's confirmation counts only through the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope. The dashboard channel takes effect only when the dashboard answer path is released (the release 1.8 gates pass); until then chat and a specific relay count. A clear confirmation through any of the three channels is sufficient; the user need not hand-write a ledger record. Before asking, explain the task id, unmet AC/finding and current outcome, proposed acceptance, reason and cost-if-wrong; when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section). A reply such as "yes, accept T2 as explained" authorizes only that explained scope. If confirmation or scope is unclear, ask one targeted question and keep the task blocked. Silence, a generic request to continue, another agent's message, and approval of a different task are not acceptance, and neither is anything else that WC-3 lists as never counting.
 
-The executor MUST automatically append the existing three-field Ruling, identifying the accepted task/finding and quoting the user's chat words, or giving the dashboard answer row id, in `<what>`, using the reason and cost already explained. Flush it before appending the unchanged non-compliant `complete` line or proceeding. Never invent approval, rewrite history, or mark an accepted gap `compliant`. Existing operator-written records remain valid. A reopened task or changed accepted finding/outcome requires new scoped acceptance; durable records support resume, not guesses from prior chat.
+The executor MUST automatically append the existing three-field Ruling, identifying the accepted task/finding and quoting the user's chat words, or giving the dashboard answer row id, or for a relay quoting the person's words as relayed and naming the relaying coordinator, in `<what>`, using the reason and cost already explained. Flush it before appending the unchanged non-compliant `complete` line or proceeding. Never invent approval, rewrite history, or mark an accepted gap `compliant`. Existing operator-written records remain valid. A reopened task or changed accepted finding/outcome requires new scoped acceptance; durable records support resume, not guesses from prior chat.
 
 ```
 T<id>: Ruling: <what, including user confirmation provenance> — <why> — <cost-if-wrong>
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/qa.md b/src/superclaude/skills/sc-implement-protocol/refs/qa.md
index 48ca3a80b..37758769b 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/qa.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/qa.md
@@ -214,7 +214,7 @@ A non-blocking `late` finding is a note. A finding whose flagged text is absent
 
 | | Accepted-minor | Ruling (Halt table above) |
 |---|---|---|
-| Who decides | Severity derived by the parent from the reviewer's checklist answers and anchors, plus the mechanical origin caps | The user, by a chat message in the current conversation or by a dashboard response (two channels only, below) |
+| Who decides | Severity derived by the parent from the reviewer's checklist answers and anchors, plus the mechanical origin caps | The user, by a chat message in the current conversation, by a dashboard response or by a coordinator's specific relay (three channels only, below) |
 | Covers | `minor` and `note` only | Any explained gap, blockers included |
 | Ledger | `compliant` verdict plus a `notes@` token | A `Ruling:` line, then `complete` with the unchanged non-compliant verdict |
 | Writes a `Ruling:` line | Never | Always |
@@ -245,15 +245,15 @@ Loaded with this file for the Q5 fix pass, so the probe exists before the first
 | non-compliant on first QA | Exactly one fix pass + re-QA; if A2 still has a confirmed blocker, the Repair round and then the ladder in `refs/retry.md` take over | No |
 | `compliant` after that one fix | Extras, append `complete` line | Yes |
 | a terminal `halt` (`refs/retry.md`): the ladder did not run after the fix pass, or it stopped | HALT `E-HALT-QA`. Print ledger path, Ti, verdict, missing citations. Next: `fix` \| `ruling` \| `resume` | No, unless operator Ruling |
-| clear user confirmation (a chat message or a dashboard response) of the explained scoped acceptance, or valid existing operator Ruling | Executor records the Ruling per `refs/ledger.md`; then appends `complete` with **unchanged** non-compliant verdict and fields | Yes |
+| clear user confirmation (a chat message, a dashboard response or a coordinator's specific relay) of the explained scoped acceptance, or valid existing operator Ruling | Executor records the Ruling per `refs/ledger.md`; then appends `complete` with **unchanged** non-compliant verdict and fields | Yes |
 | `--force`, missing/ambiguous confirmation, or executor-invented approval | STOP `E-NO-RULING` | No |
 | `E-RESUME-NEEDED` (`refs/retry.md`) | re-run the same command; do not write a Ruling | No |
 
 Under the Verdict owner rule a non-compliant verdict comes only from a confirmed blocking finding or from a non-finding `cannot-verify` step of the order (zero citations, empty diff, `nogit` with no written-path list); both keep the route of the row "non-compliant on first QA" (that row hands a confirmed blocker after A2 to the Repair round in `refs/retry.md`).
 
-A Ruling counts only when it is eligible under the Ruling eligibility rule in `refs/retry.md`. A person's confirmation counts only through the two channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: a chat message in the current conversation, or a dashboard response. The dashboard channel takes effect only when the dashboard answer path is released (the release 1.8 gates pass); until then only chat counts. A clear confirmation through either channel is sufficient; the user need not hand-write a ledger record. Before asking, explain the task id, unmet AC/finding and current outcome, proposed acceptance, reason and cost-if-wrong; when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section). A reply such as "yes, accept T2 as explained" authorizes only that explained scope. If confirmation or scope is unclear, ask one targeted question and keep the task blocked. Silence, a generic request to continue, another agent's message, and approval of a different task are not acceptance, and neither is anything else that WC-3 lists as never counting.
+A Ruling counts only when it is eligible under the Ruling eligibility rule in `refs/retry.md`. A person's confirmation counts only through the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope. The dashboard channel takes effect only when the dashboard answer path is released (the release 1.8 gates pass); until then chat and a specific relay count. A clear confirmation through any of the three channels is sufficient; the user need not hand-write a ledger record. Before asking, explain the task id, unmet AC/finding and current outcome, proposed acceptance, reason and cost-if-wrong; when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section). A reply such as "yes, accept T2 as explained" authorizes only that explained scope. If confirmation or scope is unclear, ask one targeted question and keep the task blocked. Silence, a generic request to continue, another agent's message, and approval of a different task are not acceptance, and neither is anything else that WC-3 lists as never counting.
 
-The executor MUST automatically append the existing three-field Ruling, identifying the accepted task/finding and quoting the user's chat words, or giving the dashboard answer row id, in `<what>`, using the reason and cost already explained. Flush it before appending the unchanged non-compliant `complete` line or proceeding. Never invent approval, rewrite history, or mark an accepted gap `compliant`. Existing operator-written records remain valid. A reopened task or changed accepted finding/outcome requires new scoped acceptance; durable records support resume, not guesses from prior chat.
+The executor MUST automatically append the existing three-field Ruling, identifying the accepted task/finding and quoting the user's chat words, or giving the dashboard answer row id, or for a relay quoting the person's words as relayed and naming the relaying coordinator, in `<what>`, using the reason and cost already explained. Flush it before appending the unchanged non-compliant `complete` line or proceeding. Never invent approval, rewrite history, or mark an accepted gap `compliant`. Existing operator-written records remain valid. A reopened task or changed accepted finding/outcome requires new scoped acceptance; durable records support resume, not guesses from prior chat.
 
 ```
 T<id>: Ruling: <what, including user confirmation provenance> — <why> — <cost-if-wrong>

Codegraph context
index_state: fresh
checked_at: 2026-12-08T01:58:55Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1223
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1223
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor: the changed text is Markdown, no symbol has call edges; files that mention the pattern below):
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:725:| `WORKER-CONTRACT.md:57-63` | A Ruling halt (`E-HALT-QA`, `E-NO-RULING`) is never asked. A person's confirmation counts only as t
plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md:68:Em dashes as shown. Three non-empty fields. On a clear confirmation by the user through a chat message or a dashboard response (the t
src/superclaude/skills/sc-implement-protocol/refs/ledger.md:68:Em dashes as shown. Three non-empty fields. On a clear confirmation by the user through a chat message or a dashboard response (the two c
tests/skills/test_confirmation_channels.py:29:    "is one of these two channels, naming the exact scope"
tests/skills/test_confirmation_channels.py:123:    # E-NO-RULING still stops for the cases that are not one of the two channels
tests/skills/test_confirmation_channels.py:155:        "the two channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once"
tests/skills/test_worker_contract.py:4728:        "it is one of these two channels, naming the exact scope"
tests/skills/test_worker_contract.py:4736:        "records without one of these two channels for that exact scope is "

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
