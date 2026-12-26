54f72c2ba7676049c15eec225e73bf5a0a6a6053
Review one task for spec compliance.

Task brief: 
## Task 5: Write README.md and record the size and the checks of the whole change

Depends on: Task 4

Create `.dev/eval-workspaces/exp-find-then-disprove/README.md`, at most 15 lines. It says: what the folder is (the experiment of issue 1671 and its sub-issue 1873); that SPEC.md wins over DESIGN.md; how to run the tests (`uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`); that this first change request adds `ftd/formats.py` for the five record formats; that the diff reader, the case checker and the case draw come in later change requests; and that `private/` is never tracked. The README names no model and mentions no rename.

Then record the state of the whole change under `./artifacts/`, after every other task is complete. The size and scope records measure every file whatever its state (./source.md, M2), so that a file that was already staged or committed is counted and checked like any other.

Acceptance criteria:
- `README.md` exists, has at most 15 lines and holds each of the six statements above.
- `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q` passes in full (saved as `./artifacts/t5-all-tests.txt`).
- `./artifacts/t5-no-network.txt` holds the output of a search of `ftd/` and `tests/` for import statements of `socket`, `urllib`, `requests`, `http` and `subprocess` (a line that starts, after optional spaces, with `import` or `from` followed by one of these names), and it is empty. The bare words in a comment do not count.
- `./artifacts/t5-no-model-name.txt` holds the output of a case-insensitive search of `ftd/` and `tests/` for the words `haiku`, `sonnet`, `opus`, `fable`, `glm`, `gpt`, `grok`, `qwen` and `muse`, and it is empty.
- `./artifacts/t5-size.txt` lists every file of the folder exactly once, whether it is committed, staged, changed or untracked, with ignored files left out (the paths that `git ls-files --cached --others --exclude-standard` reports for the folder, so that `__pycache__` and `.pytest_cache` are left out), each with its line count, then the total and the subtotal of code and tests beside the estimate of about 690. The total is under 1,500; if it is not, the task is not complete and the executor stops and reports to the coordinator. The file ends with the sentence that the count is taken again from the commit with `git diff --numstat origin/integration...HEAD` without `.dev/tasks` when the change is submitted, and that the pull request text gives the counted lines and the task-record lines apart.
- `./artifacts/t5-scope.txt` holds three listings and their result. The paths that differ between the starting commit id saved in `./artifacts/t1-start.txt` and HEAD (`git diff --name-only <that id> HEAD`); the staged paths (`git diff --name-only --cached`); the changed tracked paths (`git diff --name-only`). Every path of the three listings is under the folder or under `.dev/tasks/`. The file also holds the present untracked-file remainder, taken and filtered exactly as in Task 1, and it equals the remainder saved in `./artifacts/t1-start.txt`. If a path lies elsewhere or the remainders differ, the task is not complete.
- `make test`, `make lint` and `make verify-sync` are each run once after every other criterion of this plan is met, and `./artifacts/t5-repo-checks.txt` holds for each the command, the exit code and at most its last 10 lines of output, never the full log. All three exit codes are 0. If one fails, the task is not complete: when the failing test or file is one this change did not touch, the executor records the failing names in the same file, stops and reports to the coordinator, and never records the check as passing.

AC ids: the acceptance criteria above are T5.AC1 to T5.AC7, in the order written.
The plan file is /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/TASK-WF-plan1873ARequest-20261225-181509.md; `./source.md` and `./artifacts/` in the task text are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/.

Global constraints: 
## Constraints

