<!-- Provenance: produced by /sc:adversarial -->
<!-- Base: Variant 1 (opus:analyzer) -->
<!-- Merge date: 2026-12-04T17:56:49Z -->

Key for the citations below. `TASK` is the plan under review, `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/TASK-WF-designSpec-20261204-172756.md`. `LK` is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`. Citations written as `TASK:n` or `LK:n` come from the invariant probe, which uses these two short names. Every other citation is kept exactly as the source card or advocate gave it.

## Verdict

FAIL. Three Blocking findings, one Medium, five Notes.

- B-1: Task 11's acceptance check cannot pass where the plan places it, because the edits from Task 6 are still waiting for the table rebuild in Task 13.
- B-2: Task 3 says its exact-total test must fail before the rounding change, but that test (and two rounding cases) already pass before it.
- B-3: Task 1 says its new tests fail before the change, but four of them already pass before it and a fifth fails for a different reason than the one stated.

All eight components, 17 active functional requirements and 28 test identifiers have owning tasks (card 2), so nothing is missing from the plan. The three Blocking findings are about acceptance checks that no correct implementation can meet.

## Findings

<!-- Source: Base (original, modified). Card 1 finding R1-1, widened with card 2 QA-01 evidence lines, the repair of INV-002 and the round 2 agreed repair (PC-1); the unresolved reference "T1 card F2" replaced by the finding it meant (PC-8). -->

| id | grade | task | claim | evidence (file:line) | consequence | repair |
|---|---|---|---|---|---|---|
| B-1 | Blocking (Decision) | Task 11 (order against Tasks 6 and 13) | Task 11's acceptance says `uv run pytest tests/skills/test_issue_estimate_record.py -v` passes, including both new assertions. But Task 11 runs after Task 6 edits `refs/estimate.md` and before Task 13 rebuilds the table. In that window the shipped-files test refuses the table: the repository check passes, then the definitions hash differs (`estimate_lookup.py:971-976`). `_look_up` then returns with `thin` still None (`estimate_lookup.py:1410-1412`). So the existing line `assert (record["projected_hours"] is None) == record["thin"]` evaluates `True == None` and fails. The new T-24 line `(record["overhead"] is None) == record["thin"]` fails the same way. The real registry exists (`.dev/estimation/subsystems.json:1-3`), so the test runs instead of skipping. The shipped-files record test therefore exercises the refused-table path, not a successful class lookup. Task 6 already expects the shipped-table tests to stay red until Task 13, but only for `tests/estimate/test_estimate_table.py -k shipped`; it does not name Task 11's record test. The mechanism (refusal order, early return, `True == None`) was verified by reading the source (the judge and Advocate 1); the failing run itself was not executed. | `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/TASK-WF-designSpec-20261204-172756.md:215`, `:219`, `:236-238`; `tests/skills/test_issue_estimate_record.py:486-502`; `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:971-976`, `:1410-1412`. Card 2 (QA-01) adds: `TASK-WF-designSpec-20261204-172756.md:158` explicitly leaves the mismatch until Task 13; `:219` requires the record tests to pass; `:238` puts regeneration after every edit task; `tests/skills/test_issue_estimate_record.py:492` selects the shipped files, `:501-508` requires successful lookup results; `estimate_lookup.py:973-976` refuses the mismatched definitions. Advocate 1 adds: `estimate_lookup.py:971-972` (repository checked first), `:1437` (`thin` set only after a successful class lookup), `tests/skills/test_issue_estimate_record.py:493-495` (shipped table and definitions passed). Probe (INV-002) adds: TASK:158, TASK:139, TASK:236-238, TASK:23. | An executor who follows Task 11 literally sees its acceptance gate fail and either stops or "fixes" a correct test. | Primary repair (both advocates accepted it; Advocate 1 verified it is safe because no task from 7 to 12 edits `refs/estimate.md`, the dataset snapshot or `estimate_table.py`): move Task 13's table rebuild and its acceptance check to run directly after Task 6, and make Tasks 7 to 12 depend on it. This removes the whole stale-table window. The move is not complete until four passages are rewritten to match (INV-002): Task 6's last acceptance bullet ("fails until Task 13", TASK:158), Task 5's second acceptance bullet (TASK:139), Task 13's "Depends on: Task 12" and "every other edit task is done" (TASK:236-238), and the Constraints line that calls Task 6 the last edit before the rebuild (TASK:23). Alternatives from card 1: move Task 11 after Task 13, or state in Task 11 that this file stays red until Task 13 (these two leave the red window in place and do not need the four rewrites). |

<!-- Source: Variant 2 incorporated per Change #2 (PC-2). Card 2 finding QA-02, widened by Advocate 1 (round 1, two T-21 cases also pass before the change); repair accepted by both advocates in round 2. -->

| id | grade | task | claim | evidence (file:line) | consequence | repair |
|---|---|---|---|---|---|---|
| B-2 | Blocking (Decision) | Task 3, pre-change failure check | The plan requires the exact-total preservation test (T-22) to fail before the rounding change because of an "unrounded headline." That test deliberately requires an unrounded headline and covers behavior the implementation must preserve. Two of T-21's six cases (6 and 4.5) also pass before the change: `format_decimal` only drops trailing zeros, so `6` already prints as `6` and `4.5` as `4.5`, the same as `_show` would. The card 2 grade rested on source inspection, not on a run. | `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/TASK-WF-designSpec-20261204-172756.md:100` keeps the exact-total branch unchanged; `:105` requires both values to remain `7.125`; `:109` nevertheless requires T-20 through T-22 to fail before the change; `:111` again requires exact-total preservation. Advocate 1: `estimate_lookup.py:317-319` (`format_decimal`), `:765-769` (`_show`). Advocate 2: `estimate_lookup.py:317-325`, lines 765-770. | A correctly written T-22 already passes before the change, so the named pre-change acceptance check cannot be met. An executor either fails the check or bends T-22 so that it fails, which would break the behavior it is meant to protect. | Change Task 3's acceptance (TASK:109) to separate tests that expose new behavior from tests that keep existing behavior. Fail before the change: T-20 and the T-21 cases 5.079722, 6.736667, 4.285 and 2.005. Pass both before and after, because they pin behavior the change keeps: T-22 and the T-21 cases 6 and 4.5. |

<!-- Source: Variant 2 / probe incorporated per Change #3 (PC-3). Probe finding INV-001 (fault-finder, severity HIGH); not in either card. -->

| id | grade | task | claim | evidence (file:line) | consequence | repair |
|---|---|---|---|---|---|---|
| B-3 | Blocking (Decision) | Task 1, pre-change failure check | Task 1 says its new tests fail before the code change "because the route line is not raised". T-02, T-03, T-05 and T-06 only check that the route line did not change. `estimate_lookup.py` holds no `_raise_route`, `_ROUTE_LINE` or route handling, and nothing after the `_headline` call changes the route line, so those four pass before the change. T-09 does fail before, but only because `el._raise_route` does not exist, not because the route line is not raised. | TASK:44-52, TASK:80, LK:1552 | Same pattern as B-2: a pre-change acceptance check that no correct set of tests can meet. An executor who follows it literally either stops or rewrites correct tests so that they fail. The judge had independently noticed this flaw while checking Task 3; the fault-finder confirmed it from the code without being told which task to look at. | State per test whether it fails before the change and for what reason: T-09 fails before only because `el._raise_route` does not exist; T-02, T-03, T-05 and T-06 pin behavior the change keeps and pass both before and after. |

<!-- Source: Base (original). Card 1 finding R1-2 kept as Medium (PC-4); both advocates accepted the grade. -->

| id | grade | task | claim | evidence (file:line) | consequence | repair |
|---|---|---|---|---|---|---|
| M-1 | Medium | Tasks 13, 15 (and Task 14 reads the result) | Task 13 writes `./artifacts/t13-table-refusal.txt` and `./artifacts/t13-table-acceptance.txt` after saying "run from the repository root". Task 15 writes `./artifacts/t15-delivery.log` after its root commands. Only Task 14 says "package-relative". Run literally from the repository root, `./artifacts/` is the project-root `artifacts/` folder, which is never staged, not the package's `artifacts/` folder. Task 14 would then copy from a path that holds nothing. | plan `:244`, `:265`, `:268`, `:281`. Advocate 1 adds `:238` (Task 13 "run from the repository root") and `:274` (Task 14 acceptance: the file contains the line `NO_OTHER_CHANGE`). | Evidence files can land in the wrong folder. Task 14's acceptance would catch it late, because its copy of the Task 13 file fails. Advocate 2 held that this is Medium and not a Note because correcting it changes the evidence files' actual destination and Task 14's copy source. | Write the package path (`.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/artifacts/`) explicitly in Tasks 13 and 15 instead of `./artifacts/`. Follow-up candidate (Medium). |

<!-- Source: Base (original). Card 1 finding R1-3 kept as a Note (PC-5). -->

| id | grade | task | claim | evidence (file:line) | consequence | repair |
|---|---|---|---|---|---|---|
| N-1 | Note | Task 4 (T-26) | T-26 checks that `el.__doc__` contains "``adopted_arm`` is null" and "when this call sets the Complexity line to ``complex``" as raw substrings. The module docstring is wrapped with 4-space continuation lines, so a wrapped phrase fails a raw substring check. Nothing tells the implementer to keep each phrase on one line or to normalize whitespace in the test. | plan `:117`, `:119`; `estimate_lookup.py:247-262` (wrapped docstring) | The implementer controls both sides, so the red-then-green step will reveal it. Wording-level only. | Tell the implementer to keep each phrase on one line, or to normalize whitespace in the test. |

<!-- Source: Base (original). Card 1 finding R1-4 kept as a Note (PC-5). -->

| id | grade | task | claim | evidence (file:line) | consequence | repair |
|---|---|---|---|---|---|---|
| N-2 | Note | Task 11 (T-24 rationale) | The plan says the T-24 expression "holds in every phase … with no class lookup thin is None and the expression is false". A false expression means the assertion would fail, so "holds in every phase" contradicts itself. The requirements say the assertion is made "only where a class lookup ran". The assertion itself is correct for that test. | plan `:215`; `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md:109` | Wording only; the test is right. | Reword the rationale so it says the assertion is made only where a class lookup ran. |

<!-- Source: Base (original). Card 1 finding R1-5 kept as a Note (PC-5). -->

| id | grade | task | claim | evidence (file:line) | consequence | repair |
|---|---|---|---|---|---|---|
| N-3 | Note | Task 9 | The plan says the "Copied unedited" sentence is at line 148. It is at line 146; line 148 is the rebuild command quote. The replaced line 154 is cited correctly. | plan `:197`; `.dev/estimation/evidence/launch-before-after.md:146`, `:148`, `:154` | Wrong line number on a true statement. Advocate 2 noted the plan itself treats line numbers as base-specific and directs readers to locate quoted text instead. | Change 148 to 146. |

<!-- Source: Variant 2 incorporated per Change #6 (PC-6). Card 2 finding QA-03, kept as a Note. -->

| id | grade | task | claim | evidence (file:line) | consequence | repair |
|---|---|---|---|---|---|---|
| N-4 | Note | Coverage evidence | The supplied coverage slice omits five test identifiers: the phase-2 assertion (T-11), worker-rule preservation (T-15), rounding examples (T-21), exact-total preservation (T-22), and evidence-command checks (T-28). These are omissions from the coverage evidence, not missing implementation tasks. | `.dev/reflect/pre-designSpec-20261204173327/reviewer-briefs/reviewer-2.md:240` lists only 23 parsed test identifiers. The missing requirements appear in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md:278`, `:282`, `:304-305`, and `:317`. | The reported parsed coverage is not an exhaustive account of the required tests. Manual cross-checking found owners for all five: Tasks 2, 7, 3, and 9-10 respectively. This note does not block execution. | None needed for the plan (no source states a repair; the owners were found by manual cross-check). |

