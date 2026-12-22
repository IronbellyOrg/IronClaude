<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A (variant-1, analyzer persona, sonnet class) -->
<!-- Merge date: 2026-12-22T03:03:00Z -->

# Merged reviewer verdict: plan TASK-WF-remediationSourc-20261222-022934 (UC-1 pre-execution review)

<!-- Source: Base (original, modified) - verdict line replaced per Change #1 (X-001): the base said "PASS (with notes), no blocking finding", which the debate showed wrong; method line kept from the base with the orchestrator's note on git behaviour added -->
Verdict: FAIL (1 Blocking (Decision), 2 Medium, 4 Note)

Method: the two reviewers read with Read, Grep and Glob only. They ran no command and changed no file. The git behaviour of `git remote get-url --push --all origin` was read from the manual, not run. The grades below were settled by the grading rule that follows, not by the labels on the two cards.

Plan under review: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md`. Spec source: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md`.

<!-- Source: Base (original) - grading rule as applied to every finding; quoted once -->
Grading rule: a finding is Blocking only when correcting the text would change a named decision, task, outcome, acceptance check or quoted number that the plan rests on (Decision), or a required deliverable, section or step named by the spec or the template is absent in substance (Missing), or following the text would lose data, expose a secret, break a safety boundary or act outside scope (Safety). A real weakness that nothing named rests on is Medium. A defect of form only is a Note. The label a reviewer used is information, not the grade. An acceptance line that cannot be met as written is Decision-class.

## Findings (graded)

