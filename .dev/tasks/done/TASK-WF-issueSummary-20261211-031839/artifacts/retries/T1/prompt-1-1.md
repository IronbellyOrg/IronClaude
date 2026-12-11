97d0b7a0ad98729a6d28228e5995209a54b8e1d3
Review one task for spec compliance.

Task brief: ## Task 1: Mark the four scripts of the revision package archived and not rerunnable

Covers: REQ-1081001

In `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/` add a comment block to each of these four files: `readtime-cover.sh` (package path on its line 7, draft path on line 9), `credit-lint.sh` (lines 9 and 10), `census-tools/final-gate.sh` (draft path on line 13) and `census-tools/mk_review.py` (package path on line 27, draft path on line 28). Place the block after the shebang line when the file has one; in `mk_review.py`, whose line 1 opens a docstring that runs to line 9 and which has no shebang, place the block before line 1 so the lines stay comments. The block, in the comment syntax of the file, says in three or four lines: this is a one-off check of the revision package; it is archived and not rerunnable; and it reads the draft `.dev/issues/761/gap-coverage-761.draft.md`, which was never committed. In the three files that also name the package folder by its old to-do location (`readtime-cover.sh`, `credit-lint.sh`, `mk_review.py`) add one more line saying so, because that package now sits under the done folder. `final-gate.sh` derives its package folder from its own location (its lines 10 and 11), so its block names only the draft dependency. Change no executable line. `artifacts/section-hashes.sh` (default draft path on its line 4) is not edited by this plan.

Before editing, search the document, the package and `.dev/issues/` for citations of a line number of these four files (for example `readtime-cover.sh:7`). The files `change-feed.md`, `make-feed.py`, `impl-notes-common.md` and `credit-lint.py` of the package mention the script names; read each hit. A hit that cites a line number of one of the four files is reported in the executor's closing message (the added comment lines shift those numbers; that is the only side effect); the citing files are not rewritten.

