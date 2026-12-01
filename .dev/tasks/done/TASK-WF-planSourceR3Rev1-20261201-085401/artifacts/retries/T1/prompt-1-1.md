4d7e020c35ee0d4b9945f1c5c4054ad735123179
Review one task for spec compliance.

Task brief: ## Task 1: Keep the re-score inputs, scores and proxy lines under .dev/issues/923/rescore/

Create the folder `.dev/issues/923/rescore/` and put these files in it (copies; the originals are scratch files outside the repository, so copy them first; if any source file is missing, stop and report the missing path instead of recreating it):
- `framework.md` from `/tmp/impl923/holdout/framework.md` (the framework text the scorers read, lines 1 to 203 of the framework document; sha256 fda51f68bf71fdb5e3206bd1d481bcffa9068147a36fd8634c65daf4693b236d).
- `items-blind.json` from `/tmp/impl923/blind/items.json` (5 items; sha256 2e7a227046a441cd4b939b32d645095461ddd09b1a1c42d806a371b0594c97f4).
- `items-holdout-a.json` from `/tmp/impl923/holdout/items.json` (items 290, 320, 324, 375, 387; sha256 d6c07592ae09bdcddb48241065f2a10d484d3ea1ec10fa8da8ecc72bc79ddf27).
- `items-holdout-b.json` from `/tmp/impl923/holdout/items-b.json` (items 438, 551, 571, 573, 607, 610, 926; sha256 1158f89392f84ca6812b5f11409215bb971f7255a6196762aa7892c24d588b88).
- `scores-blind.json`, `scores-holdout.json`, `scores-holdout-b.json` from `/tmp/impl923/blind/`.
- `compare.py` (from `/tmp/impl923/blind/compare.py`, the blind re-score comparison) and `compare-all12.py` (from `/tmp/impl923/blind/compare-all12.py`, the holdout totals). In the copies, change only the places that read `/tmp/impl923/blind/<file>.json` (one in `compare.py`, a loop over two names in `compare-all12.py`) so each reads the file of the same name from its own folder (`Path(__file__).resolve().parent`); add the `from pathlib import Path` import that needs; update the docstring so it no longer names a `/tmp` path and says to run the script from the repository root with `uv run python .dev/issues/923/rescore/<script>`. The scripts import `band` and `FACTORS` from `scripts/complexity_facts.py` and read the labelled set table of `docs/reference/complexity-framework.md`; do not change that logic.
- `proxy-lines-a.txt`: the 20 `gpt-6.1-sol` lines of the first holdout batch, from `/tmp/impl923/holdout/proxy-lines.txt`.
- `proxy-lines-b.txt`: the 25 `gpt-6.1-sol` lines of the second batch, taken with `grep 'gpt-6.1-sol'` from `/tmp/impl923/holdout/window-b.txt` (the window of proxy log lines 19080 to 19172).
- `hashes.txt`: sha256 of every file above, in `sha256sum` format, written with `sha256sum` run in the folder.
Before staging, run `git diff --quiet -- .dev/issues/923/blind-rescore.md .dev/issues/923/holdout-rescore.md .dev/issues/923/breadth-fix.md` and require exit code 0: the three records are staged new files, so a nonzero exit means this task changed one of them (N1). Then run `git add .dev/issues/923`. Leave `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md` unchanged.

