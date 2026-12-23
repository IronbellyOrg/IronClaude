persona: qa
model_class: opus
model: claude-gw-tier1a
reviewer_model_self_report: Claude (Anthropic), served as claude-gw-tier1a
findings:
  - id: R2-1
    grade: Blocking(Decision)
    claim: Task 18's plan for this run's own raw logs cannot work as written. The run's ledger cites those logs, and Task 6 makes capture --from refuse any cited file, so the logs cannot be converted. The acceptance check uses --range, which reads only commits, and nothing from this run is committed before Task 18 unless --commit-tasks was typed. The check therefore exits 0 even while bulky raw logs are still in the work tree.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 121, line_end: 121, quote: "refusing `cited-evidence` for a path named by a ledger `evidence=` or `notes@` token or by a `file:line` citation in any brief, saved review, advice or notes file of the same owner"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 294, line_end: 294, quote: "so this task also converts each raw log of this package with `superclaude evidence capture --from` before the commit and records the result in `./artifacts/range-check.md`"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 301, line_end: 301, quote: "`superclaude evidence check --range origin/integration...HEAD` over this package's own evidence exits 0 after the conversion"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md, line_start: 168, line_end: 168, quote: "The closing task states that each raw log of this package is converted with `capture --from` before the commit"}
    affected_action: "Task 18 passes its acceptance line while cited raw logs stay in ./artifacts/. If pre-commit is installed, the end commit is then refused by the run's own hook from Task 15, with no repair path, and the PR's CI job from Task 16 flags the same files."
    fix: "Task 18: run `superclaude evidence check --files` over every file in ./artifacts/ (not --range). Convert uncited refusals with capture --from. List each cited refusal in the closing record and stop for the owner before the end commit. Change the acceptance line to match."
  - id: R2-2
    grade: Blocking(Missing)
    claim: Task 1 leaves out one stop condition from the requirements, 'would not refuse the raw fixtures'. Its rule sets each limit just above that kind's largest example that is not raw. The tracked 5,241-line saved prompt review-input-T3-A2.md matches no registry basename, has no pytest lines and no raw extension. Task 1 therefore counts it as an ordinary unknown-kind sample, and the generic limit lands above 5,241 lines. Task 2 requires that same file to be refused under E1, which only the missing stop would catch before Task 2.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 45, line_end: 45, quote: "when a derived limit would refuse a verified legitimate file, when it is not below the median size of the excluded raw files for that kind, or when an output has too few samples"}
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 308, line_end: 308, quote: "Stop and report when a derived limit would refuse a verified legitimate file, would not refuse the raw fixtures, or is not below the median of the excluded raw files where that population exists"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 67, line_end: 67, quote: "A 5,241-line `review-input-T3-A2.md` and a `t3-lc1.md` of 2,000 pytest PASSED lines under a heading are refused"}
      - {path: .dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/review-input-T3-A2.md, line_start: 1, line_end: 2, quote: "start=9406790b0e6e0862ed105c5f6d0d4daf008e1efa tree=cf6356e126680301d4a6c2683945ca6a293a02a2"}
    affected_action: "Task 1 can print a generic limit above 5,241 lines without stopping. Task 2 copies it into the limit table and cannot meet its own acceptance line, or it meets the line only by ignoring Task 1's number."
    fix: "Task 1: add the stop 'a derived limit does not refuse the raw fixtures (the 5,241-line review-input prompt copy, the 2,000-line t3-lc1.md, the 70,000-line PASSED file)'. Also classify `review-input-*.md` and `prompt-*-*.md` copies as saved-prompt or raw-role so they stay out of the unknown-kind sample."
  - id: R2-3
    grade: Blocking(Missing)
    claim: Three capture behaviours stated in the spec and requirements are missing from Tasks 4 to 6. First, the summary must be written to a temp file and then swapped into place (spec write-order step 4, FR-011). Second, --keep-first must copy the existing first lines of --out, the launch-evidence shape (FR-003). Third, an unknown kind must exit 2 (FR-007). Task 6 names only the --keep-first flag, and none of its acceptance lines would fail if any of the three were missing.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md, line_start: 92, line_end: 92, quote: "(4) write the summary to a temp file beside `--out` and `os.replace` it."}
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 240, line_end: 240, quote: "`--keep-first` copies the existing first lines of `--out` (the LC shape) before the header."}
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 121, line_end: 121, quote: "`capture --kind <k> --out <summary.md> --owner <id> [--keep-first <n>] -- <argv...>` runs argv, streams stdout and stderr together to the spool, writes the summary"}
    affected_action: "The executor writes the summary straight into --out, so a crash can leave a partial committed summary. --keep-first is a no-op, which breaks the launch-evidence files Task 10 sends through capture, and an unknown kind is not stopped with exit 2."
    fix: "Task 6: add 'the summary is written to a temp file beside --out and swapped in with os.replace after the spool copy is durable; --keep-first <n> copies the first n existing lines of --out before the header; an unknown --kind exits 2'. Add one test case for each to tests/evidence/test_capture.py."
  - id: R2-4
    grade: Medium
    claim: Task 16 and Task 18 both write ./artifacts/range-check.md, and Task 16 writes it through capture, so it is a summary Task 16 cites. Task 18 then rewrites or appends to the same file, which changes the lines behind Task 16's ledger citation.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 274, line_end: 274, quote: "the exit code is recorded in `./artifacts/range-check.md` through `superclaude evidence capture`"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 294, line_end: 294, quote: "records the result in `./artifacts/range-check.md`, or states there that the pre-commit hook is not installed in this run"}
    affected_action: "Task 18 overwrites a cited summary, so Task 16's evidence citation no longer resolves at the final review."
    fix: "Task 16: write `./artifacts/range-check-pr.md` in both its body and its acceptance line. Task 18 keeps `./artifacts/range-check.md`."
  - id: R2-5
    grade: Medium
    claim: "consumer-unknown. Task 13 skips absent paths but never says how the stage-plan check learns that a blob was moved unchanged in a whole-package move, and no Task 13 test covers such a move. The requirements exempt the to-do to done move from the guard."
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 222, line_end: 222, quote: "A path of `commit_paths` that is absent or a directory is skipped by this check (other rules own it)."}
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 180, line_end: 180, quote: "Exempt: a path the commit deletes, and a blob moved unchanged as part of a whole-package move (the archive helper's `to-do/` to `done/` move)."}
    affected_action: "If the done-move of a package that already holds legacy raw logs is committed through stage-plan, the commit is refused, and those logs are cited, so capture --from cannot repair them."
    fix: "Task 13: state that moved_unchanged is set when a commit path's blob equals the blob of a deleted path in the same commit_paths, and add a whole-package move case to tests/vcs/test_stage_plan_bulky_evidence.py."
  - id: R2-6
    grade: Medium
    claim: The acceptance lines of Tasks 11 and 12 assert that `vcs stage-plan` over the package returns ok, but stage-plan has no evidence check until Task 13. At those tasks the assertion passes whether or not raw output leaked into the package.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 197, line_end: 197, quote: "`capture --from` on that cited summary refuses `cited-evidence`; `vcs stage-plan` over the package returns `ok`."}
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 220, line_end: 220, quote: "Depends on: Task 12"}
    affected_action: "A wrong producer change in Tasks 11 and 12 passes its own acceptance and is caught only by the slice-end suite run after Task 13."
    fix: "Tasks 11 and 12: also assert that `superclaude evidence check --files` over the package exits 0. Task 13: add an acceptance line that the managed-run fixture's stage-plan assertion still passes with the guard active."
  - id: R2-7
    grade: Medium
    claim: Rule E2 refuses a prompt copy longer than 'the template line count plus one line per slot plus the margin'. The module is not allowed to read files, Task 1 measures only the margin, and no task says where the template line count and slot count come from.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 61, line_end: 61, quote: "refused when longer than the template line count plus one line per slot plus the margin"}
    affected_action: "The executor hardcodes a line count of its own choosing. That count drifts when qa.md's template changes, and no test ties it to the template."
    fix: "Task 2: state that the template line count and slot count are constants in the limit table, taken by Task 1 from the reviewer-prompt template in sc-implement-protocol refs/qa.md. Task 12: add a test that recomputes them from qa.md and compares."
  - id: R2-8
    grade: Note
    claim: Task 3 states the CR rule but tests only 'a raw CR byte'. The spec asks both the parser task and the summarizer task to test a CRLF line and a lone CR. Task 5 has both cases.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 82, line_end: 82, quote: "A summary without a final line feed, with a malformed `raw:` hash, with a raw CR byte, or with a range where `a` is greater than `b` is rejected with a named reason."}
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md, line_start: 172, line_end: 172, quote: "the parser and the summarizer tasks state this rule and test a CRLF line and a lone CR"}
    affected_action: "None in behaviour. The parser test does not separate the CRLF case from the lone-CR case."
    fix: "Task 3 acceptance: change 'with a raw CR byte' to 'with a CRLF line or a lone CR byte (one case each)'."
  - id: R2-9
    grade: Note
    claim: "Task 1's acceptance line says the measurement script 'refuses' a 70,000-line file under a prose heading as raw. The script only classifies files, and its raw rule covers this file only if the fixture contains pytest result lines, which the acceptance line does not say."
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 51, line_end: 51, quote: "a 70,000-line file under a prose heading refused as raw"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md, line_start: 43, line_end: 43, quote: "A file is raw-role and excluded when its name ends `.log`, `.jsonl`, `.json`, `.tgz`, `.tar` or `.gz`, starts with `gate-`, matches `t*-lc*`, or holds pytest result lines"}
    affected_action: "A fixture with no PASSED lines would be counted as a normal sample, and the test would fail or be bent to fit."
    fix: "Task 1 acceptance: say 'a 70,000-line file of pytest PASSED lines under a prose heading classified raw-role'."