<!-- Source: Base (original, modified) - the base had no graded table; built from the final graded findings of the refactoring plan (Overview table), merged per Changes #2 to #7 -->
| Id | Grade | Subject | Raised by (cards) |
|---|---|---|---|
| MV-1 | Blocking (Decision) | Plan line 38 versus line 40 (and the incomplete pass-before list) | Reviewer 2 F1; widened by both debate advocates (A-003) |
| MV-2 | Medium | Red-run `-k` expression, plan line 39 | Reviewer 1 F1 |
| MV-3 | Medium | No test pins "no raw URL in a reason", plan lines 21, 50, 56 | Reviewer 2 (QA verification notes, not its findings block) |
| MV-4 | Note | "Last task is an independent review" (and the carrier of plan line 24) | Reviewer 1 F4; Reviewer 2 F2 (grade overruled) |
| MV-5 | Note | `make sync-dev` and `make verify-sync` not named | Reviewer 1 F2 |
| MV-6 | Note | "plain cp preserving the file mode" wording, plan lines 67-70 | Reviewer 1 F3 |
| MV-7 | Note | Tier 1 coverage matrix omits five spans (the review's own record) | Reviewer 2 F3 |

<!-- Source: Variant B (variant-2, qa persona), findings block F1 and Deviations row 1 (variant-2-original.md lines 16 and 33), widened by the A-003 answers of both advocates - merged per Change #2 -->
### MV-1: Plan line 38 cannot be met alongside line 40, and line 40's list of pass-before tests is incomplete

**Grade**: Blocking (Decision). Correcting this text changes an acceptance check that Task 1 rests on, and an acceptance line that cannot be met as written is Decision-class.

**Claim**: Plan line 38 says each new test "is written to fail for the stated reason before the gate and wording change". Plan line 40 then names control tests that are "expected to pass before and after", so line 38 cannot be met as written. Line 40's list is also incomplete: against the unmodified gate, three schema-test cases (empty output, blank lines, and two different repositories giving None) also pass before the fix, and "the two-forms-of-one-repository cases" can be misread as covering the schema two-forms test, which fails before the fix. The spec requires only the different-pushurl test to fail first.

**Evidence**:
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:38` (each new test is written to fail before the change)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:40` (the pass-before controls: two-forms-of-one-repository cases and the insteadOf alias case)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:37` and `:41` (the same acceptance list)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md:24-26` (only the different-pushurl test must fail before the fix and pass after)
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1894-1900` (the unmodified gate runs `get-url origin` with no `--push`, reduces the whole text with the four patterns, then matches)
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1841` and `:1849-1850` (the match is a `fullmatch`, so multi-line text never matches and returns None)
- `tests/skills/test_plan_gate.py:58` (the fetch URL in the test repository is `https://github.com/acme/demo.git`)

**Raised by**: reviewer 2 F1 (MAJOR, blocking true; its own table says MEDIUM). Reviewer 1 did not raise it. The widening (line 40's list is incomplete) came from both debate advocates, who both rejected assumption A-003. The per-test predictions against the unmodified gate come from the advocates' reading of the code and the git manual, not from a run.

**Disposition**: reviewer 2's reading is kept and graded Blocking (Decision); both advocates agree (debate point C-001, 95%). Reviewer 1's "no blocking finding" is therefore wrong. The label mismatch on reviewer 2's card (MEDIUM in the table, MAJOR in the block) is information only.

**Correction**: reword plan line 38 so it covers only the tests that are not controls: "each new test that is not one of the controls named in the last bullet is written to fail for its stated reason against the unmodified gate". Make plan line 40 list every control: for the gate tests, two pushurls in ssh and https form of acme/demo, an https fetch with an ssh push address of the same repository, and the insteadOf alias; for the schema tests, empty output, blank lines and two different repositories all give None. Or state the rule generally: "a new test that already passes against the unmodified gate is marked so in its docstring and its pass is shown in ./artifacts/t1-red.log".

<!-- Source: Base (original, modified) - base finding F1 (variant-1-original.md lines 15 and 26), re-graded and evidence narrowed per Change #3 (C-003): the base labelled it MAJOR with blocking false; the rule grades it Medium -->
### MV-2: The red-run `-k` expression selects by file name and may miss a new test

**Grade**: Medium. It is a real weakness, but nothing named rests on the expression: plan line 39 introduces it with "for example", and the acceptance names the different-pushurl test, so a miss would show itself.

**Claim**: The `-k "pushurl or push_url or push or publish"` filter also matches module names, so the word "publish" selects every test in `tests/issue_pipeline/test_publish_ok.py`. A new test whose name has none of the four words is deselected and never appears in the red log. The plan fixes no test ids.

**Evidence**:
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:39` (the `-k` expression and "for example")
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:31-35` (the new tests are described, none with a fixed id)
- `tests/issue_pipeline/test_publish_ok.py:55-229` (the file holds 15 `def test_` functions, at lines 55, 70, 84, 101, 123, 130, 148, 154, 165, 176, 186, 192, 214, 223 and 229, all selected through the module name)
- `tests/skills/test_worker_contract.py:5380` (the only test function name in that file with "push" or "publish" in it)

**Raised by**: reviewer 1 F1 (MAJOR, blocking false). The matching of module names by `-k` is pytest behaviour that both advocates accepted; it was not run here.

**Disposition**: the base's facts hold, but its claim "many in test_worker_contract.py" is not proved: one function name carries the words (`tests/skills/test_worker_contract.py:5380`), so the evidence is narrowed to what was shown. The label MAJOR is replaced by the rule's grade, Medium (advocate A proposed Note, advocate B proposed Medium; settled Medium).

**Correction**: drop the `-k` filter and run the four named test files whole, and name the ids of the new tests in the acceptance, so that "the log names the failing test ids" has a fixed target.

<!-- Source: Variant B (variant-2, qa persona), QA verification notes, sixth bullet (variant-2-original.md line 27) - merged per Change #4 (C-007) -->
### MV-3: No new test pins "no raw URL in a reason"

**Grade**: Medium. The requirement guards against exposing a credential carried in a URL, and only a reader's inspection backs it. That is a real weakness, but no named decision, task or acceptance check depends on a test existing, and the current reason strings are safe by construction.

**Claim**: The spec and the plan require that no reason text contains a raw URL, and plan line 50 changes both reason strings. Today the reasons interpolate only `row['repository']` and `origin`, which are both values that passed a `fullmatch`, so a URL cannot appear. The rewrite can break that property, and none of the new tests asserts it.

**Evidence**:
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md:31` (the requirement: no reason text contains a raw URL)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:21` (the Constraint repeats it)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:50` (Task 2 changes the two reason strings, "neither reason may contain a raw URL")
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:56` (Task 2 acceptance: "The reason strings contain no URL"; no test is named for it)
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1926-1938` (the two reasons today interpolate only `row['repository']` and `origin`)
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1841` and `:1849-1850` (both values are checked by a `fullmatch`)

**Raised by**: reviewer 2, from its QA verification notes (sixth bullet), not from its findings block. Reviewer 2 itself called it a coverage weakness and not a blocking omission. Reviewer 1 did not raise it.

**Disposition**: both advocates agree the observation is right and split on the grade (advocate A: Note; advocate B: Medium). Under the rule, a real weakness that nothing named rests on is Medium (debate point C-007, 70%).

**Correction**: add to the different-pushurl test an assertion that the reason contains no "://" and no "@".

<!-- Source: Base (original, modified) - base finding F4 (variant-1-original.md line 29) merged with Variant B F2 (variant-2-original.md lines 17 and 34); grade Note kept from the base, reviewer 2's Blocking (Missing) overruled, carrier qualification added from A-002 - merged per Change #5 (C-002, X-002) -->
### MV-4: "The last task is an independent review" is not a task, and its carrier promises less than plan line 24 asks

**Grade**: Note. The review exists in substance, and the task the spec words ask for is forbidden by the plan template, so no required deliverable is absent and no named decision changes if the text is corrected.

**Claim**: The spec summary says "the last task is an independent review of the whole change", but the plan's last task is Task 4 (the wording changes and the gates), with no review in its acceptance. The plan template and the quality-gates reference forbid a verification-only task, so the review cannot be added as a task. It is present in substance: plan line 24 names its scope and the three fail-closed cases, and the executor's managed final review receives the plan's Constraints and is never waived. Qualification: that final review's input is the plan, the ledger, the delivery files and the Constraints, not a branch diff against origin/integration, so plan line 24's "must consume the whole diff of the branch against origin/integration" is a request the protocol does not promise.

**Evidence**:
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md:7` (summary: "the last task is an independent review of the whole change")
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md:37` (acceptance: an independent final review consumes the full diff of the branch against origin/integration)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:24` (the Constraint that carries the review and its scope)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:76-90` (Task 4, the last task, with no review in its acceptance)
- `/home/coder/.claude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:18` (no verification-only task; final verification is executor-owned)
- `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:22` (the same rule)
- `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:311` (the managed final review takes the plan, the ledger, the delivery files and the plan's `## Constraints`, and returns `issues` when a Constraint is violated)
- `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:286` (the final review is never waived)

**Raised by**: reviewer 1 F4 (MINOR, blocking false, category contradiction) and reviewer 2 F2 (MAJOR, blocking true; its table says MEDIUM, its text says "Blocking (Missing)"). The carrier qualification came from both advocates' answers to A-002.

**Disposition**: reviewer 2's Blocking (Missing) is overruled: it never cited template line 18, and the review is present in substance. Reviewer 1's Note is kept. Both advocates grade Note (debate point C-002, 90%; X-002, 90%). The qualification is added as part of the same Note because no named decision rests on it.

**Correction**: either let the Constraint on plan line 24 ask the final reviewer to run the diff itself (a plain instruction), or reword it to "check the delivery files against the fail-closed cases".

<!-- Source: Base (original, modified) - base finding F2 (variant-1-original.md line 27), grade Note kept, proved facts added per Change #6 (C-004) -->
### MV-5: `make sync-dev` and `make verify-sync` are not named in the plan

**Grade**: Note. No pre-commit hook runs `verify-sync` for this skill, CI runs both steps, and the gate tests read the `src/` copy, so nothing named in the plan rests on the plan naming them.

**Claim**: The plan never runs `make sync-dev` or names `make verify-sync`, which the project instructions ask contributors to run before committing. This is harmless for the tests and for CI, so it is a gap in form, not in substance.

**Evidence**:
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:85-89` (Task 4 gates: pytest, lint, format, byte-equal twin, file scope; no sync step)
- `.pre-commit-config.yaml:136-162` (only `block-claude-generated-mirrors` and the sc-bare-review parity hook; lines 137-139 say full mirror drift "remains available via `make verify-sync`")
- `.github/workflows/test.yml:125-131` (CI runs `make sync-dev`, then `make verify-sync`)
- `.github/workflows/README.md:23` (lists `make sync-dev`, then `make verify-sync`)
- `tests/skills/test_plan_gate.py:17-20` (the gate tests load the `src/` copy of `remediate.py`)
- `CLAUDE.md:113` (asks contributors to run `make verify-sync` before committing)

**Raised by**: reviewer 1 F2 (MINOR, blocking false).

**Disposition**: grade Note kept; both advocates agree (debate point C-004, 85%). Reviewer 1's candidate check F-A had already refuted any Blocking reading.

**Correction**: optional: name `make sync-dev` and then `make verify-sync` in Task 4's acceptance. The plan can also leave it, because CI covers it.

<!-- Source: Base (original, modified) - base finding F3 (variant-1-original.md line 28), grade Note kept, "modes equal today" added per Change #6 (C-005) -->
### MV-6: "A plain `cp` preserving the file mode of the source" is loose wording

**Grade**: Note. It is a wrong description of the mechanism on a check that passes as written, so it is a defect of form only.

**Claim**: Task 3 says a plain `cp` preserves the source file mode. When `cp` writes over an existing file it keeps the destination's mode, so the stated mechanism is wrong. The acceptance then requires the twin's mode to equal the source's mode. Both copies of `remediate.py` are mode 600 today (checked by the orchestrator, not re-run here), so the check passes as written and there is nothing to chase. The byte-equal test compares bytes only.

**Evidence**:
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:67-70` (the `cp` wording and the equal-mode acceptance)
- `tests/skills/test_workflow_remediation.py:2974-2978` (`test_remediate_script_plugin_twin_is_byte_equal` asserts `twin.read_bytes() == _SCRIPT.read_bytes()`, bytes only)

**Raised by**: reviewer 1 F3 (MINOR, blocking false; hedged "not read").

**Disposition**: grade Note kept; both advocates agree (debate point C-005, 85%). The reviewer's worry holds only if the two modes differ, and they do not.

**Correction**: reword plan lines 67-70 so the mechanism is true: "copy the bytes with `cp`; the twin keeps its own mode, which equals the source mode today".

<!-- Source: Variant B (variant-2, qa persona), F3 and Deviations row 3 (variant-2-original.md lines 18 and 35) - merged per Change #7 (C-006) -->
### MV-7: The Tier 1 coverage matrix omits five spans of the spec

**Grade**: Note. The defect is in the review's own coverage record, not in the plan, and the plan covers every omitted span.

**Claim**: The Tier 1 coverage matrix leaves out five requirement-bearing spans: the complete identity-selection rule, the writer's docstring-only limit, the test that proves which git arguments the reader requests, the refusal of unreadable and empty address lists, and the blocked hardening policy. The plan covers each one.

**Evidence**:
- `.dev/reflect/pre-TASK-WF-remediationSourc-20261222-022934-20261222023204/t1-card.md:11-30` (the matrix rows INF-001 to INF-020, the review's own coverage record; the omitted spans are those named by reviewer 2)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md:7` (summary: identity rule and last task)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md:14` (the writer's docstring-only change)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md:17` (the git-argument test in `test_plan_gate_record_schema.py`)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md:29` (unreadable and empty lists refused)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/source.md:52-54` (the Pipeline Hardening block: verdict blocked)
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:24` (hardening verdict stays blocked), `:31` (identity rule and tests), `:33` (the git-argument test), `:50` (refusal of unreadable and empty lists) and `:80` (the writer is a docstring-only change)

**Raised by**: reviewer 2 F3 (MINOR, blocking false; its table says LOW).

**Disposition**: grade Note kept; both advocates agree (debate point C-006, 85%). Reviewer 2 itself says the plan covers the spans.

**Correction**: nothing for the plan author. The action belongs to the reflect orchestrator: add matrix rows for source.md lines 7, 14, 17, 29 and 52-54.

## Checked and clean

<!-- Source: Base (original, modified) - base "Candidate checks" and "Defects the card missed" (variant-1-original.md lines 12-21) merged with Variant B QA verification notes bullets 1 to 5 (variant-2-original.md lines 22-26); lettering of the base candidates dropped so ids do not clash with MV-n - merged per Change #8 -->
Each item below was checked by at least one reviewer and found not to be a defect. Statements that rest on git's manual or on tests that were not run say so.

- The write-verb scanner cannot match the new `--push` token. It needs `git` (optionally with `-C <path>`) followed by add, commit, push, merge, stash, update-ref or `worktree add/remove`, or `gh pr` or `gh api`, and it scans only `src/superclaude/{skills,commands,agents}`, so the bare token `--push` never matches and `WORKER-CONTRACT.md` under `core/` is not scanned. Evidence: `tests/skills/test_worker_contract.py:3234-3245`.
- Both start-state opt-outs the plan uses are allowed: `- Start state: none, reads no runtime id at start: <file:line>` and `- Start state: none, launch path unchanged: <file:line>`. Evidence: `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:32`.
- `monkeypatch.setenv` reaches the gate subprocess, because the test helper `gate()` passes no `env=` to `subprocess.run`. Evidence: `tests/skills/test_plan_gate.py:78-84`.
- The four phrases pinned by the existing test survive the planned edit of the Publish order bullet; Task 4 replaces only two other spans of that line. Evidence: `tests/skills/test_worker_contract.py:7398-7409`, `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:80`.
- The gate's `_git` helper fails closed: any git failure refuses the gate, and the reduction returns None on a `RemediateError`. Evidence: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1545-1546`, `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1896-1897`.
- The gate tests load the `src/` copy of `remediate.py`, as the plan assumes. Evidence: `tests/skills/test_plan_gate.py:17-20`.
- Task 1 schedules a failing run before any production edit, and Task 2 pairs it with a passing run as the positive witness. Evidence: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:39`, `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:55`.
- Task 2's existing-behaviour check ("with no pushurl configured the gate behaves as before") is a preservation check, not proof of the new behaviour; that is how the plan uses it. It rests on git's documented behaviour and was not run. Evidence: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:54`.
- Task 3's equality check, which already holds before editing, is appropriate because Task 4 repeats it after the source changes. Evidence: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:70-71`, `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:88`.
- The byte-equal twin test fails between Task 2 and Task 3, and Task 2's acceptance names only the gate tests, so the plan's order does not trip it. Evidence: `tests/skills/test_workflow_remediation.py:2974-2978`, `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:55`.
- Task 4 schedules the three wording changes, the full test run, lint, format, saved outputs and the file-scope check. Evidence: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:85-89`.
- Reviewer 2 found the cited helpers, the module-loading arrangement, the existing test anchors, the worker-contract phrase checks, the help text and the plugin byte-equality test present as the plan describes them, and no missing helper or nonexistent test target.

## Observations not graded

<!-- Source: Base (original, modified) - base "Defects the card missed", last sentence (variant-1-original.md line 21), and the Variant B advocate's "New findings" paragraph - merged per Change #9 -->
These two items carry no grade. They are recorded so a reader sees them.

- Unverified git behaviour: with several `remote.origin.url` values and no pushurl, `git remote get-url --push --all origin` may list more addresses than `get-url origin` listed. Then plan line 54 ("with no pushurl configured the gate behaves as before") is slightly too broad for that case. Git was not run, and the real-git tests of Tasks 1 and 2 settle it: both advocates accepted that the saved red and green logs are the control. Evidence: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:50`, `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-022934/TASK-WF-remediationSourc-20261222-022934.md:54`.
- Card quality, not plan quality: reviewer 2 reported itself as a different model family (`identity_mismatch_suspected: true`), and both cards have internal label mismatches (reviewer 1 F1 is MAJOR but not blocking; reviewer 2's table says MEDIUM where its findings block says MAJOR with blocking true). No grade in this verdict relies on any of these. Evidence: `.dev/reflect/pre-TASK-WF-remediationSourc-20261222-022934-20261222023204/adversarial/variant-2-original.md:4`, `.dev/reflect/pre-TASK-WF-remediationSourc-20261222-022934-20261222023204/adversarial/variant-2-original.md:16-17`, `.dev/reflect/pre-TASK-WF-remediationSourc-20261222-022934-20261222023204/adversarial/variant-2-original.md:33-34`, `.dev/reflect/pre-TASK-WF-remediationSourc-20261222-022934-20261222023204/adversarial/variant-1-original.md:26`.

## Disagreements settled

<!-- Source: debate-transcript.md Scoring Matrix and Round 1 statements, with refactor-plan.md "Changes NOT Being Made" - merged per Change #10 -->
| Point | Reviewer 1 | Reviewer 2 | Advocates | Settled as | Why |
|---|---|---|---|---|---|
| Overall verdict (X-001) | PASS (with notes), no blocking finding | FAIL, 2 blocking plan defects | Both: C-001 is Blocking, so the verdict is FAIL; reviewer 1's PASS is wrong; reviewer 2's F2 is not what fails it | FAIL, on one Blocking finding (MV-1) | Only C-001 is Blocking under the rule (90%) |
| Plan line 38 versus line 40 (C-001) | Not raised | F1: Blocking (Decision) (block says MAJOR, blocking true; table says MEDIUM) | Both: Blocking (Decision) | MV-1, Blocking (Decision) | Line 38 cannot be met alongside line 40; an acceptance line that cannot be met as written is Decision-class (95%) |
| Last-task review (C-002, X-002) | F4: MINOR, consistent with the template's no verification-only task rule | F2: Blocking (Missing) | Both: Note | MV-4, Note | Template line 18 and quality-gates line 22 forbid the task; the review exists in substance through plan line 24 and the executor's final review (90%) |
| `-k` expression (C-003) | F1: MAJOR, blocking false | Not raised | Both agree reviewer 1 is right on the facts; advocate A: Note, advocate B: Medium | MV-2, Medium | A real weakness that nothing named rests on is Medium (70%) |
| `make sync-dev` and `make verify-sync` (C-004) | F2: MINOR | Not raised | Both: Note | MV-5, Note | No pre-commit hook runs verify-sync for this skill, CI runs both, tests read `src/` (85%) |
| cp mode (C-005) | F3: MINOR, hedged "not read" | Not raised | Both: Note | MV-6, Note | Modes are equal today and the twin test compares bytes only; wording only (85%) |
| Matrix omissions (C-006) | Not raised | F3: MINOR | Both: Note | MV-7, Note | The matrix is the review's own record and the plan covers every omitted span (85%) |
| No-raw-URL test (C-007) | Not raised | QA note: a coverage weakness, no finding id | Both agree the observation is right; advocate A: Note, advocate B: Medium | MV-3, Medium | Real weakness, nothing named rests on a test existing; the requirement guards a credential in a URL (70%) |
| Label mismatches on both cards (X-003) | F1 is MAJOR but not blocking; F4 is category contradiction but MINOR | Table says MEDIUM, block says MAJOR with blocking true | Both: information only, not grades | Every grade re-derived from the rule | The label is information, not the grade (85%) |
| Carrier of plan line 24 (A-002) | F4: the review rests on the executor, per Constraints line 24 | F2: Constraints delegates review but does not make it a task | Both: QUALIFY. The final review gets the Constraints but not a branch diff against origin/integration (advocate A: a risk to flag; advocate B: at most Medium, proposes Note) | Added to MV-4 as a qualification, Note | No named decision rests on it (85%) |
| Widening of C-001 (A-003) | Not raised | Treated line 40's list as complete (per advocate A) | Both REJECT: three schema-test cases (empty output, blank lines, two different repositories giving None) also pass before the fix and line 40 omits them | Carried inside MV-1 | The widening has file:line evidence and changes the correction text (95%) |
