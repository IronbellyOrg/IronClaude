d36a5f5a4c14be373463183923231d5cd83edf96
Review one task for spec compliance.

Task brief: ## Task 3: Add the project-scope rule to the worker contract

Depends on: Task 1, Task 2

Edit `src/superclaude/core/WORKER-CONTRACT.md`. Add a new subsection `### WC-19. Project scope of every listing` directly before `### WC-18. Peer coordinator question (read-only)`, so the existing scan of the WC-18 section in `tests/skills/test_worker_contract.py` (`test_peer_rule_section_never_says_may`) is not affected. The subsection states every clause from `./artifacts/scope-decision.md` in MUST wording outside any table, uses the filter fields that `./artifacts/live-listing-fields.md` settled, names the listings it covers (`orca orchestration inbox`, `orca terminal list`, `orca worktree ps` including `--agent-wait`, `orca orchestration worker-list` with `--run`, and the rows of the `/sc:sweep` report), and keeps the WC-18 exception by naming it.

Also add two pointer sentences with no new rule text: one at the end of the `**The sweep.**` paragraph inside `### Liveness supervision` (each listing is filtered to the coordinator's own project first, WC-19), and one at the end of `### WC-16. Coordinator loop` (rows of the `/sc:sweep` report that belong to another project are ignored under WC-19; the report's discovery is host-wide). No sentence calls the sweep CLI limited to its checkout, no sentence mentions PR 1087, and the rule does not change WC-16's person-started-session text or WC-18.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` contains `### WC-19. Project scope of every listing` immediately before the WC-18 heading, holds each clause of the clause list in MUST wording, and does not contain the word "may" inside the new subsection.
- The inbox clause says messages are kept only when `run_id` equals the bound Run; the terminal, worktree and prompt-wait clause names the folder or repo-id filter and says an unidentifiable row is treated as foreign; the filter is stated to run before any screen, transcript or worker read and before any relay.
- The new subsection names `WC-18` as the only exception, and `uv run pytest tests/skills/test_worker_contract.py` still passes with the contract edited.

AC ids, in the order of the Acceptance criteria bullets: T3.AC1, T3.AC2, T3.AC3
Global constraints: ## Constraints

- Wording and tests only. The sweep CLI (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/commands.py`) and `tests/sweep/test_readonly.py` stay unchanged. The accuracy check showed that the sweep CLI is not limited to the checkout it is given (it reads every worktree that the host-wide `worktree ps` lists), so no sentence written by this plan calls the sweep checkout-scoped. Project isolation inside the CLI is a follow-up the owner decides; if the owner includes it, effort and subsystem scope are reassessed first.
- PR 1087 (command frontmatter fix) is unrelated and is cited nowhere.
- The Coder launch prompt (`/usr/local/bin/coordinator-ensure`, Coder issue 516) is outside this repository: it is read as evidence and never edited, and this plan makes no Coder change.
- Edit `src/superclaude/` first, then run `make sync-dev`; never stage anything under `.claude/`. Do not pass Orca link flags (`--issue`, `--pr`) to any command.
- Use installed paths (`~/.claude/WORKER-CONTRACT.md`) inside primitives, never `src/superclaude/...`. The contract was read from `origin/integration`; the checkout has no diff against it (both at 94e9ca1a98d20e246655e4d9730222e899ec665b).
- The new rule text uses MUST and never the word "may", as WC-18 does.
Start sha: d36a5f5a4c14be373463183923231d5cd83edf96
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 133d03a6d..2dac16c71 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -126,7 +126,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - After three empty waits in a row, the coordinator enumerates its workers with `worker-list`.
 - Per type: `heartbeat` updates the worker's heartbeat record and is never a stall proof; a `status` carrying an ack line goes to the ack rules below, one naming a report path or saying the work is complete sets S9 when the brief has no later `Command:` line and is otherwise logged, any other is logged; `worker_done` opens the contract, and a second one for the same dispatch is logged and ignored; a `question` is answered with `reply --id` or forwarded to the person, and starts the ack clock; an `escalation` gets L1, then L5; a `decision_gate` goes to the person; a `handoff` leaves any new work to the coordinator's decision (WC-13); a `merge_ready` merges only on the person's instruction; a `dispatch` is logged as unexpected. The coordinator never sends or synthesizes `worker_done` for a worker.
 
-**The sweep.** After every wake or timeout, at most once every 5 minutes, the coordinator runs one sweep: one `worker-list`, one prompt-wait listing (`worktree ps --agent-wait`) and one `stat` per worker contract path (WC-11), updating each worker's heartbeat record (arrival time, progress token, declared window). Costly probes (transcript tail, screen read) run only for workers a trigger fired for in this sweep.
+**The sweep.** After every wake or timeout, at most once every 5 minutes, the coordinator runs one sweep: one `worker-list`, one prompt-wait listing (`worktree ps --agent-wait`) and one `stat` per worker contract path (WC-11), updating each worker's heartbeat record (arrival time, progress token, declared window). Costly probes (transcript tail, screen read) run only for workers a trigger fired for in this sweep. Each of those listings is first filtered to the coordinator's own project (WC-19).
 
 - Deadline W is `max(10 min, 2 x the observed median heartbeat interval)`, or the worker's declared `expect_silence_min`, capped at 45 minutes.
 - A semantic change is a substantive change of the progress token, the contract file or the transcript content. A message arrival or a repeated identical read is not one.
@@ -321,7 +321,21 @@ For N input Tasks feeding one merge Task (for example N `/sc:troubleshoot` worke
 
 ### WC-16. Coordinator loop
 
-The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The one exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which is not sweep-driven monitoring. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them.
+The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The one exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which is not sweep-driven monitoring. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them. Rows of the `/sc:sweep` report that belong to another project are ignored under WC-19, because the report's discovery of worktrees is host-wide.
+
+### WC-19. Project scope of every listing
+
+This rule binds a coordinator. The Orca inbox, terminal, worktree and prompt-wait listings cover every project on the host, and the worktree discovery behind the `/sc:sweep` report is host-wide too, so a listing shows sessions of projects that are not the coordinator's. The coordinator therefore filters each listing to its own project before it reads or relays anything.
+
+- A coordinator MUST read only its own project's sessions.
+- For messages, a coordinator MUST keep only inbox messages whose `run_id` equals the Run it is bound to (`orca orchestration run-current`) and MUST NOT read, relay or act on any other message. It runs `worker-list` with `--run <that Run>`.
+- For terminals, worktrees and prompt-wait rows (`orca terminal list`, `orca worktree ps`, `orca worktree ps --agent-wait`), a coordinator MUST keep only rows of its own project: rows whose worktree path is under the project's own worktree folder. The repo id is a second check and is never enough alone, because older worktrees still carry a stale project id. A row whose project cannot be established MUST be treated as foreign.
+- A coordinator MUST filter before any screen, transcript or worker read and before any relay of a session's content.
+- A coordinator MUST filter the rows of the `/sc:sweep` report the same way, because its discovery of worktrees is host-wide.
+- A coordinator MUST NOT take a title match such as `issue-` as proof that a session belongs to its project.
+- A coordinator MUST ignore a foreign session: it MUST NOT monitor it, relay for it, resume it or start it.
+- A coordinator MUST NOT relay a foreign worker's question as its own project's.
+- The only exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which reads none of that project's sessions.
 
 ### WC-18. Peer coordinator question (read-only)
 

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
