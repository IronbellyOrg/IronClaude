29721c72c9cfecffb70dd28c13c797bf3a33976b
Review one task for spec compliance.

Task brief: ## Task 4: Describe the warning and the rebuild in the developer guide

Depends on: Task 2
Depends on: Task 3

Covers: REQ-1713004

In `docs/developer-guide/test-suite-and-ci.md`, correct the `timings --from` bullet under "The command line tool" and add a short subsection about the timing record next to it. State:

- what the Test Summary job now reports: every test file that ran without a timing entry with its seconds, and a warning above 60 seconds that does not fail the run; a `--baseline` run reports nothing;
- when to rebuild: when that warning appears, or when a change makes a recorded file much faster or slower; the existing freeze during a matched measurement still applies;
- from how many runs: at least three full runs of one commit, median per test. Separate runs are needed, because a re-run of one run replaces its artifacts. A push run plus two manual starts of the `Tests` workflow is one way;
- the commands: download each run with `gh run download <run-id> --repo IronbellyOrg/IronClaude --pattern 'ci-record-*' --dir <folder>/<run-id>`, then run `uv run python scripts/ci_selection.py timings --from <folder>/<run-1> <folder>/<run-2> <folder>/<run-3> --source-run "<the run ids>"` and commit the new `tests/ci_support/timings.json`.

Acceptance criteria:
- The guide states when the record is rebuilt and that it takes at least three runs with the median per test.
- Every option and behaviour the guide names matches `scripts/ci_selection.py` after Tasks 2 and 3.
- No other section of the guide changes, except a sentence in the aggregation section if it helps the reader find the report.

AC ids: the bullets under 'Acceptance criteria:' are T4.AC1, T4.AC2, ... in order.
Global constraints: ## Constraints

- The new report is advice only. It never adds to the list of problems of a check and never changes an exit code. Every existing failure of the summary check stays as it is.
- Change only `scripts/ci_selection.py`, `tests/ci_support/test_selection_check.py`, `tests/ci_support/test_selection_partition.py` and `docs/developer-guide/test-suite-and-ci.md`. In the script, touch only the timing-record code and the summary phase of `check`. Do not touch `check_compare` (another change edits it at the same time) or any file under `.github/`.
- Do not rewrite `tests/ci_support/timings.json`.
- Spreading long test cases of one file over several processes (the optional item of the source) is out of scope.
- Use `uv run` for every Python command. Add no dependency.
Start sha: 29721c72c9cfecffb70dd28c13c797bf3a33976b
Diff against the start snapshot: (repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1713)
diff --git a/docs/developer-guide/test-suite-and-ci.md b/docs/developer-guide/test-suite-and-ci.md
index 4283a81a7..3b877a37d 100644
--- a/docs/developer-guide/test-suite-and-ci.md
+++ b/docs/developer-guide/test-suite-and-ci.md
@@ -88,13 +88,28 @@ The planner `plan` ("Plan the shards") checks the plan and runs `partition`; it
 - `scripts/ci_selection.py check --phase plan|job|summary|compare` is the completeness check. `plan` needs every test file in exactly one lane, `job` compares one lane's record with its planned files, its marker expression and the ledger, `summary` needs a current record of every lane of the run, and `compare` lists every difference between a candidate and a baseline, comparing the lanes of one group as one entry (the baseline's folder `ci-record-<group>`, the one-lane record of the unchanged workflow, against the merged shard records); `--expected FILE` names the files or ids (one per line, an optional reason after a tab) whose one-sided difference is accepted and printed as a note, and a changed outcome is never accepted. `--baseline` (job and summary) records the run and does not evaluate it.
 - `scripts/ci_selection.py ledger --validate` checks the ledger, and `ledger --markdown` prints it as a table for a pull request.
 - `scripts/ci_selection.py partition [--shards K] [--index i]` assigns whole files to shards from the timing record, through the one function `shard_bins`. With no option it reads `shards` from `tests/ci_support/lanes.yaml`; an explicit `--shards` still overrides it and never goes through the table. The planner and the shard jobs call it with no option.
