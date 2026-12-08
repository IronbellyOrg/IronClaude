e1626b4dce744975f92db77a6d8bbeddf9bf5815
Review one task for spec compliance.

Task brief: 
## Task 1: Add the S13 row after the S12 row in the liveness table

In `src/superclaude/core/WORKER-CONTRACT.md`, section `### Liveness supervision`, the state table (header `| State | Trigger | Response |`, line 119 when this plan was written) ends with the row that starts `| S12 API-error halt |` (line 133). Insert exactly one new line directly after that row, before the blank line that precedes `**Answers and acks.**`. The line is:

```
| S13 hook cap reached | The `/sc:sweep` report shows rule `cap_reached` for a dispatch: the worker-stop hook spent its 2 blocks and the worker stopped again (or, kind `retry_cap`, the StopFailure retries ended). The row is a hint from a file, not an Orca fact | L1 only (read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat`), once when the row is first seen and again only after 15 minutes or a semantic change; then act as the state the probe shows (S3, S5, S6, S9, S12). Never L2, L3 or L4 on the row alone. The row never makes a worker stalled (WC-10) |
```

Acceptance criteria (ids added by the orchestrator):
T1.AC1: The new line is the line directly after the `| S12 API-error halt |` row, with no blank line between them, so it is the last row of the same table.
T1.AC2: The line has three cells and exactly four `|` characters, so the table still renders.
T1.AC3: `git diff -U0 -- src/superclaude/core/WORKER-CONTRACT.md` shows one added line for this task and no deleted line.
T1.AC4: The Response cell names only read-only probes (`worker-show`, `worker-read --source transcript`, a screen read, the contract `stat`) and contains no `orca orchestration` text.
T1.AC5: The lines of WC-7 and of the `Messages carry no` rule are unchanged.

Global constraints: 
- Two files change: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. No other file is edited, staged, committed or pushed. The installed copy `~/.claude/WORKER-CONTRACT.md` is refreshed only by `superclaude install`, which this plan never runs.
- WC-7 (the rule bullet that begins `- **WC-7. Run at the top level`), the rule bullet that begins `- **Messages carry no` and `src/superclaude/hooks/scripts/launch-level-guard.sh` stay byte for byte unchanged. The existing pins for the two rules are the RULE_PHRASES keys `WC-7`, `wc7-skill-invocation` and `messages-carry-no-to` in `tests/skills/test_worker_contract.py`.
- The new texts only describe a coordinator reaction. They add no sender: the hook and the sweep send nothing, and no Orca verb is added to the contract.
- Source of the wording: `.dev/issues/950/worker-design/design-addendum-answer4.md` section 3.1 (the S13 row, copied as written) and section 3.2 (the sentence). The sentence differs from section 3.2 in one way, taken from the coordinator's brief: it says "one L1 probe" and repeats the 15-minute rule, so the sentence stands alone. The S13 row keeps the addendum's "or a semantic change" (a defined contract term, in the bullet that begins `- A semantic change is`).
- Two points go to the owner with the plan hash. First, the S13 trigger cell names the kind `retry_cap` (StopFailure retries ended), but no code writes that row yet (owner answer 3 is not designed). Dropping that clause means striking the parenthetical that begins `(or, kind` and ends `retries ended)` in Task 1, and the same words nowhere else. Second, the S13 text is inert until the sweep prints a `cap_reached` rule (addendum section 7, package W8); the addendum allows W9 to land with or before W8.
- Out of scope: the stale line in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that says liveness states run `S0` to `S11` (it was already stale when S12 was added); the sweep code, the hook, the installer, the issue 949 nonce work and the StopFailure hook.
- Run Python through `uv run`. The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: e1626b4dce744975f92db77a6d8bbeddf9bf5815
Diff against the start snapshot: 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 9c0831403..88cefcc1f 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -131,6 +131,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 | S10 settled | `worker_done` received | None |
 | S11 unknown | The deciding evidence is stale or unknown | L1, then as the resulting state; no typed input while S11 |
 | S12 API-error halt | Terminal API error in the latest completed worker turn AND every S3 idle-at-prompt condition, with retry/failover completion positively established | L1, then **API-error continuation** (the same L2 allowance) or L5; no generic L3 text or L4 restart on this error |
+| S13 hook cap reached | The `/sc:sweep` report shows rule `cap_reached` for a dispatch: the worker-stop hook spent its 2 blocks and the worker stopped again (or, kind `retry_cap`, the StopFailure retries ended). The row is a hint from a file, not an Orca fact | L1 only (read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat`), once when the row is first seen and again only after 15 minutes or a semantic change; then act as the state the probe shows (S3, S5, S6, S9, S12). Never L2, L3 or L4 on the row alone. The row never makes a worker stalled (WC-10) |
 
 **Answers and acks.** The coordinator never resends a mailbox copy of an answer; the worker confirms each answer with an ack line (WC-12). The ack timeline, from the moment the answer is sent:
 

Codegraph context
index_state: fresh
checked_at: 2026-12-01T01:28:45Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (context only; the contract file is Markdown and is not indexed, rows from plan artifacts/codegraph-grounding.md read by the orchestrator): tests/skills/test_worker_contract.py (RULE_PHRASES, reads the contract), tests/commands/test_worktrees_command.py, tests/issue_pipeline/test_brief.py, tests/skills/test_implement_commit_rules.py. Later plan tasks 3 to 6 edit the first one; this task does not.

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
