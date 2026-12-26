7ca55d6a3669449a0455f0a387f3202c46fc4b3b
Review one task for spec compliance.

Task brief: Task 6 (id T6) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 124 to 143; Read them. The AC ids T6.AC1 to T6.AC4 are the four bullets under its 'Acceptance criteria:' line (plan lines 140 to 143), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/. 'The four labels of the What each answer does: lines' are the labels in the section '## In plain words' at the top of the delivery file.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: 7ca55d6a3669449a0455f0a387f3202c46fc4b3b
Diff against the start snapshot: The saved output of 'git diff 7ca55d6a3669449a0455f0a387f3202c46fc4b3b 5352b3d657d28ee85689df10911667e1b2534dab -- docs .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log' (start snapshot against the tree under review) is /tmp/ic919/diff-T6-2.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task appended the section '## The question for the owner' with one ask block at the end and changed nothing else in it), .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py (new: the script that runs the six checks) and .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log (new: its commands and output). You may Read the current files at those paths and run the script yourself from the repository root with 'uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py' (it is read-only apart from two list files in a temp folder). Two things to know and to judge: (1) the plan's first 'nothing changed' command also names the folder of generated copies; the launch guard of this session refuses a shell call that names that folder, so the script reads the same answer from plain 'git status --short' and says so in a comment; (2) how the script decides which file a cited line number belongs to is described in a comment above that check; it is the implementer's rule and yours to test against the file. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol of the product (the task adds text to one Markdown file, and a check script and its log under the package's artifacts folder). This is the second attempt: after the first review only the check script and its log changed (the rule for cited line numbers; the delivery file is as in the first review).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log
index 518c0e486..e1159c5cc 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log
@@ -1,9 +1,8 @@
-$ uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py   (run from the repository root on 2026-12-26; the script prints each command it runs)
 CHECK rows: pass: 46 of 46 command file paths and 38 of 38 skill folder paths are the first cell of exactly one row of their table
 
 CHECK disk: pass: command names that differ between disk and table: []; skill folder names that differ: []
 
-CHECK paths-and-lines: pass: 181 cited paths, missing: []; 609 cited line numbers checked, out of range: 0
+CHECK paths-and-lines: pass: 181 cited paths, missing: []; 627 line numbers are cited in the file (the word 'line' in any letter case), 627 of them checked against the length of their file, out of range: 0, without a file: 0
 
 CHECK ledger: pass: 857 ledger rows, without a disposition: 0, 'ruled out:' without a reason: 0; ledger ids without an entry: []; entries without a ledger row: []; 501 places listed in the read files, without a ledger row: 0; 212 search hit lines, without a ledger row: 0
 
@@ -406,14 +405,15 @@ src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
 src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
 src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
 (kept 396 tracked files inside the skill folders, leaving out the files directly in src/superclaude/skills)
-$ uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/read-check.py .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts t2 /tmp/t6-checks.kqbk_1g5/t2.txt
+$ uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/read-check.py .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts t2 /tmp/t6-checks.1047_qum/t2.txt
 t2: expected 46 files, answered 46, incomplete 0
-$ uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/read-check.py .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts t3 /tmp/t6-checks.kqbk_1g5/t3.txt
+$ uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/read-check.py .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts t3 /tmp/t6-checks.1047_qum/t3.txt
 t3: expected 183 files, answered 183, incomplete 0
-$ uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/read-check.py .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts t4 /tmp/t6-checks.kqbk_1g5/t4.txt
+$ uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/read-check.py .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts t4 /tmp/t6-checks.1047_qum/t4.txt
 t4: expected 213 files, answered 213, incomplete 0
 CHECK read-record: pass: 442 files in scope (46 command files and 396 tracked files of the skill folders); read-check runs that report a file without a complete latest answer: 0
 
+(the plan's first command of this check also names the folder of generated copies; a shell call that names it is refused in this session, so plain 'git status --short' is read instead and filtered for the three folders)
 $ git status --short
 ?? .dev/decisions/
 ?? .dev/issues/919/
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py
index 6f41bf9fa..da5aecef9 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py
@@ -1,4 +1,4 @@
-"""Task 6: the six checks of the plan, run from the repository root. Read-only apart from two list files in a temp folder.
+"""Task 6: the six checks of the plan, run from the repository root. Read-only apart from three list files in a temp folder.
 
 usage: uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py
 Prints each command it runs and its output, then one summary line per check. Exit 0 when every check passes.
@@ -71,17 +71,30 @@ def nlines(p):
 # skill folder (`SKILL.md`, `refs/create.md`, `scripts/release.sh`, `ccsession`), or by the words "skill file" (the
 # SKILL.md that the "File and step" line names, else the one of the entry's folder). "line N of that file" means the
 # file for which the "File and step" line cites the same N, and stays in force for the rest of the line.
-entry_file, entry_fs = None, {}
+# "line N of `<file>`" means the file named right after the number. "the same file" at the start of a list item
+# outside the entries means the file in force at the end of the line before. The word "line" counts in any letter
+# case. The entry's own file is in force for every field line of the entry, also the ones above "File and step".
+# A number for which no file is found is listed and fails the check; none is skipped.
+own = {}  # heading line number of an entry -> the first path of its "File and step" line
+head = None
 for no, l in enumerate(lines, 1):
     if l.startswith("### P-"):
+        head = no
+    elif l.startswith("## "):
+        head = None
+    elif head and l.startswith("- File and step:") and re.search(PATH, l):
+        own[head] = re.search(PATH, l).group(1)
+entry_file, entry_fs, last_target, no_file = None, {}, None, []
+for no, l in enumerate(lines, 1):
+    if l.startswith("### P-"):
+        entry_file, entry_fs = own.get(no), {}
+    elif l.startswith("## "):
         entry_file, entry_fs = None, {}
     paths = list(re.finditer(PATH, l))
     for m in paths:
         cited.add(m.group(1))
         if not pathlib.Path(m.group(1)).exists():
             missing.add(m.group(1))
-    if l.startswith("- File and step:") and paths:
-        entry_file = paths[0].group(1)
     folder = "/".join(entry_file.split("/")[:4]) if entry_file and entry_file.startswith("src/superclaude/skills/") else None
     events = [(m.start(), "path", m.group(1)) for m in paths]
     for m in re.finditer(r"`([A-Za-z0-9_./-]+)`", l):
@@ -92,28 +105,38 @@ for no, l in enumerate(lines, 1):
         sk = next((p for p in entry_fs if p.endswith("/SKILL.md")), f"{folder}/SKILL.md" if folder else None)
         if sk:
             events.append((m.start(), "path", sk))
-    for m in re.finditer(r"\blines? (\d+(?:(?:, | and | to |-)\d+)*)( of that file)?", l):
-        events.append((m.start(), "nums", (re.findall(r"\d+", m.group(1)), bool(m.group(2)))))
+    for m in re.finditer(r"(?i)\blines? (\d+(?:(?:, | and | to |-)\d+)*)( of that file| of (?=`))?", l):
+        events.append((m.start(), "nums", (re.findall(r"\d+", m.group(1)), m.group(2) or "", m.end())))
     target = entry_file if l.startswith("- ") and not l.startswith("- `") else None
+    if target is None and not entry_file and "the same file" in l:
+        target = last_target
     for _, kind, val in sorted(events, key=lambda e: e[0]):
         if kind == "path":
             target = val
             continue
-        nums, that = val
-        if that:
+        nums, tail, end = val
+        if tail == " of that file":
             target = next((p for p, ns in entry_fs.items() if nums[0] in ns), target)
+        elif tail:  # the file is named right after the number
+            target = next((v for pos, k, v in events if k == "path" and pos == end), target)
         if l.startswith("- File and step:") and target:
             entry_fs.setdefault(target, set()).update(nums)
         if not target or not pathlib.Path(target).is_file():
+            no_file.append(f"{DOC}:{no} cites line {', '.join(nums)} and no file was found for it")
             continue
         for n in nums:
             checked += 1
             if not 1 <= int(n) <= nlines(target):
                 out_of_range.append(f"{DOC}:{no} cites line {n} of {target} ({nlines(target)} lines)")
+    last_target = target
 for x in out_of_range:
     print("OUT OF RANGE", x)
-result("paths-and-lines", not missing and not out_of_range,
-       f"{len(cited)} cited paths, missing: {sorted(missing)}; {checked} cited line numbers checked, out of range: {len(out_of_range)}")
+for x in no_file:
+    print("NO FILE", x)
+written = sum(len(re.findall(r"\d+", m.group(1))) for m in re.finditer(r"(?i)\blines? (\d+(?:(?:, | and | to |-)\d+)*)", doc))
+result("paths-and-lines", not missing and not out_of_range and not no_file and checked == written,
+       f"{len(cited)} cited paths, missing: {sorted(missing)}; {written} line numbers are cited in the file (the word 'line' in any letter case), "
+       f"{checked} of them checked against the length of their file, out of range: {len(out_of_range)}, without a file: {len(no_file)}")
 
 # 4. Ledger
 ledger = {}
@@ -176,6 +199,7 @@ result("read-record", incomplete == 0 and total == 46 + len(tracked), f"{total}
 # The plan's first command also names the folder of generated copies (dot-claude). The launch guard of this session
 # refuses a shell call that names that folder, so the same answer is read here from plain `git status --short`:
 # no listed path may lie under src/superclaude, plugins or that folder.
+print("(the plan's first command of this check also names the folder of generated copies; a shell call that names it is refused in this session, so plain 'git status --short' is read instead and filtered for the three folders)")
 rc, status = run(["git", "status", "--short"])
 bad_status = [l for l in status.split("\n") if l[3:].startswith(("src/superclaude", "plugins", ".claude"))]
 rc, diff = run(["git", "diff", "--name-only", "origin/integration...HEAD", "--", "src/superclaude", "plugins"])

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T6.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py:95 anchor=amiss:"zero cited paths missing and zero cited lines out of range"; false:/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py:95; constraint:"every cited line number is within the length of its file" chk=y,y,n,y family=line-check-coverage fix=match "line" in any letter case; read "line N of <file>" (including "of the watch file" and "of the coordinator's file") as that file, not the one named before it; fail or list any number with no file instead of skipping it at lines 107-108; rerun and save the log covers="every cited line number is within the length of its file" first=A1 origin=new: The check never looks at 18 of the 627 cited line numbers in the delivery file, and the log reports "609 cited line numbers checked, out of range: 0" without saying so. 16 are written "Line N" or "Lines N" with a capital (delivery file lines 45, 800, 860, 873, 1140, 1240, 1250, 1280, 1330, 1370, 1550). The other 2 are skipped silently because the script finds no file for them (lines 46 and 878). I checked all 18 by hand and each is within its file, so only the script and log need fixing. Changing only the letter case would report false errors at lines 1240 and 1250, where the file is named after the number.
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:45, docs/designs/decide-call-sites.md:46, docs/designs/decide-call-sites.md:800, docs/designs/decide-call-sites.md:860, docs/designs/decide-call-sites.md:873, docs/designs/decide-call-sites.md:878, docs/designs/decide-call-sites.md:1140, docs/designs/decide-call-sites.md:1240, docs/designs/decide-call-sites.md:1250, docs/designs/decide-call-sites.md:1280, docs/designs/decide-call-sites.md:1330, docs/designs/decide-call-sites.md:1370, docs/designs/decide-call-sites.md:1550, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py (the check 'paths-and-lines'), .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log (the line 'CHECK paths-and-lines')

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