-- `scripts/ci_selection.py timings --from DIR` regenerates the timing record `tests/ci_support/timings.json` from the `timing-*.json` files of a run; it is the one regeneration command, and the record stays frozen from the first matched baseline run to the last final run.
+- `scripts/ci_selection.py timings --from DIR` regenerates the timing record `tests/ci_support/timings.json` from the `timing-*.json` files of one or more runs, one folder per run (`--from` takes several folders and can be repeated); it is the one regeneration command, and the record stays frozen from the first matched baseline run to the last final run. See "The timing record" below.
 - `scripts/ci_selection.py lane --name NAME` prints the pytest words of one lane; for a shard lane it prints the sorted files of that shard and an `--ignore` for the serial-only file.
 - `scripts/ci_selection.py trials [--verify]` checks the saved trial manifests: every manifest is there, none overlaps another, and with `--verify` every listed id still collects.
 - `scripts/ci_selection.py report --baseline FILE... --candidate FILE...` reads saved `gh run view <id> --json jobs` files and prints, for each reading, the ratio against one fifth of the baseline median, the time until all required results, the bounding job and a verdict.
 
 Locally: `make ci-check` runs the inventory, `ledger --validate` and the plan phase of `check`; `make ci-lane LANE=<name>` runs one lane (`ARGS="--collect-only -q"` adds pytest arguments), so `make ci-lane LANE=shard-<i>` runs one shard locally.
 
+### The timing record
+
+`partition` splits the test files into shards by the seconds in `tests/ci_support/timings.json`. A file without an entry counts as the mean of the recorded files, so a slow new file can make one shard much longer than the others.
+
+The "Test Summary" job (`check --phase summary`) names every test file that ran and has no entry, with its measured seconds, in the job log and on the run's summary page. A file over 60 seconds also gets a GitHub warning. The report is advice only: it never fails the run. A `--baseline` run reports nothing.
+
+Rebuild the record when that warning appears, or when a change makes a recorded file much faster or slower. The freeze named in the `timings` bullet above still applies.
+
+Build it from at least three full runs of one commit. For each test, `timings` takes the median of its seconds over the runs that have it, and a file's seconds are the sum of those medians. The runs must be separate, because a re-run of one run replaces its artifacts; a push run plus two manual starts of the `Tests` workflow is one way. Download each run into its own folder, then build the record and commit the new file:
+
+```bash
+gh run download <run-id> --repo IronbellyOrg/IronClaude --pattern 'ci-record-*' --dir <folder>/<run-id>   # once per run
+uv run python scripts/ci_selection.py timings --from <folder>/<run-1> <folder>/<run-2> <folder>/<run-3> --source-run "<the run ids>"
+```
+
 ### The ledger
 
 `tests/ci_support/ledger.yaml` lists every test that is dropped, merged, moved, reduced or kept on purpose, so that a test that disappears from a lane is always explained. The five actions are `drop`, `merge`, `move`, `reduce` and `keep`. A row other than `keep` needs the protection lost, why the return on investment is too low, what still covers it, how to revert it, an approver, and the time saved (measured worker seconds and run links). The file starts with one `keep` row for every id that the big job and a swarm lane both collect today; the coordinator approved them on 2026-12-23 (approver `COORD-IronClaude, 2026-12-23`). It also holds 23 `drop` rows for the test ids that pull requests 1653 and 1688 removed or changed, which the owner approved on 2026-12-23. On a `drop`, `merge`, `move` or `reduce` row the approver must read `owner: <name>, <date>`, and `ledger --validate` refuses anything else. That guards against mistakes only: the tool cannot tell who typed the text.

Dependents outside the touched files (grep floor): tests/docs/test_test_suite_and_ci_page.py reads this page (run it); no code symbol changes.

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
