persona: qa
model_class: opus

# Plan review card: reviewer 2 (qa: coverage and acceptance)

**Verdict: FAIL**, with one blocking finding. I read the plan, its source and the live code and tests in `/home/coder/workspaces/worktrees/IronClaude/issue-1700`. I ran nothing.

Plan lines below refer to `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-191500/TASK-WF-issueSummary-20261224-191500.md`.

| id | Severity | Grade | Claim | Evidence | Fix |
|---|---|---|---|---|---|
| F1 | HIGH | **Blocking (Decision)**. Affected action: Task 3's rule for settling a background `ask`, which Task 4 reuses for a resumed one. | Any Bash command that names the output file counts as the ask's late result, and any text that is not an error, timeout or receipt counts as the answer. A partial read of a receipt therefore closes an unanswered question. Example: the finished job's file holds `Question msg_1 sent.` and then `Next: End your turn; Orca wakes you with the answer.` Running `tail -n 2` on it returns only the second line plus the exit trailer, which matches neither pattern. `ls -l`, `wc -c`, or a `Read` that starts at line 2 does the same. The source forbids treating receipts as answers. The planned "only a receipt stays listed" test would still pass if it reads the whole file. | Plan lines 60, 64, 71 and 83. `src/superclaude/cli/sweep/asks.py:272-275` and `:358-362` (the two patterns). `tests/sweep/test_asks.py:462` (the two-line receipt). `.dev/tasks/done/TASK-WF-fixC4C5Brief-20261223-070222/source.md:9`: Orca's ask "now returns at once" with a receipt, and the worker also ran it in the background. That such a job is marked `completed` is my inference. `source.md:31` and plan line 22 state the rule this breaks. | For an `ask` or a resume, accept late text only from a whole-file read (`Read` with no offset or limit, or a plain `cat <path>`), or from JSON with a non-empty `result.answer`. Anything else leaves the question open. Add tests for `tail -n 2`, `ls -l` and an offset `Read` of a completed receipt-only file: the ask stays listed. |
| F2 | MEDIUM | Medium: | The rule for a late `check` reply depends on when the job's completion notice arrived. The plan does not say what happens when the file is read before any notice, or when no notice is in the records. One implementer could let nothing answer, another could use the asks waiting at read time. No criterion separates the two. | Plan lines 62 and 69-71. | State the rule for a missing notice (safest: it answers nothing until a notice is seen) and add one test. |
| F3 | MEDIUM | Medium: | The goal says a notice "never" turns one question into two, but the opposite order still does. If the file is written first, then announced by a Bash ask, and then a notice arrives, `_file_asks` still treats the notice as a person's reply and drops the file ask. The same question then returns under the Bash ask's id, and the ledger writes one row per id. The constraints freeze only marker and selection asks and do not mention file asks. | Plan lines 15, 20 and 29. `src/superclaude/cli/sweep/asks.py:610-613`. `src/superclaude/cli/asks/decision_ingest.py:399-407`. | Use the new predicate in `_file_asks` too, with a test for this order. Otherwise narrow the goal and list this as a known limit. |
| F4 | MEDIUM | Medium: | Task 2 fixes the split only when the Bash ask and its printed copy fall in the same read. If the reader runs between them, two `asked` events are still written. The code already documents this limit, and it does not depend on the notice, but the plan's goal hides it. The source text about later reads is also missing from the coverage matrix. | `src/superclaude/cli/asks/decision_ingest.py:816-817`. `_repeats_pending` compares only marker with marker (`:907`, `:915-916`). `source.md:45`. Plan lines 15 and 50. | Name the limit in the constraints and add a matrix row for `source.md:45`. |
| F5 | MEDIUM | Medium: | "A JSON result answers when `result.answer` is a non-empty string" does not say that JSON means an object. A plain answer of `1` (an option number) or `true` parses as JSON and has no `result.answer`. A direct implementation would crash or leave the question open. Today an ask's own result of `1` settles it. | Plan line 83. `src/superclaude/cli/sweep/asks.py:455-458` (today's rule). | Say "a JSON object with a `result` object", with everything else judged as plain text. Add a test with the answer `1`. |
| F6 | LOW | Medium: | The source says this work needs coordination with issue 1685 (the work that lets Decide answer workers) before either is merged, and a check of combined behaviour afterwards. The plan only says not to touch the Decide code. The matrix has no row for this. | `source.md:13` and `:46`. Plan line 19. | Add an `## After merge` item, or a constraint naming who runs the combined check and when. |

## What I checked and found sound

- **Coverage matrix:** both numbered requirements and all seven inferred rows have a real home in a task or constraint. The missing spans are those in F4 and F6.
- **Task 1:** the before-test fails on today's code, because the notice raises the exchange count at `asks.py:692`. The random reference-loop scenes contain no task notices, so that test can pass unchanged.
- **Task 2:** the before-test gives two events today and one after the change. Dropping the notice from the piece is necessary, for the reason the plan gives. The pending-marker criterion can be met.
- **Task 3 and Task 4 before-tests:** each main case fails today, because neither a file read nor a resume is tracked in `_bash_answers`.
- **Callers:** `probes.py:1110` is the only production caller of `detect_asks` outside `asks.py` and `decision_ingest.py`. `_settled_by` picks up Tasks 3 and 4 without an edit.

## Not verified

- Whether a background `ask --wait` prints its receipt above the answer in the same file. If it does, the "matches neither `_SENT`" rule would keep an answered question open.
- Whether a reply already returned by `ask --resume` can appear again in a later `check`. If it can, it could settle a different open question.

Self-reported confidence: 0.82

Skipped: no tests were run and no real transcripts were opened. The main risk is F1, which can silently hide a real unanswered question.

calibrated_confidence: 0.80
calibrator_model_class: sonnet