<!-- Source: Variant 2 / probe incorporated per Change #6 (PC-6). Probe note under INV-006 (fault-finder); the finding row is a Note. -->

| id | grade | task | claim | evidence (file:line) | consequence | repair |
|---|---|---|---|---|---|---|
| N-5 | Note | Task 6 (old-wording grep) | Task 6's check `grep -c 'only complex classes reach the floor'` already prints 0 on the base commit, so it can never fail. | Probe INV-006: under `src/` the old wording appears only at SKILL.md:107, claim.md:68 and estimate.md:33, 40, 63, plus docs/designs:77 and estimator-status.md:7, and Tasks 6 and 7 edit each. | The check gives no signal about whether the old wording was removed. The old-text search in Task 7 itself leaves nothing behind (INV-006, ADDRESSED). | No source states a repair. The probe only notes that the check can never fail. |

Follow-up candidates (Medium): M-1.

## Checked and clean

Card 2 (reviewer 2, qa lens, haiku):
- Compared all 15 tasks with the complete design and its referenced requirements. No active functional requirement or component was silently dropped; the withdrawn error-message requirement (FR-012) remains excluded.
- Traced all 28 test identifiers to tasks, including identifiers omitted by the supplied coverage extraction.
- Confirmed ownership of the eight instruction-text edits, evidence records, header-building rules, headline formatting, table regeneration, coordinator-comment carrier, and delivery checks.
- Card 2's list was cut off by the harness after "The temporary hash failure explicitly expected in Task 6 is not it".

