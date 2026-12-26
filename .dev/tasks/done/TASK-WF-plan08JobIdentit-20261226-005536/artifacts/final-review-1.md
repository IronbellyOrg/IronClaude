Final whole-plan review, answer of the fresh reviewer p08-final-review-1, copied word for word from its saved session record.

pass
Path key: ROOT = /home/coder/workspaces/worktrees/IronClaude/issue-1775 ; PKG = ROOT/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536 ; SCRIPT = ROOT/src/superclaude/hooks/scripts/launch-job-identity.sh ; TESTS = ROOT/tests/hooks/test_launch_job_identity.py ; STDIN = ROOT/tests/hooks/test_launch_job_identity_stdin.py

**Task 1**
- T1.AC1 met: TESTS:1723, :1732, :1743, :1752, :1762, :1771, :1784, :1795, :1803, :1810 (one test per plan bullet; the case lists at TESTS:1680 and :1704 hold every named input). In my own run, `ruff check` and `ruff format --check` pass on both test files.
- T1.AC2 met: PKG/artifacts/t1-red.log:257-260 (exactly the three new-behaviour cases fail).
- T1.AC3 met: PKG/artifacts/t1-red.log:260 (3 failed, 211 passed; no other failure).
- T1.AC4 met: PKG/artifacts/t1-diff.patch:1. My own `git diff HEAD` of TESTS is byte-equal to it, with 231 added lines and 0 removed (first added line TESTS:1593).
- T1.AC5 met: TESTS:1602-1624 (every stand-in is written under `tmp_path`) and TESTS:31-45 (temporary home).
- T1.AC6 met: PKG/artifacts/t1-before.log:864 (only the three new-behaviour cases fail) and :882 (speed test passed); PKG/artifacts/t1-before-note.md:5-6 (coordinator: 1 passed, 56 deselected; 57 passed).

**Task 2**
- T2.AC1 met: PKG/artifacts/t2-tests-2.log:246-248 (2 failed, 214 passed; only the two early-exit cases fail) and :176 (read-limit test passes). The file the criterion names, PKG/artifacts/t2-tests.log:244-246, shows the same two failures for the tree before the coordinator-ordered fix.
- T2.AC2 met: PKG/artifacts/t2-tests-2.log:177-191 (all 15 byte cases pass); they also pass in my own run today.
- T2.AC3 met: SCRIPT:25-59 equal lines 20-54 of the script at HEAD (my diff shows only the five added header lines SCRIPT:20-24). SCRIPT:174-708 is byte-identical to the Python text at HEAD, and the file holds `<<'PY'` once.
- T2.AC4 met: SCRIPT:60-173 and :709-714 use only bash builtins, jq and uv; `bash -n` exits 0 in my run.
- T2.AC5 met: ROOT/src/superclaude/hooks/hooks.json:160 (no diff against HEAD).

**Task 3**
- T3.AC1 met: PKG/artifacts/t3-tests.log:230 (214 passed). My own run of both test files gave 238 passed. TESTS equals its end-of-Task-1 state (see T1.AC4).
- T3.AC2 met: PKG/artifacts/t3-tests.log:174-175 and :193-194; TESTS:1723 and :1762; SCRIPT:168-170. In my own trial uv is not started for an ordinary session over a pipe or a local stream socket, and is started for a record and for a broken link.
- T3.AC3 met: PKG/artifacts/t3-tests.log:195-218 (24 cases pass); TESTS:1771.
- T3.AC4 met: PKG/artifacts/t3-tests.log:219; TESTS:1784.
- T3.AC5 met: SCRIPT:174 and :708 (Python text byte-identical to HEAD, my diff).
- T3.AC6 met: ROOT/src/superclaude/hooks/hooks.json:160.

