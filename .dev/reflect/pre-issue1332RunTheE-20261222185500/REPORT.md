review: 1 of 4

# Reflect report (UC-1, pre-execution, Tier 1 grounding plus two independent read-only reviewers)

- spec: .dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-184712/source.md
- tasklist: .dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-184712/TASK-WF-issue1332RunTheE-20261222-184712.md
- coverage: parsed 1 requirement, inferred 6 rows, union coverage 7 of 7 mapped; coverage_degraded parsed-sparse
- status: partial (Tier 2 adversarial merge, panel manifest and blind calibration were not run; the two reviewer cards were merged by the orchestrator, see Limits)

## Coverage matrix

| id | source | requirement (verbatim quote) | spec cite | task(s) |
|---|---|---|---|---|
| REQ-1332001 | parsed | "One paid rerun of the relay suite at the repo default caps on current integration shows C1, C2, C4, C5 and C6 passing" | source.md:64 | Task 2, Task 3, Task 4 |
| INF-001 | inferred | "Run the existing paid relay suite once on current integration, at its default limits" | source.md:34 | Task 1, Task 2 |
| INF-002 | inferred | "save results showing whether marker delivery and settlement (C1), selection delivery (C2), dispatched-worker delivery (C4), delivery while the coordinator is busy (C5)" | source.md:34 | Task 4 |
| INF-003 | inferred | "Preserve the existing received-message-plus-ledger pass rule" | source.md:34 | Constraints, Task 4 |
| INF-004 | inferred | "Also run the free tests, without presenting their skipped paid cases as live proof." | source.md:34 | Task 3, Task 4 |
| INF-005 | inferred | "retain the evidence, report the exact failures and skips, and stop rather than fixing source or weakening the harness" | source.md:34 | Constraints, Task 2, Task 4 |
| INF-006 | inferred | "the suite docstring states it proves delivery, not the model's own behaviour" | source.md:64 | Task 4 |

## Findings (merged from reviewer A, reviewer B and the orchestrator's own reads; every cited line was re-Read)

Blocking (Decision) N-01, Task 2 command and Constraints: the command removes five limit variables but `Suite.check_budget` also starts from `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` (tests/paid/harness.py:812-815), which `limit()` does not read (tests/paid/budget.py:52-70). A leftover value lowers the headroom, so the single paid run is no longer a default-cap run. Correcting it adds both names to the removed variables and to Task 1's record.

Blocking (Safety) N-02, Task 2 and Constraints: `IRONCLAUDE_PAID_EVIDENCE` points inside the package, and `Suite.save` copies every session transcript and screen into that folder (tests/paid/harness.py:841-856); the package folder is always staged. The plan's own secrets rule is checked only on `results.md` (Task 4). Correcting it adds a scan of every file under the evidence folder before staging, with a matching acceptance criterion, or keeps the raw transcripts outside the package.

Blocking (Decision) N-03, Task 4 acceptance criteria: "the two witnesses read from its `<case>.json` (message count and `mailbox_seconds`, ledger row delivered)" cannot be met: `delivered_within_limit` saves only `mailbox_seconds`, `relay_message_ids`, `delivery_seconds` and `limit_seconds` (tests/paid/test_terminal_asks_real.py:137-159); the ledger row is read only in the assertion at lines 165-169, the ledger file sits in a pytest temp folder (line 117), C0 and C3 never call it, C6 nests its witnesses per ask id (line 685). Correcting it makes the ledger witness "the case passed its own assertion at lines 165-169" and names the keys per case.

Blocking (Decision) N-04, Task 1 and Task 2: the "current integration" check is only two commit ids plus `git status --short -- src tests`. The overlay copies the diff from the merge-base with `origin/integration` (tests/paid/overlay.py:39-44), so a checkout behind `origin/integration` overlays nothing and runs old code against a newer scratch worktree, and Task 1 can still say `ready`. Correcting it requires `git merge-base --is-ancestor origin/integration HEAD` or an empty `git diff --stat origin/integration -- src tests`, recorded in Task 1 and re-checked at run time in the log.