- Scope is the first of three change requests for sub-issue 1873 (./source.md, "Scope change"): the specification files and the five record formats. The diff reader, the case checker, its command, the candidate list, the seeded draw and the trimming rule are not built here. This plan creates no `ftd/difflines.py` and no `tests/test_difflines.py`. No extra abstraction is added to make the pieces independent: the later pieces import from this one.
- Where ./source.md's last section ("Regeneration after the third review") differs from the text before it, the last section wins.
- Every delivery file is under `.dev/eval-workspaces/exp-find-then-disprove/` (below: "the folder"). Nothing under `src/`, `tests/`, `.claude/`, `docs/` or any installed command, skill, agent or hook is changed.
- Size (./source.md, "How the 1,500-line limit is counted" and "Scope change"): code, tests, data and documents count; the task records under `.dev/tasks/` do not. Estimate per file, an estimate and not a cap: SPEC.md 481 and DESIGN.md 167 (both measured); README.md 15; `ftd/__init__.py` and `tests/conftest.py` 6 together; `ftd/formats.py` 240; `tests/test_scaffold.py` 20; `tests/test_formats_case_list.py` 130; `tests/test_formats_rows.py` 210; `tests/test_formats_labels_checks.py` 80. Code and tests about 690, total about 1,350. Task 5 measures the real count. If the measured count passes 1,500, the executor stops and reports to the coordinator before anything is submitted.
- Tests that share one shape are written as one table-driven test (pytest `parametrize`), to keep the count down.
- Test-first: in every task the tests are written first and seen to fail, and the failing run is saved under `./artifacts/` before the code that makes them pass is written. A saved test run holds the command, the exit code and at most the last 15 lines of output.
- Tests make no model call and no network connection, read no version-control data and start no process. They run with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`; the default test run does not collect this folder (`pyproject.toml:103`).
- No model name is written into any file under the folder's `ftd/` and `tests/` directories. SPEC.md and DESIGN.md are byte copies of documents that name models, and are exempt.
- Files are opened only by `formats.read_records_raw` (which `formats.read_records` calls), `formats.write_records` and the tests. Every validation function takes data and returns data.
- Python runs through `uv` only. No new dependency: this piece uses the standard library only and imports no existing project module.
- No sentence in any delivered file says that sub-issue 1874 builds on a file of this plan; the design gives that sub-issue its own `ftd/numbered_diff.py`.
- Carried to the second change request (diff reader, case checker and command); the same items are listed in `./artifacts/carried-repairs.md`, which exists beside this plan. The diff reader: the file `ftd/difflines.py` with the rules and tests of ./source.md, section "The diff reader", and the README sentence that it is a new file and not a rename of the design's `ftd/numbered_diff.py`. Findings of the third review about the reader: the input is a standard Git diff with `a/` and `b/` prefixes, the key is the new-side path without `b/`, and a new-side path in any other form is defined, with a test (M3); text after the closing `@@` of a hunk header is accepted, with a test (M4); a hunk that is cut short is refused, with a test (M10); a test that an added line starting with two plus signs is read as content (M8, reader part); diff lines are split at the newline character only (M12, reader part); the test wording "the diff's only change" means the first file's only change (M15); an empty case-list file, blank lines and a key written twice in one line are decided when the second plan is written (M14).
- Carried to the second, from the earlier reviews: the case layout of the design (`cases/case-list.jsonl`, `cases/pilot/<id>/`, `cases/scored/<id>/`); the 130-line and the 24 KB limit each with their own refusal code and failing-first test; the documented command run once as documented with its output saved, and how it finds the `ftd` package; the refusal of a case whose text matches the existing secret patterns, with the test value built at run time.
- Carried to the second, blocking findings of the second review: the secret check covers every stored line of the case list including the header, `task.md` and `change.diff` both as stored and with each line's first character removed, and a case folder holding any other file is refused, with four failing-first tests that assert on codes only and no refusal sentence quoting matched text (finding M1 of that review, Safety); exactly five security or data-loss defects among the scored planted cases, with a six-defect test and a code and sentence that do not say "too few" (M2 of that review, Decision); the empty-diff refusal fires only when nothing is added and nothing is deleted, a deletion-only clean case and a whole-file deletion pass, a diff with no hunk is refused, and a planted case still needs an added line in its places (M3 of that review, parts 3 to 5, Decision).
- Carried to the second, medium findings of the second review and earlier limits: case names checked against `use` (M5); a case folder that lacks one of its two files (M8); all refusals against the design's "first refusal" (M9); a command test with `--full` (M10); size limits measured on the stored line (M12); how `tests/sample.py` finds the package (M14); the negative tests for a wrong pilot mix and a scored count other than 30; the refusal of a list that holds only its header.
- Carried to the third (candidate list, seeded draw, trimming rule): the two failing-first tests about the draw and about a criterion that cites a file under `artifacts/`; the check that the same seed gives byte-identical output; and the question for the selection rule, raised with the coordinator when that plan is written: a clean case with no added line can be blocked by the two-step review only through a protected finding (specification lines 160 and 164).

Start sha: 54f72c2ba7676049c15eec225e73bf5a0a6a6053
Diff against the start snapshot: saved in full at /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t5-review-diff-1-1.txt (151 lines; the start tree against the reviewed tree, new files with their full contents). Read that file completely before you mark anything. The touched files, which you may also Read at their current state (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1671):
- .dev/eval-workspaces/exp-find-then-disprove/README.md
- .dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t5-all-tests.txt
- .dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t5-no-network.txt
- .dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t5-no-model-name.txt
- .dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t5-size.txt
- .dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t5-scope.txt
- .dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t5-repo-checks.txt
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