t1_findings_verdicts:
  - {id: F1, verdict: agree, your_grade: Blocking(Decision), evidence: "Plan line 121: capture --from refuses cited-evidence, and --range checks 'every commit introduced by the range'. Plan line 294: Task 18 converts each raw log. Plan line 301: the acceptance needs exit 0 after the conversion. Spec line 168 asks for the conversion. See R2-1."}
  - {id: F2, verdict: regrade, your_grade: Note, evidence: "Plan line 27 follows spec line 163 ('A slice is its own commit only when the person typed --commit-tasks ... at most 3 tasks per commit'). The clash with requirements line 306 ('Each slice is its own commit') comes from the spec's Revision 1, not from the plan. No release or acceptance check depends on commit granularity, because the PR merges as one unit."}
  - {id: F3, verdict: disagree, your_grade: Note, evidence: "The allow-list refusal test exists: tests/issue_pipeline/test_handoff.py:484-486 asserts 'bad-set-key' for unknown keys, and tests/issue_pipeline/test_handoff_cli.py:212 asserts 'refused:bad-set-key'. The allow-list is in handoff.py:467-472 (SET_KEYS) and is enforced at :598. Task 8's 'next to the existing allow-list test' has a real target."}
  - {id: F4, verdict: agree, your_grade: Note, evidence: "Plan line 121: Task 6 holds capture (two modes), check (four inputs), the lookup and the roster update. It is large but can be done, and its acceptance lines at 126-130 cover each part."}
  - {id: F5, verdict: agree, your_grade: Note, evidence: "Plan line 121 lists --staged, --range, --files and --limits with no rule on combining them and no behaviour for a call with none. Spec line 65 shows '--staged | --range' as alternatives, which implies they are exclusive."}
  - {id: F6, verdict: disagree, your_grade: Blocking(Decision), evidence: "Most fixes from the first review (M-01 to M-21) are present: Task 13 depends on Task 12 (plan line 220); the mirror wording is conditional (lines 267 and 283); the roster test update is in line 121; worktrees.md:17 and test_cli_registration.py:34 exist. But M-20 is not truly fixed (R2-1), and the M-04/M-19 derivation leaves out a stop condition from the requirements, which makes Task 2's acceptance unmeetable (R2-2). The card's 'verified clean' claim does not hold."}