Blocking (Decision) N-05, Task 2 acceptance and Task 4 vocabulary: Task 2 requires a `C<n>.json` for every started case and blocks when evidence is missing, yet a setup failure (for example Orca missing) makes the module fixture error (tests/paid/test_terminal_asks_real.py:66-78) before any case file or `overlay-hashes.json` (tests/paid/harness.py:376-406) is written, and Task 4 only knows passed, failed or skipped. Correcting it lets a finished run with all cases in error pass Task 2 and be recorded in Task 4 as `error`.

Blocking (Missing) N-06, Constraints and Task 4: REQ-1332001 and the estimate row p1 ("if needed, state that it proves message delivery rather than the model's own behaviour") ask for the docstring statement. Lines 3 to 8 of tests/paid/test_terminal_asks_real.py say delivery to the mailbox, "not that a person saw it"; the "not that a model repeats it" wording is only the comment at tests/paid/harness.py:112-115. The plan forbids every test-file edit and lets the task end with the criterion unmet. Correcting it adds one conditional, docstring-only edit that leaves the pass rule untouched, or records the clause as an owner decision outside this run.

Medium N-07, Task 2: the command has no redirect, so the log with `exit status: <n>` does not come from it; `relay-messages.txt` is opened in append mode (tests/paid/harness.py:739) and `<case>.json` is overwritten, so a second run into a non-empty folder mixes results, and "started once" cannot be checked on disk. Correcting it puts a redirect and the status line into the command and requires an empty evidence folder at start.

Medium N-08, Task 1: host prerequisites leave out the launcher of the sessions (tests/paid/harness.py:123 and 415 call `orca-ide`); a missing launcher would use up the single paid run. Correcting it adds `orca-ide` to the `command -v` line.

Medium N-09, Task 4: C6's witnesses are nested under each ask id and a skipped case writes no file (tests/paid/test_terminal_asks_real.py:84-85 raises before the saving `finally`). Correcting it says "per ask id" for C6 and "no file" for skipped rows.

Notes: N-10 the canary test is skipped in the free run (tests/paid/test_gate_canary.py:16), so Task 3's "files exercised" is imprecise; N-11 the harness also writes `.dev/sweeps/paid-run-default` and `paid-run-run` (tests/paid/harness.py:783-787, ignored by git); N-12 the verdict line does not tie the free-test half of the proof to the criterion; N-13 `git diff --stat -- src tests` misses staged and untracked files, `git status --short -- src tests` matches Tasks 1 and 2; N-14 `IRONCLAUDE_PAID_EVIDENCE` comes from tests/paid/test_terminal_asks_real.py:69, not from docs/developer-guide/paid-tests.md.

finding_counts: blocking 6, label_high 0, medium 3, note 5.

## Grounding checks (re-Read by the evidence validator, three line ranges corrected)

- tests/paid/test_terminal_asks_real.py lines 3 to 8 state delivery to the coordinator's mailbox and not that a person saw it; lines 10 to 13 state the two switches and the stop rules.
- tests/paid/harness.py line 46 holds BASE_REF "origin/integration"; lines 52 to 53 hold DELIVERY_LIMIT_S 600.
- tests/paid/budget.py lines 33 to 37 hold the default caps; lines 45 to 49 hold the five override names.
- The plan's constraint that the paid run belongs to the coordinator matches ~/.claude/WORKER-CONTRACT.md rule WC-9.

## Limits

- Reflect ran Tier 1 grounding, two independent read-only `reflect-reviewer` passes and one `evidence-validator` pass as local sub-agents. The adversarial merge (`sc-adversarial-protocol`), the panel manifest and the blind calibration of the reviewer cards were not run; the findings were merged by the orchestrator with each blocking finding re-Read against the code. `merge_method` therefore is not claimed.
- Memory files (`docs/memory/reflect/deviation-patterns-*.md`, `.superclaude/memory/reflect/`) were not written (advisory pass of a plan run; the tracked file is outside the plan's scope).