Acceptance criteria (ids T1.ACk):
- T1.AC1: `.dev/issues/923/rescore/` holds the 12 files named above (4 inputs, 3 score files, 2 scripts, 2 proxy-line files and `hashes.txt`), and `cd .dev/issues/923/rescore && sha256sum -c hashes.txt` prints OK for every other file; the sha256 of `framework.md`, `items-blind.json`, `items-holdout-a.json` and `items-holdout-b.json` equal the four values above.
- T1.AC2: `proxy-lines-a.txt` has 20 lines and `proxy-lines-b.txt` has 25 lines, all containing `gpt-6.1-sol`, with no line naming another model.
- T1.AC3: From the repository root, `uv run python .dev/issues/923/rescore/compare.py` prints the six summary lines of its end (`blind=script 4 / 5`, `blind=reference 2 / 5`, `script=reference 3 / 5`, `blind within1 of reference 5 / 5`, `blind within1 of script 5 / 5` and `factors exact 27 / 35  within1 34 / 35`).
- T1.AC4: From the repository root, `uv run python .dev/issues/923/rescore/compare-all12.py` prints, in its `all 12` block, `new=script strict 11`, `new=label strict 7`, `script=label 6` and `factors equal 58 / 84  within1 80 / 84`.
- T1.AC5: `git diff --name-only HEAD` lists no path under `scripts/`, `tests/`, `src/` or `.claude/`, and the `git diff --quiet` check of the three local records, run before `git add`, exited 0 (N1).
Global constraints: - Documents only. Do not change `scripts/complexity_facts.py`, anything under `tests/` or `src/`, the band cutoffs, the Labelled set table rows, the Bands table or the Consumers table. Do not change the claim rubric, the Complexity field logic, any issue template or any file of issues 721, 898, 899, 930 or 921. Do not post the tier rule for issue 921; it needs the owner's typed go.
- Never stage `.claude/` and never use `git add -f`. Running `make sync-dev` is allowed: it writes only the gitignored `.claude/` mirrors, which are not part of the change set. `.dev/tasks/` is always staged (`git add .dev/tasks`).
- Base for every diff: `HEAD` of this branch, which is 6cc2e8291258e25d6fce531a72137ee8a7b0002e (the branch was fast-forwarded to `origin/integration` and holds no commit of its own). The plan commits nothing, so `HEAD` stays the base. Source AC2, AC3, AC4, AC6 and AC7 name `origin/integration`; they are read as `HEAD` because that ref moves when other work merges (pull request 990 moved it while this work ran). A diff criterion in this plan is `git diff HEAD -- <file>` for the hunks of one document and `git diff --name-only HEAD` for the changed-file list.
- Python only through UV (`uv run pytest`, `uv run python`). Do not commit or push in this plan; the pull request is opened afterwards by `/sc:pr-submit --monitor 3`. A task stages the files it creates with `git add <path>` so that `git diff --name-only HEAD` lists them. Untracked folders made by other work (`.dev/issues/991`, `.dev/issues/993` to `.dev/issues/996`, `.dev/reflect/`) are outside every file-list criterion.
- No live Jev call, no paid run and no GitHub write in this plan; `gh` is not called.
- New text uses no em dashes and no en-dash ranges, and is plain English. Every number in new text equals the number in the local record it comes from: `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md`. Nothing is re-derived.
- A statement about the holdout scorer's model is limited to what the records show: the gateway proxy log shows `gpt-6.1-sol` served both holdout batches with no fallback line, and the log has no run id.
- Issue numbers are plain text (for example "issue 991"); never pass a link flag to any tool.
- Where a task quotes text of a document to replace, it finds the text by that quoted wording, not by a line number: line numbers move when another task edits the same document.
Start sha: 4d7e020c35ee0d4b9945f1c5c4054ad735123179
Diff against the start snapshot: Changed files since start (4d7e020c35ee0d4b9945f1c5c4054ad735123179), stat:
 .dev/issues/923/rescore/compare-all12.py      |  82 +++++++++++
 .dev/issues/923/rescore/compare.py            |  58 ++++++++
 .dev/issues/923/rescore/framework.md          | 203 ++++++++++++++++++++++++++
 .dev/issues/923/rescore/hashes.txt            |  11 ++
 .dev/issues/923/rescore/items-blind.json      |  87 +++++++++++
 .dev/issues/923/rescore/items-holdout-a.json  |  68 +++++++++
 .dev/issues/923/rescore/items-holdout-b.json  | 151 +++++++++++++++++++
 .dev/issues/923/rescore/proxy-lines-a.txt     |  20 +++
 .dev/issues/923/rescore/proxy-lines-b.txt     |  25 ++++
 .dev/issues/923/rescore/scores-blind.json     |   1 +
 .dev/issues/923/rescore/scores-holdout-b.json |   1 +
 .dev/issues/923/rescore/scores-holdout.json   |   1 +
 12 files changed, 708 insertions(+)

