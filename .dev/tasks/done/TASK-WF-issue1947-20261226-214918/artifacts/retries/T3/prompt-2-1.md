ac81e9dc9f17c563dc284a5a2773a10902484a5f
Review one task for spec compliance.

Task brief: 
## Task 3: Run the check on the 5 newest real packages to its end and write what is confirmed into the README

Depends on: Task 2

Run the fixed check from the folder `.dev/eval-workspaces/exp-cost-recording/` on the 5 newest finished packages and capture its output and running time: `uv run superclaude evidence capture --kind command --out <this package folder>/artifacts/t3-real-check.md --owner TASK-WF-issue1947-20261226-213419 -- uv run python -X faulthandler -m expcost.realcheck <repository root>/.dev/tasks/done ~/.claude/projects --max 5`, timed with the shell's `time` or two `date` calls around it (source: third and fifth acceptance criteria). The output of `realcheck` holds package names, counts and error names only.

Then rewrite the entry on the real-file check in the "Known limits" section of `.dev/eval-workspaces/exp-cost-recording/README.md` (today it says the check "is not confirmed on the current code" and names a suspected cause) so that it says what is true after the fix: the date of the run, how many packages were tried, how many were read (`ok=`), the rejections per error name, the measured running time, the limit the check enforces if it has one, and the cause of the earlier crash as `./artifacts/t2-cause.md` states it (named, or not found). Correct any other entry of "Known limits" that this plan made untrue (the entry on an opener that cannot be read, and the entry that the four newest real packages were rejected for script-built record lines if the new run shows another count or reason). Claim nothing that the run did not show.

Acceptance criteria:
- `./artifacts/t3-real-check.md` holds the captured run: it ended on its own, with the count line of `realcheck` or with its clean limit line, and its exit code is not 139 and not a signal. If the run ends in a crash, this task is not done and the work returns to Task 2.
- The README "Known limits" section names the date, the tried and read counts, the rejections per error name and the measured running time of that run, and these equal the values in `./artifacts/t3-real-check.md`.
- The README no longer says the check is "not confirmed on the current code", and no sentence says the reader works on most real packages or states a count the run did not show.
- The README states the cause of the earlier exit code 139 as `./artifacts/t2-cause.md` does: named with its evidence in one sentence, or not found.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes (the README tests in `tests/test_realcheck.py` included); its summary is `./artifacts/t3-tests.md`.
- No saved session file and no text of a real session is in any file this task writes.
Global constraints: 
## Constraints

- Only files under `.dev/eval-workspaces/exp-cost-recording/` and this package change. No installed command, skill, agent or hook changes.
- Nothing may turn a package that is rejected today into one that is accepted without an error. A shell form the reader cannot follow ends in a rejected package.
- The reader makes no model call and no network call, and `expcost/sessions.py`, `expcost/record.py`, `expcost/survey.py` and `expcost/realcheck.py` import the standard library and `expcost` only (`tests/test_incomplete_privacy.py` and `tests/test_realcheck.py` check this).
- Saved session files are private. No message text and no command text of a real session may be printed, written into an evidence file, the README, a test or a commit; counts, file names, error names, function names of this tool and running times only. No saved session file is copied into git.
- Evidence of a command is written with `uv run superclaude evidence capture`; a generated file of more than 1000 lines stays out of git.
- The rule that `expcost.realcheck` stops after the first package it reads (`rows: ok`) or after `--max` packages is planned behaviour of part 01 and stays. The count it reports is its last line (`tried=`, `ok=`, `rejected=` and the rest).
- Each of the two halves gets a test that is written first and fails on the code before its fix.
- The part tests are run with `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q`. A full repository test run is not part of this plan.
Start sha: ac81e9dc9f17c563dc284a5a2773a10902484a5f
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-cost-recording/README.md b/.dev/eval-workspaces/exp-cost-recording/README.md
index c5e4e339b3..d55ca6e266 100644
--- a/.dev/eval-workspaces/exp-cost-recording/README.md
+++ b/.dev/eval-workspaces/exp-cost-recording/README.md
@@ -99,11 +99,12 @@ Counts only, from the 100 newest session files of this repository and their help
 - A task whose start and end lines are written by one reply has an empty span; when the same reply also writes another task's start line, the package is rejected as an overlap.
 - Work of another package done in the same session between this package's first start and last record line is counted in this package's `outside` row.
 - A session that worked on a task and wrote no record line through a resolved path is left out, so its work is in no row.