Card 1 (reviewer 1, analyzer lens, opus):
- Its "Check" section was cut off by the harness, so nothing is claimed here beyond what its findings and Advocate 1 state. The base-selection scoring records that every location cited by card 1 and card 2 was confirmed by the calibrators.

Advocate 1 (opus), Rounds 1 and 2:
- Check order in `check_table`: repository first (`estimate_lookup.py:971-972`), then the definitions hash (`:973-976`); on refusal `_look_up` returns early (`:1410-1412`); `thin` is only set after a successful class lookup (`:1437`).
- The record test (`tests/skills/test_issue_estimate_record.py:486`) passes `--repo IronbellyOrg/IronClaude`, the shipped table and the shipped definitions file (`:493-495`), so it reaches the hash refusal.
- The claim-wiring test at `:635` passes REPO="Owner/Repo" (`test_issue_estimate_apply.py:43`), so it is refused at the repository check (`estimate_lookup.py:971`) before any hash check.
- Of Tasks 7 to 12, only Task 11 runs a test that needs a matching shipped table: Tasks 8 to 10 run no pytest, Task 12's tests do not reference the shipped table, and the apply tests at `:593` and `:739` run only in Task 3 (before Task 6) and Task 13.
- No task from 7 to 12 edits `refs/estimate.md`, the dataset snapshot or `estimate_table.py`, and Task 5 already ran before Task 6, so rebuilding the table right after Task 6 is safe.
- The line numbers it checked hold (record test `:486`, `check_table` `:971-976`); Task 9's `:148` is wrong (N-3).
- Not checked by Advocate 1: whether the full claim-wiring test and test_brief files touch the table beyond the grep hits.

