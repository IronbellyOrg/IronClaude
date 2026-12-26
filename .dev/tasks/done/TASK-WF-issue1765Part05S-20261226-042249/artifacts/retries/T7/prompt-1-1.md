7ab9ab6c4c813646c99ff8e655b9e9ff977ab1b3
Review one task for spec compliance.

Task brief: 
## Task 7: Write the pull request notes, and check the ledger and the long records

Depends on: Task 6

Write `./artifacts/pr-notes.md` and `./artifacts/raw-records.md`. Source: Reference 1 "Risks"; rules R4 and R6; Reference 3, the coordinator's orders.

`./artifacts/pr-notes.md` holds:

- The notice for callers: exit 3 is new; a caller that treats every non-zero code as failure now stops on a partial run; the two known callers (the bare-review skill and the wizard's code list) are corrected in this change; `scripts/run_swarm_real_e2e.sh` never sees the exit code of `swarm run` (it only runs pytest on `tests/swarm/test_e2e_real_proxy.py`); a partial run would break the exit-0 assertions at lines 338, 369 and 386 of that test file (follow-up, review finding F5: these tests spend real tokens, were not run and are not changed).
- Every existing test changed under rule R4, by file and test name, with the reason (the 38 measured tests of Reference 3 and any other the suite showed).
- What is left as it is, on purpose: `swarm status` keeps its own rule; the background launcher exits 0 for "launched"; the branch with no result exits 0 and is not reachable for an accepted run; on resume the times describe the resumed attempt only; a failed start now prints the `status=` line after its own message.
- The follow-up list: each passage under `docs/swarm` outside the listed lines that the change makes wrong, found with `grep -n -i -E 'exit' docs/swarm/*.md` and read one by one; and the result of the README check of Task 6.
- The index of the failing and passing evidence files of Tasks 1 to 5.

The ledger check: list the test modules this work changed (`git diff --name-only -- tests/swarm`) and, for each, whether it carries the `imm` or `inv` marker (`grep -n -E 'pytestmark|pytest\.mark\.(imm|inv)'`). If a new test id sits in a marked module, add one keep row per id to `tests/ci_support/ledger.yaml` in the form of the existing rows (approver `COORD-IronClaude, 2026-12-26`) and raise the counts in `tests/ci_support/test_selection_check.py` line 1697. Run `make ci-check` either way.

`./artifacts/raw-records.md` lists every generated record of this work with more than 1000 lines, with its path and sha256, or says that there is none.

Acceptance criteria:
- [T7.AC1] `./artifacts/pr-notes.md` holds the five parts above, and each changed existing test is named with its reason.
- [T7.AC2] `make ci-check` passes, and `./artifacts/pr-notes.md` states whether any new test id is collected by two lanes and, if so, names the keep rows added.
- [T7.AC3] `./artifacts/raw-records.md` exists, and no file it lists is staged.

Global constraints: 
## Constraints

- Scope is deliverable D5 of the source only (findings C-0466, C-0467). No change for any other deliverable, no new command option, no new field in the job record or the result file. `swarm status` keeps its own exit rule (`src/superclaude/cli/swarm/commands.py` lines 3513 to 3514). The background launcher keeps exit 0 for "launched" (line 1544), and the interrupted exit 130 (line 2443) is not touched.
- Line numbers in this plan were read at commit `8188dc558`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only; Reference 3 holds the current ones.
- The exit codes and the two skill texts land in the same commit and the same pull request (source: "never separated").
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, or a patched `dispatch_wave1` (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-issue1765Part05S-20261226-031152 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing cases (review finding F6). Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares.
- Only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `make lint`, `make sync-dev` and `make verify-sync` (a skill file changes) and the full test run are the executor's gate before the single commit (rule R3). Only the `src/` side of a skill is staged; nothing under `.claude/` is staged.
- An existing test that pins exit 0 for a run that did not succeed is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4). Reference 3 of the source lists the 38 measured tests; a fake dispatch that returns no workers is changed to return successful workers, and its assertion is not weakened.
- Old job records (rule R5): nothing is added to `manifest.json`; `contract_version` stays `"1.0"`; resume never rewrites the job record.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6): under `docs/swarm` only the passages the source lists are corrected, each at its current line number and only when the code change makes it wrong (Task 6). A passage outside that list is never edited; Task 7 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` (approver `COORD-IronClaude, 2026-12-26`) and the raised counts in `tests/ci_support/test_selection_check.py` line 1697, in the same commit. This plan adds no test to such a module (Task 7 checks it).
- A generated record of more than 1000 lines is not committed; Task 7 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. The pull request text says "Refs #1765 (part 05)" and uses no closing word.

Start sha: 7ab9ab6c4c813646c99ff8e655b9e9ff977ab1b3
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md
deleted file mode 100644
index b28c0bd58..000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md
+++ /dev/null
@@ -1,31 +0,0 @@
-# Notes for the pull request: issue 1765, part 05
-
-`swarm run` reports failed and partial runs in its exit code and records real times.
-
-## 1. Notice for callers
-
-<!-- TODO: written by Task 7 -->
-
-## 2. Existing tests changed (rule R4)
-
-<!-- TODO: written by Task 7 -->
-
-## 3. Left as it is, on purpose
-
-<!-- TODO: written by Task 7 -->
-
-## 4. Follow-up list (documents)
-
-### Result of the README check (Task 6)
-
-`docs/swarm/README.md` lines 126 to 137 were read against the new behaviour on 2026-12-26. No sentence there is wrong after the change, so the file is not edited:
-
-- "A marker means completion, not that every worker succeeded." Still true: `done.json` is written for `success`, `partial` and `failed` alike; only the exit code now differs.
-- "A missing proxy env contract fails the run at transport construction with a clear `missing: …` diagnostic and exit `1`; a new run then leaves `manifest.json`, a `return-contract.yaml` with `status: failed`, the final state ... and, unless switched off, `done.json`". Still true: the exit code stays 1. The run now also prints the line `swarm run: status=failed succeeded=0/<N>; see <path>` after its own message; the sentence does not say otherwise.
-- No sentence in the passage states an exit code for a partial run or says that a finished run exits 0.
-
-<!-- TODO: the other passages are listed by Task 7 -->
-
-## 5. Evidence files
-
-<!-- TODO: written by Task 7 -->

New file .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/raw-records.md (12 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/raw-records.md):
# Generated records of more than 1000 lines: issue 1765, part 05

Checked on 2026-12-26 over the plan package, the two archived plan packages of this part, the three review folders of this part under `.dev/reflect/` and the captured test logs under `.dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/`.

Two records have more than 1000 lines. Both stay out of the commit (the whole `.dev/reflect/` folder of this part is left untracked and unstaged):

| Path | Lines | sha256 |
|---|---|---|
| `.dev/reflect/pre-TASK-WF-issue1765Part05S-20261226032525/reviewer-briefs/reviewer-1.md` | 1766 | `ba1ecf64a158bde28c2f07d8bee6cf146ab60d62aa856d33213d573c98de2404` |
| `.dev/reflect/pre-TASK-WF-issue1765Part05S-20261226032525/reviewer-briefs/reviewer-2.md` | 1257 | `4f2a4239eac061f330427b939150f6bf568301baedf81cd617f51bd026a2c023` |

No file in the plan package or in the two archived packages has more than 1000 lines (the longest is `artifacts/old-plan.md` with 203 lines). The longest captured test log has 190 lines; the folder `.dev/evidence/` is ignored by git.

New file .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/t7-ci-check.md (15 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/t7-ci-check.md):
argv: make ci-check
exit code: 0
result: pass
complete: yes
summary: kind=command kept=8 of=8 truncated=no
raw: .dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/t7-ci-check-20261226T053318Z-d60b24b2.log sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75 bytes=396 lines=8 redactions=0
@@ raw 1-8 sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75
Checking the CI test selection...
uv run python scripts/ci_selection.py inventory > /dev/null
warning: exclusion path tests/sprint/test_property_based.py does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
uv run python scripts/ci_selection.py ledger --validate
ledger ok: 242 row(s)
uv run python scripts/ci_selection.py check --phase plan
check plan: ok
elapsed: 0.22 s

Codegraph context
index_state: fresh
checked_at: 2026-12-26T04:32:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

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