coverage_audit:
  - "Spec line 92, write-order step 4 (summary written to a temp file and swapped in with os.replace), has no matrix row and is missing from the plan (R2-3)."
  - "Spec line 79 and FR-003 (--keep-first copies the LC lines of --out) have no matrix row. Task 6 names only the flag (R2-3)."
  - "Requirements line 308, S0 stop 'would not refuse the raw fixtures', is missing from Task 1 (R2-2)."
  - "Requirements line 180, the whole-package move exemption, is tested only in range and policy mode, not in stage-plan (R2-5)."
  - "Requirements NFR-001 to NFR-008 (for example check --staged under 2 s, summarizers streaming within 64 MiB on a 50 MB log) appear in no task and no matrix row. The spec does not restate them, but spec line 153 says the requirements bind the plan."
  - "Requirements line 313, CI job 'advisory for one week', becomes 'protects a merge only when the repository owner makes it a required check' (plan line 267). The meaning is close and the one-week period is dropped."
  - "Spec line 126 test names tests/evidence/test_policy_table.py and test_guard_range.py are replaced by tests/vcs/test_evidence_policy.py and tests/evidence/test_check.py. The spec marks those names PROPOSED, so this is a Note."
  - "Matrix mis-mappings (word-overlap matches that point at the wrong task): INF-018 (bulky-evidence-cited owner stop) maps to T1 but is delivered by Task 14. INF-050 (record the refusal and stop for the owner) maps to T4 but is Task 16. INF-017 (the check is read-only) maps to T11 but is Task 13. INF-032 (no hooks change) maps to T2 but is a Constraints line."
notes_from_reviewer: "I did not run any command; I only read files. I did not confirm with git that .dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/review-input-T3-A2.md is tracked; R2-2 assumes it is, because .dev/tasks/ is always staged."