Advocate 2 (haiku), Round 2:
- The claim-wiring test explicitly expects repository refusal, and the brief and rebuild tests do not use the shipped estimate table.
- Tasks 7 to 12 change neither the hashed definitions nor the table builder or snapshot, and Task 5 already supplies the header change.
- `format_decimal` already preserves 6 and 4.5 (`estimate_lookup.py:317-325`), and lines 765-770 show `_show` produces the same strings, so those two T-21 cases already pass.
- Not checked by Advocate 2: no tests were run; Grep failed with EACCES, so indirect test dependencies remain unchecked. It disputes that card 1 verified Task 11's exposure as exclusive.

Fault-finder (opus, read-only, invariant probe):
- Read: the whole plan, `estimate_lookup.py` 240-275, 754-770, 820-835, 1470-1565 and the order of the table checks at 972 and 976, the apply tests 739-813 and 1680-1719, the claim-wiring test 630-703, `tests/estimate/test_estimate_table.py` 14-262, and the CLI defaults.
- INV-003 (ADDRESSED): Task 7 runs the claim-wiring tests whose shipped-files test expects basis "repository not covered", which is checked first (LK:972) before the definitions check (LK:976); Tasks 4 and 12 run only the docstring and rebuild tests.
- INV-004 (ADDRESSED): T-26 and T-27 fail before their edits; "``adopted_arm`` is null" is not part of the existing "``adopted_arm`` is not null" (LK:258), and `rebuild.py:3` names `.dev/estimation/tools/rebuild.py` and never `--rescan-transcripts`.
- INV-005 (ADDRESSED): the T-21 cases 2.005 to 2.01 and 4.285 to 4.29 come out as stated; values are converted through text, not floats (LK:754-757), and `_show` rounds half up (LK:765-769).
- INV-006 (ADDRESSED apart from N-5): the old-text search in Task 7 leaves nothing behind.
- INV-007 (ADDRESSED): the Task 13 command overwrites the shipped table file; `--out` and `--definitions` default to the shipped table and definitions (`cli.py:136-145`), and the header has no timestamp (`tests/estimate/test_estimate_table.py:25-35`).
- Not checked by the fault-finder: the debate files and the artifacts-path finding (M-1).

