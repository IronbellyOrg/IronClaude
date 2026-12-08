ef5b5e36ab1cc104d51af6593d52a010d8b5e0ee
Review one task for spec compliance.

Task brief: Task 8: Add transcript fixtures for the three free regression cases (depends on Task 7). Add fixtures under `tests/sweep/fixtures/` and cases in `tests/sweep/test_classify.py` (or a new `tests/sweep/test_terminal_ask.py` when the file would pass 400 lines) for: C1 a no-Dispatch worker ending on a `DECISION NEEDED:` line, C2 a pending interactive selection (Push merge? with Yes, No, chat), C3 a worker ending on a plain statement with a grey-suggestion-like phrase in the last text ("merge the pull request") and no marker. Add a source note for each fixture in `tests/sweep/fixtures/SOURCES.md` stating whether it was captured from a real transcript (Task 1 settles the record shape) or hand-built.
Acceptance criteria:
- T8.AC1: C1 and C2 each produce one `terminal_ask` row and C3 produces none, asserted end to end through `classify_all` and `render`.
- T8.AC2: `tests/sweep/fixtures/SOURCES.md` lists each new fixture with its origin.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): test_classify.py has 2189 lines, so the cases are in the new `tests/sweep/test_terminal_ask.py`. The fixtures are hand-built, so they carry `synthetic` in the file name as `tests/sweep/fixtures/SOURCES.md` already requires. Untracked files in the touched set (read them in full): `tests/sweep/test_terminal_ask.py`, `tests/sweep/fixtures/synthetic-ask-c1-marker.jsonl`, `synthetic-ask-c2-selection.jsonl`, `synthetic-ask-c3-grey.jsonl`. Evidence logs: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/t8-cases.log` (the 7 new tests) and `.../artifacts/t8-test.log` (all of tests/sweep).
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: ef5b5e36ab1cc104d51af6593d52a010d8b5e0ee
Diff against the start snapshot: Tracked diff (SOURCES.md):
```diff
diff --git a/tests/sweep/fixtures/SOURCES.md b/tests/sweep/fixtures/SOURCES.md
index b18212a71..551db93a8 100644
--- a/tests/sweep/fixtures/SOURCES.md
+++ b/tests/sweep/fixtures/SOURCES.md
@@ -1,6 +1,6 @@
 # Captured Orca fixtures: sources and sanitize rules
 
-All files here were copied from the step 1.0a read-only capture (item 7.16) and then sanitized. Source of record: `.dev/tasks/to-do/TASK-RF-sweep-phase1-20261108-072653/artifacts/readonly-probe.md` (capture date 2026-11-11, Orca `1.4.245-aidev02.9cfecdd30b2a`, Run `run_a4723d345399`). The section numbers below are that file's `## N.` headings. Hand-made fixtures would carry `synthetic` in the file name; none is here.
+All files here were copied from the step 1.0a read-only capture (item 7.16) and then sanitized. Source of record: `.dev/tasks/to-do/TASK-RF-sweep-phase1-20261108-072653/artifacts/readonly-probe.md` (capture date 2026-11-11, Orca `1.4.245-aidev02.9cfecdd30b2a`, Run `run_a4723d345399`). The section numbers below are that file's `## N.` headings. Hand-made fixtures carry `synthetic` in the file name; the only ones are the three transcripts `synthetic-ask-c1-marker.jsonl`, `synthetic-ask-c2-selection.jsonl` and `synthetic-ask-c3-grey.jsonl` of issue 980, listed in the second table below.
 
 ## Sanitize rules applied (every file)
 
@@ -41,3 +41,13 @@ All files here were copied from the step 1.0a read-only capture (item 7.16) and
 - Items 1 and 13 of the capture are plain text, not JSON. Each is stored as a small JSON wrapper that holds the captured text unchanged, so every fixture here is a `captured-*.json` file (20 files) and the folder holds only those and this file. A first version stored them as `.txt` and plain tab-map files; the item 7.20 check on this folder allows only `captured-*.json` and `SOURCES.md`, so they were converted (logged in `### Phase 7 Findings`).
 - All five workers in the step 1.0a capture (`captured-worker-show-1.json` to `-5.json`) had exited (`liveness.verdict` `exited`, `dispatch.status` `completed`). Only `captured-worker-show-running.json` shows a live worker. No fixture shows a `failed` or `circuit_broken` row, a bound `run-current`, a second `worker-list` page or the Orca-unavailable shape; those stay UNVERIFIED (`phase-outputs/discovery/1.0a-facts.md`).
 - The sanitized UUID numbering is stable only for the file set above; regenerating from a new capture renumbers them.
+
+## Synthetic transcripts for terminal asks (issue 980, Task 8)
+
+These three files are hand-built, not captured from a real transcript. Only the record shape comes from real transcripts: the record types (`permission-mode`, `user`, `assistant`, `api-request-blob`, `attachment`, `last-prompt`), the keys (`uuid`, `parentUuid`, `sessionId`, `timestamp`, `message.content` blocks, `stop_reason`) and the `AskUserQuestion` input shape (`questions[].question`, `header`, `multiSelect`, `options[].label`, `description`) were read, keys only, from the real transcripts named in `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/enrichment/transcript-evidence.md` (read 2026-12-02). Every text, id and timestamp below is invented; no real conversation content was copied.
+
+| File | Case | Origin | What it holds |
+|---|---|---|---|
+| `synthetic-ask-c1-marker.jsonl` | C1: no Dispatch, plain ask | hand-built | A person prompt, then an assistant text that ends in a `DECISION NEEDED:` line with two option lines; no later record. |
+| `synthetic-ask-c2-selection.jsonl` | C2: pending interactive selection | hand-built | An `AskUserQuestion` tool use "Push merge?" with options Yes, No, chat, an `api-request-blob` copy of it (no uuid) and an attachment record; no tool result. |
+| `synthetic-ask-c3-grey.jsonl` | C3: grey suggestion only | hand-built | An assistant text ending in a plain statement that holds the phrase "merge the pull request", and a `last-prompt` record with the same phrase; no marker, no tool use. |
```
Untracked files in the touched set: tests/sweep/test_terminal_ask.py and the three synthetic-ask-*.jsonl fixtures; read their full current contents.
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: none; test-only change.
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