Acceptance criteria:
- The four files each carry the archive comment block and `git diff` of each shows only added comment lines.
- `bash -n` exits 0 on `readtime-cover.sh`, `credit-lint.sh` and `census-tools/final-gate.sh`, and `uv run python -I -c "import ast,sys; ast.parse(open(sys.argv[1]).read())" <path>` exits 0 on `census-tools/mk_review.py`; when `shellcheck` is installed, `shellcheck --severity=warning` gives the same result on the three shell files before and after the edit (the repository's pre-commit hook runs it at that severity), and when it is not installed that is stated.
- None of the four scripts was run, and the search for line-number citations is reported with its hit count (zero is a valid result).
- The finding of the Augment review on `readtime-cover.sh` is answered by the archive mark, in the words of the criterion: archived and not rerunnable, including its dependency on the uncommitted draft.

AC ids (one per acceptance bullet, in order):
T1.AC1: The four files each carry the archive comment block and `git diff` of each shows only added comment lines.
T1.AC2: `bash -n` exits 0 on `readtime-cover.sh`, `credit-lint.sh` and `census-tools/final-gate.sh`, and `uv run python -I -c "import ast,sys; ast.parse(open(sys.argv[1]).read())" <path>` exits 0 on `census-tools/mk_review.py`; when `shellcheck` is installed, `shellcheck --severity=warning` gives the same result on the three shell files before and after the edit (the repository's pre-commit hook runs it at that severity), and when it is not installed that is stated.
T1.AC3: None of the four scripts was run, and the search for line-number citations is reported with its hit count (zero is a valid result).
T1.AC4: The finding of the Augment review on `readtime-cover.sh` is answered by the archive mark, in the words of the criterion: archived and not rerunnable, including its dependency on the uncommitted draft.
Global constraints: ## Constraints

- The document is `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`, taken as it stands in this checkout. It already holds Clay's answers to all 18 slots (decision log P4, pull request 1106), so the issue text that calls the slots open is out of date.
- Frozen lines are defined at line level, and Task 2 saves them before any edit. In the 18 gap entries (headings `### Gap 1:` to `### Gap 18:`) a line is frozen when it starts with `**coverage**:`, `**state**:`, `**owner decision**:` or `decided cover:`, or when it is a claim-table row (it starts with `| G` followed by the gap number, `.c` and the claim number, for example `| G14.c1 |`). Also frozen: the header line that starts with `status:`, and the whole block from the heading `### P2: approval record` down to the line before the heading `### Change log` (the P2 approval, the P4 decision log and the P5 lines). A wording fix is never made in the same pull request as a change to a frozen line. A change that would alter a frozen line goes into `./artifacts/owner-hold.md` and not into the document.
- The confirmation by a person is the owner's. This plan prepares the evidence and applies wording fixes; no file written by it may say that a person has confirmed anything, and the `Owner confirmation:` field of `./artifacts/owner-hold.md` stays empty.
- Reads of GitHub use only the read-only commands `gh issue view` (it also reads a pull request by its number), `gh pr view` and `gh pr diff` (the session's launch guard blocks the raw `gh` endpoint form), on the IronbellyOrg repositories IronClaude, Coder, IronOrca and IronFlow, with `--repo IronbellyOrg/<repo>` on every call. The field `stateReason` exists only for `gh issue view --json`; `gh pr view --json` has no such field. Nothing is posted to an issue, a label, a Project field or a pull request, and no owner slot is answered.
- The scripts of the archived package are edited only by adding comment lines; they are never run, because they read a draft that was never committed.
- No product code under `src/` or `tests/` changes. The pins are the commits named in the document header: `44e877319` (baseline), `02076ed80ce47ac078d15bfacec47827b6722953` (pin 1), `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (pin 2) and `0a1a8f8dece935a2d071914b24cad916824b8c7f` (the tip the post-pin counts are made at). All four exist in this checkout.
- Line numbers in the feed (`artifacts/change-feed.md`), the change log and the review records of the revision package are line numbers of the old draft, not of the document (offsets of 12 and 41 were found); every edit named by them is located in the document by its text.
- Reading is bounded by what each task names. An item that is not read is left listed with the reason, and that is an allowed outcome.
Start sha: 97d0b7a0ad98729a6d28228e5995209a54b8e1d3
Diff against the start snapshot: 
diff --git a/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/readtime-cover.sh b/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/readtime-cover.sh
index 6dd460dcf..eb17b8a4d 100644
--- a/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/readtime-cover.sh
+++ b/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/readtime-cover.sh
@@ -1,3 +1,6 @@
 #!/usr/bin/env bash
+# ARCHIVED, NOT RERUNNABLE: a one-off check of the revision package TASK-WF-revisionRequest2-20261201-080804 (issue 1081).
+# It reads the draft .dev/issues/761/gap-coverage-761.draft.md, which was never committed, and its package path (PKG below)
+# names the old to-do folder of a package that now sits under .dev/tasks/done/. Kept as a record only; do not run it.
 # Task 2 read-time cover script. Run from the worktree root: bash <this file>
 # Part 1 and Part 2 checks are in readtime-cover.py (see its header); this wrapper adds the section check:

diff --git a/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/credit-lint.sh b/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/credit-lint.sh
index bc15900a3..c7f50a48e 100644
--- a/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/credit-lint.sh
+++ b/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/credit-lint.sh
@@ -1,3 +1,6 @@
 #!/usr/bin/env bash
+# ARCHIVED, NOT RERUNNABLE: a one-off check of the revision package TASK-WF-revisionRequest2-20261201-080804 (issue 1081).
+# It reads the draft .dev/issues/761/gap-coverage-761.draft.md, which was never committed, and its package path (A below)
+# names the old to-do folder of a package that now sits under .dev/tasks/done/. Kept as a record only; do not run it.
 # Task 2 credit linter. Run from the worktree root: bash <this file> [--list]
 # Checks every pull-request credit of ./artifacts/evidence-moved.md and of the register rows of the draft that differ from

diff --git a/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/final-gate.sh b/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/final-gate.sh
index c49dcb81b..e08906993 100644
--- a/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/final-gate.sh
+++ b/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/final-gate.sh
@@ -1,3 +1,6 @@
 #!/usr/bin/env bash
+# ARCHIVED, NOT RERUNNABLE: a one-off tool of the revision package TASK-WF-revisionRequest2-20261201-080804 (issue 1081).
+# It reads the draft .dev/issues/761/gap-coverage-761.draft.md (DRAFT below), which was never committed. Kept as a record only;
+# do not run it.
 # Final gate of a task (read-only on the draft; writes only to the scratch folder it is given).
 # Usage: bash final-gate.sh <start copy> <scratch folder> <previous hash label, e.g. D4> <allowed sections, comma separated>

diff --git a/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/mk_review.py b/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/mk_review.py
index dd3c8f3d4..cb9ef1d87 100644
--- a/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/mk_review.py
+++ b/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/mk_review.py
@@ -1,2 +1,5 @@
+# ARCHIVED, NOT RERUNNABLE: a one-off tool of the revision package TASK-WF-revisionRequest2-20261201-080804 (issue 1081).
+# It reads the draft .dev/issues/761/gap-coverage-761.draft.md, which was never committed, and its package path (PKG below)
+# names the old to-do folder of a package that now sits under .dev/tasks/done/. Kept as a record only; do not run it.
 """Make the review inputs and the closed-template prompt of one review of one task (parent tool, writes only review inputs,
 the saved prompt and one git ref).

NEW FILE (untracked, not in the start snapshot): /home/coder/workspaces/worktrees/IronClaude/issue-1081/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-031839/artifacts/t1-checks.log
1	--- bash -n (exit 0 expected)
2	bash -n ok: readtime-cover.sh
3	bash -n ok: credit-lint.sh
4	bash -n ok: census-tools/final-gate.sh
5	--- ast.parse
6	ast ok: .dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/mk_review.py
7	--- shellcheck
8	shellcheck not installed: not run
9	--- diff stat (added lines only expected)
10	3	0	.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/final-gate.sh
11	3	0	.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/census-tools/mk_review.py
12	3	0	.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/credit-lint.sh
13	3	0	.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/readtime-cover.sh
14	--- changed lines that are not added comment lines (none expected)
15	count=1
16	--- line-number citation search (outside issue 1081 files)
17	0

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
