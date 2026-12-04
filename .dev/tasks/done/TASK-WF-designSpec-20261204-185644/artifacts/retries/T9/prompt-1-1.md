7b1586d380462c684f56231f0ea3adc1f1b09d15
Review one task for spec compliance.

Task brief: 
## Task 9: Add the dated-record note and fix the quoted path in the before-and-after file

Depends on: Task 8

Edit `.dev/estimation/evidence/launch-before-after.md`: insert, as a new paragraph directly after its first paragraph (line 3), this note verbatim: "Dated record: the rows were computed with the table whose sha256 is named above and with the class p50 printed unrounded. The shipped table has been rebuilt since (first a new `source_commit`, then, in issue 1183, the owner policy values in its header; its figures did not change), and the lookup now prints a class p50 with at most two decimals, rounded half up. No level or chain row here changes: the levels compare hours with 16 and every class p50 here is under 7 hours. This file is not rerun." On the quoted line 154 (the quote is "Copied unedited", line 148) replace `.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` with the `done` path of Task 8, so the quote still equals its source. Change nothing else in the file and do not rerun it.

Acceptance criteria:
- T9.AC1: `grep -c 'Dated record:' .dev/estimation/evidence/launch-before-after.md` prints 1.
- T9.AC2: `grep -rn 'to-do/TASK-WF-finishIssue721Th-20261203-205450' .dev/estimation` prints nothing (T-28, first command).
- T9.AC3: `git diff` of this file shows the one inserted paragraph and the one changed line only.

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: 7b1586d380462c684f56231f0ea3adc1f1b09d15
Diff against the start snapshot: 
diff --git a/.dev/estimation/evidence/launch-before-after.md b/.dev/estimation/evidence/launch-before-after.md
index 902b1c49c..717293832 100644
--- a/.dev/estimation/evidence/launch-before-after.md
+++ b/.dev/estimation/evidence/launch-before-after.md
@@ -2,6 +2,8 @@
 
 This file shows, for every completed claim of a public repository with a linked merged pull request in snapshot `941292874988`, the launch level and chain row the claim gave before the switch (its recorded complexity word and recorded hours, as in `registry-per-claim.md`) beside what the adopted estimator gives now. Every number is computed by `.dev/estimation/tools/launch_before_after.py` from `.dev/estimation/dataset/941292874988/dataset.jsonl` and `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` (sha256 3ab2b665f91cb5f5a24f24e48e6f2c05f4abc991ae9f8e280693482ecb3bb321, adopted arm `class-median`; its header `dataset_sha256` equals the sha256 of this snapshot's `dataset.jsonl`). The new word and hours come from the lookup script itself (`scripts/estimate_lookup.py`, loaded by path: `check_table`, `owner_values`, `evaluate_class` and `_headline` with phase 3); the constants are those of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`.
 
+Dated record: the rows were computed with the table whose sha256 is named above and with the class p50 printed unrounded. The shipped table has been rebuilt since (first a new `source_commit`, then, in issue 1183, the owner policy values in its header; its figures did not change), and the lookup now prints a class p50 with at most two decimals, rounded half up. No level or chain row here changes: the levels compare hours with 16 and every class p50 here is under 7 hours. This file is not rerun.
+
 ## How the new word and the new hours are made
 
 - New word: `_headline` gives `complex` when the structural word of the record's `subsystems` is `complex`. When it is `not-complex`, it gives `simple` when the recorded hours (`claim_estimate_hours`) are at most `band_simple_medium_h` (4) and `medium` above it. The class p50 never decides the word, and the new word is never the "simple or medium" row of `chain_row`. With no structural word or no recorded hours there is no new word: the recorded word is kept and the row says so.
@@ -151,6 +153,6 @@ Copied unedited from `.dev/estimation/evidence/dataset-rebuild-20261203.md`: the
 
 > The owner's coordinator decided on 3 Dec 2026 that a fresh build over the same raw pages is allowed. The refusal record above is kept as it was written (its "No coverage counts exist" line was true when written and is replaced by the counts below). The first snapshot, its manifests and `survey-local.json` were not edited.
 
-> Command: `uv run python -I ./artifacts/fresh-build.py` of the plan package (`.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py`), run from the repository root, 3 Dec 2026 about 21:00 UTC. It exited 0 and printed `new snapshot 941292874988; included 62, excluded 229`. It printed no refusal and no skipped-input message.
+> Command: `uv run python -I ./artifacts/fresh-build.py` of the plan package (`.dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py`), run from the repository root, 3 Dec 2026 about 21:00 UTC. It exited 0 and printed `new snapshot 941292874988; included 62, excluded 229`. It printed no refusal and no skipped-input message.
 
 In this run `check_table` refused the table for rows of non-public repositories: `repository not covered` for 7 rows (counts only). It refused no public row.


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep `launch-before-after` and the replaced path over src, tests, docs, .dev/estimation): the task edits a record file only (one inserted paragraph after line 3, one path on the quoted line, now 156). No symbol changed. The file is generated by .dev/estimation/tools/launch_before_after.py but the note says it is not rerun; nothing in src or tests reads it. The quoted line 156 is a copy of line 47 of dataset-rebuild-20261203.md, which Task 8 changed to the `done` path, so the quote equals its source again. The note's claim "every class p50 here is under 7 hours" was checked against the file: the largest six-decimal hours figure in it is 6.736667. `grep -rn 'to-do/TASK-WF-finishIssue721Th-20261203-205450' .dev/estimation` prints nothing.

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
