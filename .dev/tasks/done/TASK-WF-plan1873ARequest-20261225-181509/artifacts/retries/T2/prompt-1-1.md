22d87809c8e31d87e2855a3a5d0fe7eea9aff485
Review one task for spec compliance.

Task brief: 
## Task 2: Build the versioned record base and the case-list format

Depends on: Task 1

Create `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py` and `.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py`. Rules come from SPEC.md, section 4 ("Shared formats", the "Case list" row), FR-05 and FR-06, and from ./source.md, "Record formats: the field lists to use" and "Medium findings the new plan must not repeat".

Every record is one JSON object on one line of a JSON Lines file and carries a `format` field. `formats.py` holds one table of known format strings with their required fields, one `FormatError`, and three functions:

- `read_records_raw(path, format)` returns, for each record of the file, the pair of the validated record and the exact text of its line without the line end.
- `read_records(path, format)` returns only the records, by calling `read_records_raw`.
- `write_records(path, format, records)` writes the validated records so that writing the same records twice gives the same bytes.

This task puts the first format into the table; Tasks 3 and 4 add the other four. The rules below are written once in `formats.py` and used by all five formats:

- Reader and writer both refuse a record whose `format` is missing or is not the known string, and both refuse a record with a missing required field at any level, also one whose value may be null (medium finding M9 of the fourth review); the reader names the line number in its error. The writer also refuses a `format` argument that is not in the table.
- The reader splits the file at the newline character only. It never uses a function that also breaks at other characters (Python's `splitlines`), so a text value that holds such a character stays inside its record.
- A field the format does not know is not refused, at any level of a record: at the top level and inside every object the format describes (in this task `defect`, `ruling` and each entry of `places`). The reader keeps it in the record and in the raw line. The writer writes, at each level, known keys in their fixed order and then unknown keys in sorted order.
- Every field described as true or false must be a real JSON true or false when read and when written; a string such as `"false"` or a number in its place is refused.
- Every field described as an integer must be a real integer; a true or false in its place is refused.
- Every field with a listed set of values refuses, on read and on write, a value outside the set.

The case-list format is `ftd-case-list/1`. The first record of the file is a header: `record` = `header`, `seed` (an integer). Every later record is one case with these fields: `id`; `kind` (`planted` or `clean`); `use` (`scored`, `pilot` or `spare-pilot`); `package`; `task`; `start_snapshot`; `end_snapshot`; `changed_lines`; `criteria_removed`; `constraints_removed`; `task_sha256`; `diff_sha256`; `ruling` (an object with `reader`, `made_by`, `date`, `verdict`); optional `note` (the reason for a replaced candidate or for a second case from one package). `changed_lines`, `criteria_removed` and `constraints_removed` are integers (medium finding M8 of the fourth review). A planted case also has `defect`: an object with `kind`, `safety` (true for security or data loss, a real true or false), `original_lines`, `wrong_result` (a non-empty sentence) and `places` (a non-empty list of objects with `file`, `start`, `end`, where `start` and `end` are integers, line numbers in the new file, and `start` is not above `end`).

Acceptance criteria:
- Tests in `tests/test_formats_case_list.py` cover: a record with an unknown version string is refused by the reader; a record with no `format` is refused; the writer refuses a `format` argument that is not in the table; a case record missing a required field is refused by the writer and, when written by hand into a file, by the reader, whose error names the line number; a planted case without `defect` is refused and a clean case with `defect` is refused; a planted case with an empty `places` list is refused and one with an empty `wrong_result` is refused; a `places` entry whose `start` is above its `end` is refused; a planted case whose `defect.safety` is the string `"false"` is refused; a `kind` and a `use` outside their listed values are refused; a header whose `seed` is `true` is refused; a file whose first record is not the header is refused; write, read, write again gives byte-identical files.
- A test writes one line by hand with an extra unknown field at the top level and one inside `defect`, and shows that `read_records_raw` returns that line's exact text, that `read_records` returns the same records without the text, and that both unknown fields are still present after write, read, write.
- A test writes by hand a file in which a case `note` holds the raw character U+2028, not its escaped form, and reads the file back as the same number of records, with the `note` unchanged (medium finding M6 of the fourth review).
- The failing run is saved as `./artifacts/t2-red.txt` and the passing run as `./artifacts/t2-green.txt`.
- `formats.py` opens files only inside `read_records_raw` and `write_records`; its validation functions take and return plain data.

AC ids: the acceptance criteria above are T2.AC1 to T2.AC5, in the order written.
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

Start sha: 22d87809c8e31d87e2855a3a5d0fe7eea9aff485
Diff against the start snapshot: saved in full at /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t2-review-diff-1-1.txt (403 lines; the start tree against the reviewed tree, new files with their full contents). Read that file completely before you mark anything. The touched files, which you may also Read at their current state (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1671):
- .dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py
- .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py
- .dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t2-red.txt
- .dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t2-green.txt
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
