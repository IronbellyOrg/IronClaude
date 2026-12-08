841288c715895a8111a3a9fa5196a28ad56f159d
Review one task for spec compliance.

Task brief: 
## Task 2: Add the trigger sentence to the coordinator-loop paragraph

Depends on: Task 1

In `src/superclaude/core/WORKER-CONTRACT.md`, section `### WC-16. Coordinator loop` (line 305 when this plan was written), the one-line paragraph that begins `The coordinator keeps watching its Run until every Task it created is settled` contains the sentence that ends `anything else it cannot prove is could not determine.` followed by the sentence `A missing heartbeat is absence, never death.` Insert one sentence between those two, separated by single spaces and without a line break:

```
A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall.
```

Acceptance criteria (ids added by the orchestrator):
T2.AC1: The paragraph is still one line. In `git diff -U0 -- src/superclaude/core/WORKER-CONTRACT.md` this task shows exactly one modified line (the WC-16 paragraph) whose only change is the inserted sentence, and no other line.
T2.AC2: The sentence sits after `anything else it cannot prove is could not determine.` and before `A missing heartbeat is absence, never death.`
T2.AC3: The existing WC-16 pins keep passing: the RULE_PHRASES key `WC-16` (phrases `WC-16. Coordinator loop`, `On every coordinator wake`, `it is never posted`, `It never stops watching on its own`).
T2.AC4: The paragraph still says `` `/sc:sweep` recommends nothing ``, so the report is still read-only and the sentence adds no action beyond one L1 probe.

Global constraints: 
- Two files change: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. No other file is edited, staged, committed or pushed. The installed copy `~/.claude/WORKER-CONTRACT.md` is refreshed only by `superclaude install`, which this plan never runs.
- WC-7 (the rule bullet that begins `- **WC-7. Run at the top level`), the rule bullet that begins `- **Messages carry no` and `src/superclaude/hooks/scripts/launch-level-guard.sh` stay byte for byte unchanged. The existing pins for the two rules are the RULE_PHRASES keys `WC-7`, `wc7-skill-invocation` and `messages-carry-no-to` in `tests/skills/test_worker_contract.py`.
- The new texts only describe a coordinator reaction. They add no sender: the hook and the sweep send nothing, and no Orca verb is added to the contract.
- Source of the wording: `.dev/issues/950/worker-design/design-addendum-answer4.md` section 3.1 (the S13 row, copied as written) and section 3.2 (the sentence). The sentence differs from section 3.2 in one way, taken from the coordinator's brief: it says "one L1 probe" and repeats the 15-minute rule, so the sentence stands alone. The S13 row keeps the addendum's "or a semantic change" (a defined contract term, in the bullet that begins `- A semantic change is`).
- Two points go to the owner with the plan hash. First, the S13 trigger cell names the kind `retry_cap` (StopFailure retries ended), but no code writes that row yet (owner answer 3 is not designed). Dropping that clause means striking the parenthetical that begins `(or, kind` and ends `retries ended)` in Task 1, and the same words nowhere else. Second, the S13 text is inert until the sweep prints a `cap_reached` rule (addendum section 7, package W8); the addendum allows W9 to land with or before W8.
- Out of scope: the stale line in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that says liveness states run `S0` to `S11` (it was already stale when S12 was added); the sweep code, the hook, the installer, the issue 949 nonce work and the StopFailure hook.
- Run Python through `uv run`. The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: 841288c715895a8111a3a9fa5196a28ad56f159d
Diff against the start snapshot: 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 88cefcc1f..5b488a4aa 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -305,7 +305,7 @@ For N input Tasks feeding one merge Task (for example N `/sc:troubleshoot` worke
 
 ### WC-16. Coordinator loop
 
-The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them.
+The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them.
 
 ### Issue pipeline duties
 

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
