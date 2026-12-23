# Retirement evidence for issue 1583 (the old skill starter template)

## In plain words

Background: the shipped starter `src/superclaude/templates/documents/skill_template.md` was deleted and not replaced. This file accounts for every tracked file that still names it, records the red proofs, the three gate results and the residual risks.
What each answer does: no answer is needed. The owner's three answers (2026-12-22, chat, relayed) are in `./artifacts/owner-decisions.md`: delete now, update both live tables, no changelog note.
Risks: an installed copy under `~/.claude/templates/documents/` stays on upgraded workspaces and nothing tells users (no changelog note); see the residual-risk section.

## Tracked search for the retired file name

Measured after all edits with the scan helper of `tests/skills/test_review_severity_rule.py` (`git grep -l -z -F -e <name>` over tracked files, which includes files staged in the index): 286 tracked files. Every one is explained by a key of `_RETIRED_TEMPLATE_HISTORY` (17 keys, each with at least one hit, none with a blank reason). The two edit fixtures and the two live tables are absent from the hit list.

| Scan key | Hits | Reason |
|---|---|---|
| `tests/skills/test_review_severity_rule.py` | 1 | the scan names the starter as its needle and in its own notes (a test) |
| `tests/unit/test_cli_install.py` | 1 | the install tests name the starter to prove it is gone (a test) |
| `docs/developer-guide/agent-dispositions.md` | 1 | dated snapshot of the issue 572 audit; the column is stale in every row (retained record) |
| `docs/releases/` | 1 | published release page of 6.1.0 that records the starter as shipped (retained record) |
| `docs/testing/` | 6 | captured install output of release test runs (captured transcripts) |
| `.dev/archive/` | 6 | archived worktree records |
| `.dev/brainstorms/` | 6 | brainstorm records that discuss the starter |
| `.dev/cleanup/bundle/` | 2 | cleanup audit evidence |
| `.dev/codegraph-migration/evidence/` | 1 | migration evidence |
| `.dev/designs/` | 1 | design research notes |
| `.dev/estimation/dataset/` | 3 | estimation dataset rows |
| `.dev/issuecleanup/` | 1 | open-issue review evidence |
| `.dev/issues/` | 27 | per-issue work records |
| `.dev/launch-level-observations/evidence/` | 1 | launch-level probe evidence |
| `.dev/reflect/` | 56 | review run records |
| `.dev/review-severity-rule/` | 9 | the rule's inventory and site notes (the two edit tables are excluded by the must-not-name list) |
| `.dev/tasks/` | 163 | plan and ledger records (this plan's package and its archived predecessors included) |

Outside `.dev/`, only the two test modules, `docs/developer-guide/agent-dispositions.md`, `docs/releases/v6.1.0.md` and the six transcripts under `docs/testing/` name the starter. `CHANGELOG.md` does not (decision 2 was no).

Held stage 4 records of issue 552: the older and the revised plan (`TASK-WF-blockerStage4-20261116-030206`, `TASK-WF-blockerStage4-20261117-170451`) and the request `stage4-request.md` of `BLOCKER-CLASSIFICATION-PROGRAM-20261115` under `.dev/tasks/to-do/`. They check text inside the starter; their review-cap check already printed 0 on the unchanged tree; issue 552 is closed with stage 4 held. They are unchanged by this work (`git diff --stat HEAD` over the three paths is empty) and are covered by the `.dev/tasks/` key.

## Red evidence (checks that failed against the unchanged tree)

- Task 2, the package absence test and the install omission test: `./artifacts/t2-red.log` (two assertion failures that name the shipped path, the listing, the force-included copy, the baseline entry and the installer-written file).
- Task 3, the whole-tree scan: `./artifacts/t3-red.log` (one assertion failure naming both fixtures, both live tables and the developer guide).
- Task 4, expected red after the deletion and before Tasks 5 to 7: `./artifacts/t4-expected-red.log` (six failures, each in a named group that a later task cleared).
- Note on the `test:pass` field of the Task 2 and Task 3 ledger lines: it refers to the existing tests of the module (`./artifacts/t2-existing-green.log`: 95 passed; the other 59 tests of the review-rule module passed), while the new test of each task was red by design at that point.

## Installed-wheel run

Not made. The duplicate payload (the force-included `_src` copy) was not exercised by an isolated wheel; in an editable install both paths resolve to the same file.

## Owner note for the coordinator (not a decision)

"Issue 552 is closed and its stage 4 was on hold. Two stage 4 plans and one stage 4 request in `.dev/tasks/to-do/` still check text inside `skill_template.md`, and their check for the review cap already fails today. Issue 1583 leaves them as they are. If you want stage 4 revived, say so and it gets its own issue; otherwise no answer is needed."

## Residual risks

1. Orphaned installed copies: the retire step covers commands, skills and agents only, so `~/.claude/templates/documents/skill_template.md` stays on workspaces that already installed it. Because decision 2 was no, no changelog note tells users they may delete it by hand (the installed copy left without a changelog note; Task 8 relies on this record).
2. A stale generated copy `.claude/templates/documents/skill_template.md` can exist in other checkouts; `make sync-dev` copies but never deletes, so `make verify-sync` fails there until that one ignored file is removed. This worktree had no `.claude/templates/` folder before its first `make sync-dev` of this work, so no stale copy had to be removed.
3. The scan's documented limits: a new plan or script inside an already keyed group, a new live reference inside an exact-key file, a name built from pieces, a future release page that tells readers to use the file, and an editable-only run for the duplicate wheel payload are not caught.
4. Issue 1582 may touch the same developer guide (textual conflict only).
5. The optional wheel run is the only evidence for the duplicate payload, and it was not made.
6. Unrelated gate failures are recorded, not fixed; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` and named (see the gate results).
7. Issue 1572 (clayphi's skill creator): the owner ruled to delete without waiting; no skill creator source was read. If that work loads, copies or names the starter, it breaks and must be fixed on that issue.

## Gate results

All gates ran after the last product edit (the only later change was the environment fix below).

| Gate | Result | Evidence |
|---|---|---|
| Targeted retirement tests (`-k retired`, both modules) | 3 passed | `./artifacts/t9-green.log` |
| Whole-tree scan on the final tree (`-k retired_template_names`) | passed, no unexplained hit, no stale key, no blank reason | `./artifacts/t7-scan-green.log`, `./artifacts/t8-no-note.log` |
| `make lint` | exit 0 | `./artifacts/t9-lint.log` |
| `ruff format --check` on the two changed test modules | exit 0 (CI also runs it over `src/` and `tests/`; `make lint` does not) | `./artifacts/t9-lint.log` |
| `make verify-sync` | exit 0, no `MISSING in src/superclaude/templates` line | `./artifacts/t9-lint.log` |
| `make test`, one full run alone in the background | exit 0: 44969 passed, 91 skipped, 8 xfailed | `./artifacts/t9-full-test.log` |

Environment fix and the first full run. The first full `make test` (before the fix; its failure lines are in `./artifacts/t9-first-run-failures.log`) ended `5 failed, 44964 passed, 91 skipped, 8 xfailed`. All five were environment problems and not caused by this change: two scripts that git records as mode 755 (`src/superclaude/hooks/scripts/ask-format-check.sh`, checked by `tests/hooks/test_ask_format_check.py` and `tests/hooks/test_ask_format_check_registration.py`, and `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh`, checked by `tests/skills/test_release_testing_build_template.py`) had mode 700 in this worktree, and the dev dependency `ruff` was missing from the virtual environment (two tests in `tests/cli/eval/test_claude_process_adapter.py`). The fix was the environment rules of the plan: `chmod 755` on every tracked script that git records as 755 and `uv sync --extra dev`. The five tests then passed (253 passed in the four modules), and a second full run alone passed with nothing failing. No failure remains, so no comparison with a clean copy of `origin/integration` was needed. File modes are not content: `git status` shows no mode change.

Not done: no installed-wheel run (see above).