**Task 4**
- T4.AC1 met: PKG/artifacts/t4-status.txt:7-9. My own `cmp` of SCRIPT and ROOT/plugins/superclaude/hooks/scripts/launch-job-identity.sh exits 0; both are mode rwxr-xr-x.
- T4.AC2 met: PKG/artifacts/t4-sync.log:10, :260, :462 (three statuses 0). PKG/artifacts/t4-acceptance.log:834-835 (814 passed, 3 skipped, 1 xfailed, status 0; all nine named files have PASSED lines and no FAILED or ERROR line) and :845, :853 (speed test passed).
- T4.AC3 met: PKG/artifacts/t4-run-note.md:9-12 (coordinator's relayed result: 1 passed, 56 deselected; 57 passed). I did not run these two commands.
- T4.AC4 met: PKG/artifacts/t4-timing.md:7-18 (thirty times before, thirty after, exit statuses of the three full-size events), :20, :35.
- T4.AC5 met: PKG/artifacts/t4-status.txt:2-5. My own `git status` shows the three named files plus STDIN, which the coordinator allowed (PKG/artifacts/t2-coordinator-order.md:23). I read the "Extra files" line in the part 08 comment on issue 1775 and it names the file.
- T4.AC6 met: ROOT/src/superclaude/hooks/hooks.json:160.

**Notes entries**
- PKG/artifacts/retries/T2/notes.md:2 (F2.2, slow input made of NUL bytes): noted; closed at the end state by SCRIPT:78-81.
- PKG/artifacts/retries/T2/notes.md:3 (F2.5, extra locale warning line): noted.
- PKG/artifacts/retries/T2/notes.md:4 (F2.8, write-only input): noted; closed at the end state by SCRIPT:120, test STDIN:69.
- PKG/artifacts/retries/T2/notes.md:5 (F2.6, header gains more than two lines; it now gains five, SCRIPT:20-24): noted. No line is removed and the extra lines describe coordinator-ordered behaviour.
- PKG/artifacts/retries/T2/notes.md:6 (F2.7, `t2-tests.log` is the run before the fix): noted.
- PKG/artifacts/retries/T3/notes.md:2 (F3.7, header sentence incomplete for a failed read): noted.
- PKG/artifacts/retries/T3/notes.md:3 (F3.8): noted, and this one is my judgment, not a mechanical result. For input with 64 or more NUL bytes, SCRIPT:711 starts Python with six extra lines in front of the unchanged text and passes the kept bytes on descriptor 3. That is not literally the Task 2 command.
  - Why I do not confirm a yes: the Python text is byte-identical, and the bytes Python gets are proved equal (STDIN:245 and :279).
  - Earlier reviews measured the literal command at 6.8 to 27 seconds on such input, over the hook's 5-second limit, and graded that as breaking the "no guard refuses less" constraint.
  - The form came from the adviser brief the coordinator ordered.
  - The coordinator should know the form, and the pull request text should name it.
- PKG/artifacts/retries/T3/notes.md:4 (F3.9, socket input reads the machine's list of local sockets): noted; measured in PKG/artifacts/t4-timing.md:22-31.
- PKG/artifacts/retries/T3/notes.md:5 (superseded F3.4): history, not judged.
- PKG/artifacts/retries/T4/notes.md:2 (F1.1, untracked process folders under `.dev`): noted.
- I confirmed no yes on any notes entry.

**Saved-prompt comparison** (lines after the start-sha line and outside the seven slots, against the template in /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md)
- PKG/artifacts/retries/T1/prompt-1-1.md: same; line 1 is the Task 1 start sha.
- PKG/artifacts/retries/T2/prompt-1-1.md, prompt-2-1.md, prompt-2-2.md, prompt-2-3.md: same; line 1 is the Task 2 start sha.
- PKG/artifacts/retries/T3/prompt-1-1.md, prompt-1-2.md, prompt-2-2.md, prompt-3-1.md: same; line 1 is the Task 3 start sha.
- PKG/artifacts/retries/T4/prompt-1-1.md: same; line 1 is the Task 4 start sha.
- None of the ten has a changed, added, removed or reordered line, or a blank-line difference. They are whole prompts (slot bodies not shortened), which the rules allow. The name `prompt-1-2.md` in T3 is the recorded naming slip; its content matches.

**What was built, against the plan and the brief** (PKG/artifacts/retries/T3_brief-3.md)
- The early exit at SCRIPT:143-156 holds every condition of Task 3 and does not look at the tool name.
- My own trial compared the script at HEAD with the current script on 61 made-up inputs over a pipe, an ordinary file and a local stream socket, plus nine inherited shell settings (295 run pairs, temporary home).
- The only difference was an ordinary session under an inherited "exit on error" shell setting: the old script ended with status 1, the new one with 0. Neither is a refusal.
- No case was weaker, the launch store was unchanged, and the slowest call took 1.83 seconds.
- The coordinator's four conditions are met:
  - SCRIPT:110-129 and :161: input is read only when it is known to wait; the old path is taken when the flags cannot be read.
  - STDIN:56, :69 and :135: the three ordered tests.
  - The fast path uses bash builtins and jq only (jq is the program the plan itself names for the early exit).
  - PKG/artifacts/t4-timing.md:37 states the cost.

**Not checked**
- The two installer test commands (`tests/cli/test_install_hooks.py`): I did not run them; T4.AC3 rests on the coordinator's relayed result alone.
- The 14-minute acceptance set, `make sync-dev`, `make verify-sync` and `make lint`: not rerun. I reran only the two hook test files, ruff, `bash -n` and `cmp`.
- The timing table: not re-measured beyond the slowest time of my own trial.
- The full `make test` run the Constraints ask for before the commit: PKG/artifacts/full-run.log does not exist yet. It is due before the commit, not at this gate, so I did not count it.
- Other environments: bash other than 5.2.37, jq other than 1.7, and machines without `/proc` or with other flag numbers (there the script takes the old path by design; I read that from the code only).
- What Claude Code does when the hook passes 5 seconds, and what kind of input Claude Code really gives the hook.
- The pinned git refs of the reviewed trees and the spool copies of the prompts.
- Delivery of this result by SendMessage: my session's launch guard refused the call, and I did not respell it. This final message is the only copy.