## Merge notes

What came from where:
- Base is card 1 (Variant 1, opus, analyzer lens), chosen on a combined score of 0.7667 against 0.7500 (inside the 5 percent tiebreak band), then by debate points (5 against 3).
- B-1 is card 1 R1-1 (base) merged with card 2 QA-01 evidence lines, the INV-002 widening of the repair and the round 2 repair that both advocates accepted. The unresolved reference "T1 card F2" in R1-1 was replaced by the finding it meant (Task 6 leaves the shipped-table tests red until Task 13).
- B-2 is card 2 QA-02, widened by Advocate 1 (two more T-21 cases pass before the change); the fail-before and pass-both lists are the repair both advocates accepted.
- B-3 is probe finding INV-001. It was in neither card.
- M-1 is card 1 R1-2. N-1, N-2 and N-3 are card 1 R1-3, R1-4 and R1-5. N-4 is card 2 QA-03. N-5 is the INV-006 note in the probe.
- Grades follow the consequence rule. QA-02 could be argued down to Medium; it stays Blocking because both advocates and the rule agree that a pre-change acceptance check no correct test can meet is an acceptance check the plan rests on. QA-03 stays a Note because the five identifiers have owners.
- Repair wording: B-1, B-2 and M-1 repairs come from the cards and the round 2 advocates; B-3's repair is the plan's PC-3 repair. The short repair cells of N-1, N-2 and N-3 restate what the card's claim and consequence imply; the cards gave no separate repair for them. N-4 and N-5 have no source repair.
- Not carried over: card 2's verdict wording ("two acceptance checks"), replaced by the three-finding verdict; card 2's two fix options for QA-01 beyond those listed in B-1.

Not delivered because of harness truncation:
- Card 1 was cut off at its "Check" heading, and its `reviewer_model_self_report` line was not delivered.
- Card 2 was cut off inside "Checked and clean", and its `reviewer_model_self_report` line was not delivered.
- Round 1 Advocate 1 was cut off inside its second weakness; its remaining weaknesses, concessions and responses to the four shared assumptions were not delivered. Round 2 Advocate 1 and Advocate 2 are complete.
- The launch-level guard blocks asking those agents for the missing text. Nothing was reconstructed.

Unresolved:
- INV-001 (B-3) was not debated. It came from the invariant probe after the debate rounds; the judge and the fault-finder each confirmed it from the code, but neither advocate argued for or against it, and its grade was not tested in Round 2.
- INV-002 (the four passages to rewrite in B-1) was also raised only by the probe; Advocate 2 accepted two of the pieces (removing the Task 13 dependency on Task 12 and the "every other edit task is done" prerequisite), and the other two (TASK:139 and TASK:23) were not debated.
- Neither advocate checked every indirect dependency of the claim-wiring and brief tests on the shipped table (Advocate 1 "not checked"; Advocate 2 Grep EACCES). The probe's INV-003 supports that only Task 11 is affected, but Advocate 2 disputes that card 1 verified this exclusivity.
- Nothing in this card was executed; the failing checks in B-1, B-2 and B-3 were established by reading source, not by running tests.

reviewer_model_self_report: merged card; sources opus (card 1, advocate 1, fault-finder) and haiku (card 2, advocate 2); merge by the executor agent