Script edits (copies of /tmp/impl923/blind/compare.py and compare-all12.py against the staged copies):
diff --git a/tmp/impl923/blind/compare.py b/.dev/issues/923/rescore/compare.py
--- a/tmp/impl923/blind/compare.py
+++ b/.dev/issues/923/rescore/compare.py
@@ -1,10 +1,12 @@
 """Compare blind re-scores (scores-blind.json) with the original scores, bands and labels.
-Input: /tmp/impl923/blind/scores-blind.json  {"item": [Size, Breadth, Unknowns, Consequence, Coupling, Authority, Options]}
-Original scores and reference bands come from the Labelled set table of the framework doc."""
+Input: scores-blind.json in this folder  {"item": [Size, Breadth, Unknowns, Consequence, Coupling, Authority, Options]}
+Original scores and reference bands come from the Labelled set table of the framework doc.
+Run from the repository root: uv run python .dev/issues/923/rescore/compare.py"""
 
 import json
 import re
 import sys
+from pathlib import Path
 
 sys.path.insert(0, "scripts")
 from complexity_facts import FACTORS, band  # noqa: E402
@@ -16,7 +18,7 @@ for line in open("docs/reference/complexity-framework.md"):
     if m:
         g = m.groups()
         rows[g[0]] = {"kind": g[1], "orig": [int(x) for x in g[2:9]], "sum": int(g[9]), "computed": g[10], "reference": g[11], "split": g[12]}
-blind = json.load(open("/tmp/impl923/blind/scores-blind.json"))
+blind = json.load(open(Path(__file__).resolve().parent / "scores-blind.json"))
 out = []
 for item, sc in blind.items():
     r = rows[item]
diff --git a/tmp/impl923/blind/compare-all12.py b/.dev/issues/923/rescore/compare-all12.py
--- a/tmp/impl923/blind/compare-all12.py
+++ b/.dev/issues/923/rescore/compare-all12.py
@@ -1,8 +1,11 @@
-"""Compare gpt-6.1-sol holdout re-scores (batch a + b) with original scores, script bands and labels."""
+"""Compare gpt-6.1-sol holdout re-scores (batch a + b) with original scores, script bands and labels.
+Inputs: scores-holdout.json and scores-holdout-b.json in this folder.
+Run from the repository root: uv run python .dev/issues/923/rescore/compare-all12.py"""
 
 import json
 import re
 import sys
+from pathlib import Path
 
 sys.path.insert(0, "scripts")
 from complexity_facts import FACTORS, band  # noqa: E402
@@ -17,7 +20,7 @@ for line in open("docs/reference/complexity-framework.md"):
 
 new = {}
 for f in ("scores-holdout.json", "scores-holdout-b.json"):
-    new.update(json.load(open("/tmp/impl923/blind/" + f)))
+    new.update(json.load(open(Path(__file__).resolve().parent / f)))
 assert len(new) == 12, len(new)
 assert all(rows[i]["split"] == "holdout" for i in new)
 assert {i for i, r in rows.items() if r["split"] == "holdout"} == set(new)

Executor evidence logs (absolute paths; read them):
/home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t1-changed-files.log
/home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t1-compare-all12.log
/home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t1-compare.log
/home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t1-records-check.log
/home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t1-sha256-check.log

Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:57:58Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-923; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-923. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the task changed no symbol; the copied scripts only import band and FACTORS from scripts/complexity_facts.py, which is unchanged.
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
