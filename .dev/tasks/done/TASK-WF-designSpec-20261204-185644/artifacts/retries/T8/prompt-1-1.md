892c0457fa54143230de3a4dd25f76170bfdf11e
Review one task for spec compliance.

Task brief: 
## Task 8: Record the owner's decision on the refused rebuild and fix one stale path

Edit `.dev/estimation/evidence/dataset-rebuild-20261203.md` (136 lines): append a new last section with the heading `## Decision (issue 1183)`; the refusal record above it stays byte-equal except for the one path fix below. The section states three things: the refusal is the hash guard working as designed (`src/superclaude/cli/estimate/rebuild.py`, lines 145 to 166): one input, the git-ignored `survey-local.json`, no longer hashes to the value the committed manifest records; the probable cause (commit `6e3cad939` rewrote the local file on 2026-12-01, see line 33 of this file) is a hypothesis, not proven, because the old content is not stored; and the owner decided on 2026-12-04 that the cause is to be investigated as separate work, authorized and filed by the coordinator and not done in this change, and until that investigation concludes snapshot `941292874988` is the dataset of record, a rebuild of `4af79006e845` keeps refusing, and the fresh build described at lines 41 to 49 is the supported path for a new snapshot. The section must not say that no further investigation is planned, and it must state the owner's answer and its date. Do not change the refusal code, its message, `tests/estimate/test_rebuild.py` refusal tests or `SK/refs/estimate.md`.

Also on line 47, replace `.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` with `.dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` (the file exists at the `done` path; the `to-do` folder does not exist).

Acceptance criteria:
- T8.AC1: `tail -n +137 .dev/estimation/evidence/dataset-rebuild-20261203.md` starts with a blank line or the heading `## Decision (issue 1183)` and contains the date 2026-12-04 and the word "separate".
- T8.AC2: `grep -c 'no further investigation' .dev/estimation/evidence/dataset-rebuild-20261203.md` prints 0.
- T8.AC3: `git diff` of this file shows only the added section and the one path line; `ls .dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` finds the file.

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: 892c0457fa54143230de3a4dd25f76170bfdf11e
Diff against the start snapshot: 
diff --git a/.dev/estimation/evidence/dataset-rebuild-20261203.md b/.dev/estimation/evidence/dataset-rebuild-20261203.md
index 1ed5532be..ba8f7673e 100644
--- a/.dev/estimation/evidence/dataset-rebuild-20261203.md
+++ b/.dev/estimation/evidence/dataset-rebuild-20261203.md
@@ -44,7 +44,7 @@ The owner's coordinator decided on 3 Dec 2026 that a fresh build over the same r
 
 The `build-dataset` command of the CLI calls the same `build_dataset.run` but passes no registry hook, so its snapshot would carry no `subsystems` and `estimate build-table` would refuse it (`estimate_table.py:93-96`). The script below therefore does what `rebuild.rebuild` does (`rebuild.py:97-175`) minus its comparison of input hashes. It reads the survey files and raw pages of the first snapshot in place and scans every session log under `~/.claude/projects/` again.
 
-Command: `uv run python -I ./artifacts/fresh-build.py` of the plan package (`.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py`), run from the repository root, 3 Dec 2026 about 21:00 UTC. It exited 0 and printed `new snapshot 941292874988; included 62, excluded 229`. It printed no refusal and no skipped-input message.
+Command: `uv run python -I ./artifacts/fresh-build.py` of the plan package (`.dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py`), run from the repository root, 3 Dec 2026 about 21:00 UTC. It exited 0 and printed `new snapshot 941292874988; included 62, excluded 229`. It printed no refusal and no skipped-input message.
 
 New snapshot: `941292874988` (`.dev/estimation/dataset/941292874988/`, with `.dev/estimation/local/941292874988/`, git-ignored). Its manifest names `4af79006e845` as `input_snapshot` because the raw pages are read from there (the script passes `input_snapshot="4af79006e845"`, as the plan text prescribes; no acceptance check depends on it).
 
@@ -134,3 +134,11 @@ policy_sha256 equals last policy-hash.txt line: True registry_sha256 non-null: T
 - The scan read more logs than the first one: 394 main session logs (311 before), 5641 subagent logs (2919 before), 324,805 intervals (176,501 before), 57 issues with an attributed session (40 before). The oldest transcript timestamp did not move (2026-04-23).
 - A field-by-field comparison of the 55 public records of the new snapshot with those of `4ee616f7a807` (`/tmp/ironclaude-impl/cmp.py`, same `record_key` set) found 0 records with a changed coverage class, 0 with changed active hours, and 0 with any other changed field outside the hours and sources. The added logs therefore changed no public record. Why: not established here. The record set is the survey of 30 Nov 2026, so claims made since then are not in it. By file time the oldest main log on disk is dated 10 Nov 2026, so logs of older work may no longer exist; that is a reading of the file dates, not a checked cause for any record.
 - One repository name now matches more than one repository in the scan (the coverage file lists it as ambiguous; it was 0 before). It is not named here because it may be non-public.
+
+## Decision (issue 1183)
+
+Recorded on 2026-12-04, from the owner's answer to the coordinator in chat.
+
+- **The refusal is the guard working as designed.** The rebuild compares the hashes of its inputs with the hashes the first snapshot's committed manifest records (`src/superclaude/cli/estimate/rebuild.py`, lines 145 to 166) and refuses when they differ. Exactly one input differs: the git-ignored `survey-local.json` no longer hashes to the value the manifest records (see "Which input differs" above). The code, its message and its tests are not changed.
+- **The cause is a hypothesis, not proven.** Commit `6e3cad939` rewrote the local file on 2026-12-01 (see "Probable cause" above), but the old content of the file is not stored anywhere, so the difference cannot be inspected.
+- **The owner's decision (2026-12-04).** The cause is to be investigated as separate work, which the coordinator authorizes and files; it is not done in issue 1183. Until that investigation concludes, snapshot `941292874988` is the dataset of record, a rebuild of `4af79006e845` keeps refusing, and the fresh build described under "Fresh build" above is the supported way to make a new snapshot.


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep `dataset-rebuild-20261203` over src, tests, docs, .dev/estimation): the task edits a record file only (one path on line 47, one section appended after line 136); no symbol changed. Readers: band-simple-medium.md line 5 (a name reference), launch-before-after.md lines 112 and 146-154 (quotes of this file; line 154 quotes the path on line 47 and is changed by Task 9, not this task), and .dev/estimation/tools/launch_before_after.py, which copies fixed line ranges (COVERAGE_LINES, REFUSAL_LINES) of this file; those ranges lie before line 137 and the edit added no line before 137 and removed none (the path fix is inside line 47), so the ranges still point at the same text. rebuild.py, its message and tests/estimate/test_rebuild.py are untouched.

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