-- A record line that a script builds from its arguments or variables (such as `echo "T$1: start sha=$2"`) is not found, like any line built from a shell variable, and so rejects its package. The four newest real packages tried on 2026-12-26 were rejected for this reason: their sessions wrote the lines through such helper scripts. A script written by a shell command instead of a `Write` call (its record line then has no call and the package is rejected), a script written in another session file, and a program that opens the record itself (a Python script) are not followed either. A written script run behind another word (`timeout 30 bash w.sh`, `sudo`, `env`, `then bash w.sh`, `bash -o pipefail w.sh`), fed to a shell (`bash < w.sh`, `cat w.sh | bash`) or named through a variable or `~` is not followed, so its record line has no call and the package is rejected. The same holds for a file passed on with `cat` or `<` when the record write stands in another statement or line (a group `{ cat f; } >> progress.md`, a loop fed at its end with `done < f`, a line continued after `|` or `\`). A script run by its path from the working folder after a `cd` to another folder in the same command is still followed.
+- A record line that a script builds from its arguments or variables (such as `echo "T$1: start sha=$2"`) is not found, like any line built from a shell variable, and so rejects its package. In an earlier run on 2026-12-26 the four newest real packages of that time were rejected for this reason: their sessions wrote the lines through such helper scripts. In the run of 23:09 UTC on the current code the three newest packages were rejected with `UnmatchedRecord` for a start line; which form their sessions used was not looked up for that run. A script written by a shell command instead of a `Write` call (its record line then has no call and the package is rejected), a script written in another session file, and a program that opens the record itself (a Python script) are not followed either. A written script run behind another word (`timeout 30 bash w.sh`, `sudo`, `env`, `then bash w.sh`, `bash -o pipefail w.sh`), fed to a shell (`bash < w.sh`, `cat w.sh | bash`) or named through a variable or `~` is not followed, so its record line has no call and the package is rejected. The same holds for a file passed on with `cat` or `<` when the record write stands in another statement or line (a group `{ cat f; } >> progress.md`, a loop fed at its end with `done < f`, a line continued after `|` or `\`). A script run by its path from the working folder after a `cd` to another folder in the same command is still followed.
 - A heredoc that is piped to a shell while the same line also redirects output to a file (`cat <<EOF | bash > /tmp/out`) is read as a stored script, so a record write in its body is not found, its record line has no call and the package is rejected.
 - A command that runs the same written script twice gets the script's record lines once, so the second copy of each line has no call and the package is rejected.
 - Two characters `<<` that are not a heredoc (a shift in arithmetic such as `$((1<<2))`, or `<<` inside a quoted text) are read as an opener that cannot be read, so a record write on a later line of the same command is not found and the package is rejected.
-- The check against real saved session files (`expcost/realcheck.py`) is not confirmed on the current code. An earlier version read 1 of the 5 newest real finished packages on 2026-12-26. The last attempt on a later version ran into its 38-minute limit and ended with exit code 139 and no count. Suspected cause, not verified: a search pattern is built for every written file for every shell command.
+- The check against real saved session files (`expcost/realcheck.py`) was run to its end on the current code on 2026-12-26 (23:09 UTC) with `--max 5`: it tried 4 packages and stopped at the first one that gave rows, so the fifth was never tried (`tried=4 ok=1`). 1 package was read, 3 were rejected, all with `UnmatchedRecord` for a start line (`kind=start`); `no_session_files=0`, `left_out=13`, `left_out_read_errors=0`. The running total of the one package read matches neither sum (`match=none`). The run took 316 seconds and ended with exit code 0. The check enforces its own limit of 1800 seconds (`--limit-seconds`). One run on four packages says nothing about how many real packages the reader can read.
+- The earlier exit code 139 of that check did not come from `expcost`: it came from the measuring wrapper around it, whose periodic stack dump (Python's fault handler, every fixed number of seconds) crashed while the main thread was building search patterns; two runs with the wrapper crashed with the same cut-off dump, and the run without it did not crash but did not end within 40 minutes. It did not end because a search pattern was built again for every written file for every shell command; the patterns are now built once per file name. Why the fault handler's dump itself crashes was not traced into the interpreter.
 - A running total that matches neither sum is reported, not explained.
 - A shell command that both searches for and writes a record line in one call is counted by every match in its text and so can reject its package. One command that writes to two task records gives every line to the first target.
 - A record line whose task id is built from a shell variable (such as `T$N: start sha=`) is not found and so rejects its package.

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t3-real-check.md
argv: uv run python -X faulthandler -m expcost.realcheck /home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/tasks/done /home/coder/.claude/projects --max 5
exit code: 0
result: pass
complete: yes
summary: kind=command kept=5 of=5 truncated=no
raw: .dev/evidence/TASK-WF-issue1947-20261226-213419/t3-real-check-20261226T231438Z-140b807d.log sha256=140b807d0126ca9036ae5ad5fb2bab2bc1425ac605665dce10f28251342039dd bytes=682 lines=5 redactions=0
@@ raw 1-5 sha256=140b807d0126ca9036ae5ad5fb2bab2bc1425ac605665dce10f28251342039dd
TASK-WF-part12Source-20261226-180703: sessions=1 helpers=257 UnmatchedRecord task=1 kind=start
TASK-WF-plan01RunnerRege-20261226-151411: sessions=1 helpers=89 UnmatchedRecord task=2 kind=start
TASK-WF-plan01SessionRea-20261226-145800: sessions=1 helpers=108 UnmatchedRecord task=1 kind=start
TASK-WF-issueSummaryVari-20261226-143157: sessions=1 helpers=60 rows: ok kinds=task:4,round:4,review:7,outside:1,other:1,totals_check:1,client_starts:0 package=380,44281476,2265128,231226 other=459949,182026295,9944781,1822803 merged=460329,226307771,12209909,2054029 match=none incomplete=False
tried=4 ok=1 rejected=UnmatchedRecord:3 no_session_files=0 left_out=13 left_out_read_errors=0

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t3-time.md
argv: head -3 /tmp/claude-1000/-home-coder-workspaces-worktrees-IronClaude-issue-1666/8f31c8c8-9199-4251-b90d-29c640fd9f61/tasks/b894r09i3.output
exit code: 0
result: pass
complete: yes
summary: kind=command kept=3 of=3 truncated=no
raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t3-time-20261226T231526Z-528e8dc1.log sha256=528e8dc13a86b7a2f3b4d637f1431102e902076ef4bde9b09ceb2bbf888c6d3a bytes=71 lines=3 redactions=0
@@ raw 1-3 sha256=528e8dc13a86b7a2f3b4d637f1431102e902076ef4bde9b09ceb2bbf888c6d3a
start 2026-12-26T23:09:22Z
end 2026-12-26T23:14:38Z
exit=0 seconds=316

Codegraph context
index_state: fresh
checked_at: 2026-12-26T21:55:51Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor): this task changes no code symbol; it changes two entries of the README "Known limits" section. The README is read by tests/test_realcheck.py (`test_readme_names_only_functions_the_code_has`).
Evidence files written by this task in the package artifacts folder (outside the retry folder, may be read): t3-real-check.md (the captured run), t3-time.md (the two date lines around the run, its exit code and its seconds), t3-tests.md. The cause file of Task 2 is artifacts/t2-cause.md. Full contents of t3-real-check.md and t3-time.md follow in the diff as new files.
Coordinator order for this run (2026-12-26 21:55 UTC): the run is started with `nice -n 10` in front; the plan's `--owner` value names the archived first package and stays as written; "The note that the 5-newest run can stop at the first good row: the README must then say how many packages were really tried, not 5."

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/eval-workspaces/exp-cost-recording/README.md b/.dev/eval-workspaces/exp-cost-recording/README.md
index 05c42a0ac1..d55ca6e266 100644
--- a/.dev/eval-workspaces/exp-cost-recording/README.md
+++ b/.dev/eval-workspaces/exp-cost-recording/README.md
@@ -103,7 +103,7 @@ Counts only, from the 100 newest session files of this repository and their help
 - A heredoc that is piped to a shell while the same line also redirects output to a file (`cat <<EOF | bash > /tmp/out`) is read as a stored script, so a record write in its body is not found, its record line has no call and the package is rejected.
 - A command that runs the same written script twice gets the script's record lines once, so the second copy of each line has no call and the package is rejected.
 - Two characters `<<` that are not a heredoc (a shift in arithmetic such as `$((1<<2))`, or `<<` inside a quoted text) are read as an opener that cannot be read, so a record write on a later line of the same command is not found and the package is rejected.
-- The check against real saved session files (`expcost/realcheck.py`) was run to its end on the current code on 2026-12-26 (23:09 UTC) with `--max 5`: it tried 4 packages and stopped at the first one that gave rows, so the fifth was never tried (`tried=4 ok=1`). 1 package was read, 3 were rejected, all with `UnmatchedRecord` (a start line of a task with no call that wrote it); `no_session_files=0`, `left_out=13`, `left_out_read_errors=0`. The running total of the one package read matches neither sum (`match=none`). The run took 316 seconds at low priority and ended with exit code 0; of that, reading every session and helper file of the matching projects folders once takes about 150 to 180 seconds and about 1.9 GB of memory. The check enforces its own limit of 1800 seconds (`--limit-seconds`). One run on four packages says nothing about how many real packages the reader can read.
+- The check against real saved session files (`expcost/realcheck.py`) was run to its end on the current code on 2026-12-26 (23:09 UTC) with `--max 5`: it tried 4 packages and stopped at the first one that gave rows, so the fifth was never tried (`tried=4 ok=1`). 1 package was read, 3 were rejected, all with `UnmatchedRecord` for a start line (`kind=start`); `no_session_files=0`, `left_out=13`, `left_out_read_errors=0`. The running total of the one package read matches neither sum (`match=none`). The run took 316 seconds and ended with exit code 0. The check enforces its own limit of 1800 seconds (`--limit-seconds`). One run on four packages says nothing about how many real packages the reader can read.
 - The earlier exit code 139 of that check did not come from `expcost`: it came from the measuring wrapper around it, whose periodic stack dump (Python's fault handler, every fixed number of seconds) crashed while the main thread was building search patterns; two runs with the wrapper crashed with the same cut-off dump, and the run without it did not crash but did not end within 40 minutes. It did not end because a search pattern was built again for every written file for every shell command; the patterns are now built once per file name. Why the fault handler's dump itself crashes was not traced into the interpreter.
 - A running total that matches neither sum is reported, not explained.
 - A shell command that both searches for and writes a record line in one call is counted by every match in its text and so can reject its package. One command that writes to two task records gives every line to the first target.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t3-real-check.md b/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t3-real-check.md
deleted file mode 100644
index 3de8db2557..0000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t3-real-check.md
+++ /dev/null
@@ -1,12 +0,0 @@
-argv: uv run python -X faulthandler -m expcost.realcheck /home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/tasks/done /home/coder/.claude/projects --max 5
-exit code: 0
-result: pass
-complete: yes
-summary: kind=command kept=5 of=5 truncated=no
-raw: .dev/evidence/TASK-WF-issue1947-20261226-213419/t3-real-check-20261226T231438Z-140b807d.log sha256=140b807d0126ca9036ae5ad5fb2bab2bc1425ac605665dce10f28251342039dd bytes=682 lines=5 redactions=0
-@@ raw 1-5 sha256=140b807d0126ca9036ae5ad5fb2bab2bc1425ac605665dce10f28251342039dd
-TASK-WF-part12Source-20261226-180703: sessions=1 helpers=257 UnmatchedRecord task=1 kind=start
-TASK-WF-plan01RunnerRege-20261226-151411: sessions=1 helpers=89 UnmatchedRecord task=2 kind=start
-TASK-WF-plan01SessionRea-20261226-145800: sessions=1 helpers=108 UnmatchedRecord task=1 kind=start
-TASK-WF-issueSummaryVari-20261226-143157: sessions=1 helpers=60 rows: ok kinds=task:4,round:4,review:7,outside:1,other:1,totals_check:1,client_starts:0 package=380,44281476,2265128,231226 other=459949,182026295,9944781,1822803 merged=460329,226307771,12209909,2054029 match=none incomplete=False
-tried=4 ok=1 rejected=UnmatchedRecord:3 no_session_files=0 left_out=13 left_out_read_errors=0
diff --git a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t3-time.md b/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t3-time.md
deleted file mode 100644
index b22fc33772..0000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t3-time.md
+++ /dev/null
@@ -1,10 +0,0 @@
-argv: head -3 /tmp/claude-1000/-home-coder-workspaces-worktrees-IronClaude-issue-1666/8f31c8c8-9199-4251-b90d-29c640fd9f61/tasks/b894r09i3.output
-exit code: 0
-result: pass
-complete: yes
-summary: kind=command kept=3 of=3 truncated=no
-raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t3-time-20261226T231526Z-528e8dc1.log sha256=528e8dc13a86b7a2f3b4d637f1431102e902076ef4bde9b09ceb2bbf888c6d3a bytes=71 lines=3 redactions=0
-@@ raw 1-3 sha256=528e8dc13a86b7a2f3b4d637f1431102e902076ef4bde9b09ceb2bbf888c6d3a
-start 2026-12-26T23:09:22Z
-end 2026-12-26T23:14:38Z
-exit=0 seconds=316

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T3.AC3 at=.dev/eval-workspaces/exp-cost-recording/README.md:106 anchor="states a count the run did not show" chk=amiss:y,false:n,harm:n,constraint:n family=readme-claims-beyond-run fix=Take "of that, reading every session and helper file ... takes about 150 to 180 seconds and about 1.9 GB of memory" out of the sentence about the 23:09 run, or attribute it to the separate measurements of 22:52 and 23:03 UTC in t2-cause.md without "of that" covers="no sentence says the reader works on most real packages or states a count the run did not show" first=A1 origin=new: The sentence on the 316-second run goes on "of that, reading ... takes about 150 to 180 seconds and about 1.9 GB of memory". The captured run shows neither figure (artifacts/t3-real-check.md:8-12, artifacts/t3-time.md:8-10). They come from two other runs recorded in artifacts/t2-cause.md:23-24 and :43 (177 s and 1927720 KB at 23:03, 148 s at 22:52). The figures are evidenced, but "of that" presents them as part of this run.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-cost-recording/README.md:106 anchor="Claim nothing that the run did not show." chk=amiss:n,false:n,harm:n,constraint:y family=readme-claims-beyond-run fix=Write "all with `UnmatchedRecord` for a start line" as line 102 already does, and drop "at low priority" or add an evidence line showing the `nice` prefix covers="Claim nothing that the run did not show." first=A1 origin=new: Line 106 explains the three rejections as "(a start line of a task with no call that wrote it)". The run prints only the error name, task and kind (.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:67), not which side was short. `UnmatchedRecord` with a task and kind is also raised for the opposite case, "a call wrote a line the record does not hold" (.dev/eval-workspaces/exp-cost-recording/expcost/record.py:125), and for a paired call whose reply is missing (record.py:58). So the run does not show which case occurred. The same sentence says the run was "at low priority"; the recorded command line (artifacts/t3-real-check.md:1) and the timing file (artifacts/t3-time.md:8-10) show no `nice`, so no evidence line backs it.
Saved-probe re-check hit locations (may be empty): 
.dev/eval-workspaces/exp-cost-recording/README.md:19
.dev/eval-workspaces/exp-cost-recording/README.md:45
.dev/eval-workspaces/exp-cost-recording/README.md:102
.dev/eval-workspaces/exp-cost-recording/README.md:106
.dev/eval-workspaces/exp-cost-recording/README.md:107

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
