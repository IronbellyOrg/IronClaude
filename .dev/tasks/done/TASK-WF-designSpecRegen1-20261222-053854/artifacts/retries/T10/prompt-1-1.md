7620ba4394940b567d9bee78f3e616cc759e6bfd
Review one task for spec compliance.

Task brief: ## Task 10: Run the final gate and draft the pull request body

Depends on: Task 2, Task 4, Task 5, Task 8, Task 9

Covers: REQ-1041005, REQ-1041006

Run, after the last edit of Tasks 2 to 9 and changing no file outside `./artifacts/`: `make sync-dev`, `make verify-sync`, `make lint`, then one full `make test` alone in the background, then the focused run `uv run pytest tests/review tests/cli/reflect -q`. Save only the summary and failure lines of each run in `./artifacts/final-gate-summary.md`, one labelled block per command. Compute the file list with `git status --porcelain` (it lists modified and untracked paths, which `git diff --name-only` never does) and compare it with the reconciled list below; record in `./artifacts/allowed-files-check.md` the list, the comparison, and that the literal check of the submission steps, `git diff --cached --name-only`, runs on a non-empty staged set before each commit.

Write `./artifacts/pr-body.md`, the text the pull request submission will use. It names issue 1041 on exactly one line, `Refs IronbellyOrg/IronClaude#1041`, and none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved appears in a sentence that names the issue. It holds: what each of the three file groups changes and the diff stat per group; the reconciled list of changed files (the two source files, the four test files, the plan package under `.dev/tasks/`, the brainstorm folder `.dev/brainstorms/20261222-034317-decide-engine-module/`), the comparison from `./artifacts/allowed-files-check.md`, and the plain statement that against the issue's old allowed-file list the same output does not pass (it shows `findings.py`); the accepted risk that the owner directed the claim in chat ("Claim issue 1041, full pipeline and submit") but has not recorded approval of the reconciled list; one pull request instead of two, with the offer to move the decide commit into its own pull request; the move of the default-output pin into the third group, with the choice left to the owner; the story's "Decided for this work" block quoted from `.dev/iterations/iteration-4/stories/1041.md`; the plain statement that the change departs from the issue's "under 150 changed lines" estimate; the base-run result and any failure shown identical on the clean copy, from `./artifacts/base-gate-summary.md`; the failing-before evidence files of Tasks 4, 5 and 8; the quoted summary lines of the final gate from `./artifacts/final-gate-summary.md` (sync, verify-sync, lint, the full test run and the focused run); the 13 recorded manifests as met by inference (rule and count, staged list, file history) with the note that identity with the original spec's 13 is inferred; the note that the design's test table first listed nine valid citations as returning an empty list in a default call and that the design copy was corrected; the open review point that the story words name `check_citation_file` while the switch sits on `check_finding_citations`; and what is left for the owner.

Acceptance criteria:
- `./artifacts/final-gate-summary.md` exists and holds, from runs that happened after the last edit, the summary lines of `make sync-dev`, `make verify-sync`, `make lint`, the full `make test` and `uv run pytest tests/review tests/cli/reflect -q`; any failing test is named with the proof it fails identically on the clean copy, and the file holds no verbose log.
- `./artifacts/allowed-files-check.md` exists, lists the changed and untracked paths from `git status --porcelain`, compares them with the reconciled list, states that against the old list the same output does not pass, and states that the staged check `git diff --cached --name-only` must be non-empty and is run by the submission steps before each commit.
- `./artifacts/pr-body.md` exists, holds exactly one issue line and it is the `Refs` line, holds the story's "Decided for this work" block and the departure from the "under 150 changed lines" estimate, and every result quoted in it comes from a run recorded in `./artifacts/`; nothing is reported as passing by inference except the 13-manifest guard, which is labelled inferred.
- The body says the pull request goes through the submit command with the monitor option at level three after the owner's typed go, and that the returned URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`.
- No file outside `./artifacts/` changed in this task.
Global constraints: ## Constraints

- Source files that may change: `src/superclaude/cli/review/findings_v2.py` and `src/superclaude/cli/review/findings.py`. Test files that may change: `tests/review/test_review_findings_v2.py`, `tests/review/test_review_cluster.py`, `tests/review/test_review_verify_citations.py`, `tests/review/test_review_manifest.py`. Plan evidence goes under `./artifacts/` of this package. Nothing else is edited.
- Never edited: `src/superclaude/cli/review/verify_cmd.py`, `src/superclaude/cli/review/cluster.py`, `src/superclaude/cli/review/manifest.py`, the body of `check_citation_file` in `findings.py`, anything under `src/superclaude/cli/review/decide/`, anything under `.claude/` or `.dev/reflect/`, and no new module or fixture file is created.
- Advisory stays the default. `review verify-citations` gets no new option.
- File groups for later separate commits, so no task may edit a file outside its group: group A is `tests/review/test_review_manifest.py`; group B is `findings_v2.py`, `tests/review/test_review_findings_v2.py` and `tests/review/test_review_cluster.py`; group C is `findings.py` and `tests/review/test_review_verify_citations.py`. The default-output pin (Task 9) lives in group C because it shares a test file with the strict tests; the design put it in the first commit, and the pull request body records that move and offers the owner the choice.
- Base constants (digests and expected console bytes) are captured once, on the untouched tree, by Task 1 and only when its green-base condition holds. They are written into tests as literals and are never regenerated from changed code.
- New strict tests reach the exception class as `fnd.CitationCheckError` through the module object inside the test body and never by a module-level import, so a run on the untouched source fails inside each test and the other tests in the file still run.
- Evidence files keep only summary and failure lines of test runs, never a whole verbose log.
- The rebase onto `origin/integration`, the commits, the push and the pull request are outside these tasks: the run's submission steps do them after Task 10, using the file groups above. After the rebase those steps re-run the three pins G1, G2 and T9 on the rebased tip, and re-capture a constant only when a diff of its inputs (`manifest.py`, `verify_cmd.py`, the fixtures) between the capture base and the new base shows an upstream change, naming that commit.
- The allowed-files check of the submission steps runs on the staged set (`git diff --cached --name-only`, which must be non-empty) before each commit, and `git status --porcelain` lists untracked files; a list of unstaged changes alone is never accepted as that check.
Start sha: 7620ba4394940b567d9bee78f3e616cc759e6bfd
Diff against the start snapshot: git diff --stat <T10 start tree> -- src tests docs scripts (tracked files changed during this task; empty means none):
(end)

git status --porcelain now:
 M src/superclaude/cli/review/findings.py
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_cluster.py
 M tests/review/test_review_findings_v2.py
 M tests/review/test_review_manifest.py
 M tests/review/test_review_verify_citations.py
?? .dev/brainstorms/20261222-034317-decide-engine-module/
?? .dev/decisions/
?? .dev/issues/1041/
?? .dev/reflect/pre-TASK-WF-designSpec-20261222-044656-20261222045300/
?? .dev/reflect/rereview-TASK-WF-designSpecRegen1-20261222-053854-1/
?? .dev/tasks/archive/TASK-WF-designSpec-20261222-044656/
?? .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/

New files of this task:
=== new file: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/final-gate-summary.md
# Final gate (after the last edit of Tasks 2 to 9)

Summary and failure lines only, from runs that happened after the last edit of a source or test file.

- `make sync-dev`: completed (`Templates: 52 files`, `Output styles: 2 files`).
- `make verify-sync`: `✅ All components in sync.`
- `make lint`: `✅ PASS — architecture policy compliant (5 warning(s))`, then `uv run ruff check .` gives `All checks passed!`
- `make test` (full, alone, in the background): `==== 44658 passed, 91 skipped, 8 xfailed, 9 warnings in 3023.77s (0:50:23) =====` and `rc=0`. No test failed.
- `uv run pytest tests/review tests/cli/reflect -q` (the focused run named by the issue's acceptance text): `=========== 2316 passed, 3 skipped, 5 warnings in 140.52s (0:02:20) ============`

Comparison with the base run (`./base-gate-summary.md`, second run, same environment): `44633 passed, 91 skipped, 8 xfailed` before the change and `44658 passed, 91 skipped, 8 xfailed` after it, so the 25 added passes are the new tests and nothing that passed before fails now.

No failing test remains, so no failure needed the clean-copy comparison.

=== new file: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/allowed-files-check.md
# Allowed-files check (recorded after the last edit)

## Reconciled list (design section 8)

- `src/superclaude/cli/review/findings_v2.py`
- `src/superclaude/cli/review/findings.py`
- `tests/review/test_review_findings_v2.py`, `tests/review/test_review_cluster.py`, `tests/review/test_review_verify_citations.py`, `tests/review/test_review_manifest.py`
- the plan package under `.dev/tasks/` (it holds only summary and failure lines of full test runs)
- the brainstorm folder `.dev/brainstorms/20261222-034317-decide-engine-module/`

Never staged: anything under `.dev/issues/`, anything under `.claude/`, any new fixture file.

## `git status --porcelain` after the last edit

```
 M src/superclaude/cli/review/findings.py
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_cluster.py
 M tests/review/test_review_findings_v2.py
 M tests/review/test_review_manifest.py
 M tests/review/test_review_verify_citations.py
?? .dev/brainstorms/20261222-034317-decide-engine-module/
?? .dev/decisions/
?? .dev/issues/1041/
?? .dev/reflect/pre-TASK-WF-designSpec-20261222-044656-20261222045300/
?? .dev/reflect/rereview-TASK-WF-designSpecRegen1-20261222-053854-1/
?? .dev/tasks/archive/TASK-WF-designSpec-20261222-044656/
?? .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/
```

## Comparison with the reconciled list

- On the list: the six tracked files, the brainstorm folder, and the two package folders under `.dev/tasks/` (the new plan package and the archived first plan package, both under the plan package rule).
- Not on the list, and never staged by the submission steps: `.dev/issues/1041/` (the launch prompt forbids it), `.dev/decisions/` (a ledger folder that the session's hooks created, not written by this work), and the two review run folders under `.dev/reflect/` (local run records; the two reports are kept inside the plan package under `./artifacts/reflect-reports/`).
- Nothing under `.claude/` appears. `make sync-dev` writes only the ignored `.claude/` copy and changes no tracked file.

## Against the issue's old allowed-file list

The old list (`findings_v2.py`, `verify_cmd.py`, one new shared module, four test files with scope notes) predates the move of the citation checker into `findings.py`. The same staged output shows `src/superclaude/cli/review/findings.py`, which the old list does not name, and `verify_cmd.py` is not changed. Against the old list the same output therefore does not pass; it passes only against the reconciled list above.

## The staged check

The literal check of REQ-1041005 is `git diff --cached --name-only`. It must list a non-empty set, and the submission steps run it on the staged set before each commit and compare it with the reconciled list. At this point nothing is staged (staging belongs to the submission steps), so no staged output is recorded here and none is claimed.

=== new file: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/pr-body.md
## In plain words

Background: the review engine can now accept a new kind of finding named `decide`, and its shared citation checker has an opt-in strict mode that raises one error listing every citation that does not hold up. The checker stays advisory by default, so `review verify-citations` prints exactly what it printed before.
What each answer does: Merge as it is: both engine edits land together as one pull request. Ask for a split: the `decide` commit moves into its own pull request (it shares no file with the strict-mode commit). Reject the reconciled file list below: the pull request is cut back or split by commit.
Risks: the owner directed this claim in chat but has not recorded approval of the reconciled allowed-file list (see below); the 13 recorded manifests are met by inference, not proved; the pull request is larger than the issue's estimate (see below).

Refs IronbellyOrg/IronClaude#1041

## What changed

Two edits to the review engine, nothing else:

- `src/superclaude/cli/review/findings_v2.py`: `decide` is appended to the lens tuple (the list of accepted kinds), and the refusal text is built from the tuple, so it now reads `lens must be spec, reflect-pre, reflect-post or decide`. No primary-citation role is added: a `decide` finding is grouped by its first citation, as the existing code already does.
- `src/superclaude/cli/review/findings.py`: `check_finding_citations` gets a keyword-only `hard_fail=False`. A strict call computes every row first (so the shared cache is filled as in a default call) and then raises one `CitationCheckError` (a `ValueError`) that carries every failure in citation order: every non-empty flag, every malformed member and an invalid citation list (number 0). The list-shape rule moves into one private helper, `_citation_list_error`, which `check_anchor_or_citations` keeps calling with the same messages. `check_citation_file` and `verify_cmd.py` are not changed, and `review verify-citations` gets no new option.

Tests only otherwise, in four files under `tests/review/`.

## The three file groups and their diff stat

| Group | Files | Lines |
|---|---|---|
| A: manifest guards | `tests/review/test_review_manifest.py` | +94 |
| B: decide lens | `src/superclaude/cli/review/findings_v2.py` (+2 -2), `tests/review/test_review_findings_v2.py` (+27), `tests/review/test_review_cluster.py` (+83) | +112 -2 |
| C: strict mode | `src/superclaude/cli/review/findings.py` (+65 -5), `tests/review/test_review_verify_citations.py` (+245) | +310 -5 |

Total: 6 files, 516 insertions, 7 deletions. About 70 of those lines are source; the rest is tests.

## Departure from the issue's size estimate

The story estimated under 150 changed lines. This change is 516 insertions, because the design asked for guards that stand on literals (stage tuple, default manifest shape, the 13 recorded manifests, byte-identical default output) and a test for every strict-mode case. The source change itself is small; the extra lines are tests.

## Reconciled list of changed files, and the check against it

The reconciled list: the two source files, the four test files, the plan package under `.dev/tasks/` (the plan, its source, its contract, its evidence under `artifacts/`, and the archived first plan), and the brainstorm folder `.dev/brainstorms/20261222-034317-decide-engine-module/`. Never staged: anything under `.dev/issues/`, anything under `.claude/`, any new test data file.

The result of `git status --porcelain` after the last edit, compared with that list, is in `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/allowed-files-check.md`: all six tracked files and the two folders are on the list. The staged check of the acceptance text, `git diff --cached --name-only`, is run before each commit and its non-empty output is compared with the same list.

Against the issue's old allowed-file list (which names `verify_cmd.py` and a new shared module, and predates the move of the checker into `findings.py`) the same output does not pass: it shows `src/superclaude/cli/review/findings.py`. It passes only against the reconciled list.

## Accepted risk

The owner directed the claim in chat ("Claim issue [number], full pipeline and submit"; the number is left out here so that it appears on one line only) but has not recorded approval of the reconciled file list. If the owner rejects it, this pull request is cut back or split by commit.

## One pull request instead of two

The issue describes two pull requests. They are one pull request with three commits here: (1) the guard tests, (2) `decide`, (3) strict mode. Commits 2 and 3 share no file. If the owner wants the lens edit to land alone first (the Decided text below says to land it first), commit 2 moves into its own pull request.

The default-output pin moved: the design put it in the guard commit, but it lives in the same test file as the strict-mode tests, so this change puts it in the strict-mode commit. A shared test file does not force a shared commit, so the owner may ask for it back in the guard commit.

## Decided for this work (from the story)

Quoted from the story's decided text; only the issue number is replaced by `[this issue]` so that the number appears on one line of this body:

> **Decided:** The owner of this story decides at the start and records it in the pull request: [this issue] builds both edits (the owner's go of 2026-12-01 put them here, and the Decide spec says the two engine pull requests go before any Decide code), the Decide plan drops its Tasks 1 and 2 and reuses them; land the one-line lens edit first, then the `hard_fail` switch on the existing shared check.

The rest of the story's block (the questions, and the notes on the later Decide plan, the lens registry, the spec-panel citation gate and the manifest guard) is in this issue's story file under `.dev/iterations/iteration-4/stories/` and changes nothing here.

## Evidence

- Base run before any edit: `make verify-sync` and `make lint` passed; the first full `make test` had 5 failures that were environment faults (three scripts stored as mode 755 were mode 700 in the worktree, and `ruff` was missing from the worktree environment). After `chmod 755` on those scripts and `uv sync --extra dev` the second full run passed: `44633 passed, 91 skipped, 8 xfailed`. No failure was left, so none needed the clean-copy comparison. Detail: `./artifacts/base-gate-summary.md` in the plan package.
- The new tests fail on the untouched source and pass after the change (each on a clean copy of the branch head, with only the test file replaced):
  - `artifacts/t4-base-fail.md`: the three `decide` validation tests fail (the lens is refused); the other 97 tests of the file pass.
  - `artifacts/t5-base-fail.md`: the parsed-block test fails at parsing; the characterization test passes there, as intended.
  - `artifacts/t8-base-fail.md`: the 13 strict-mode tests fail inside their own bodies (`AttributeError` or `TypeError`); the other tests of the file, and the characterization test, pass.
  - `artifacts/t9-base-pass.md`: the default-output pin passes on the untouched source, with literals captured before any edit (`artifacts/base-constants.md`).
- Final gate, after the last edit (`artifacts/final-gate-summary.md`):
  - `make verify-sync`: `✅ All components in sync.`
  - `make lint`: `All checks passed!`
  - `make test`: `44658 passed, 91 skipped, 8 xfailed, 9 warnings in 3023.77s (0:50:23)`
  - `uv run pytest tests/review tests/cli/reflect -q`: `2316 passed, 3 skipped, 5 warnings in 140.52s (0:02:20)`
- Plan review: the first plan had 6 blocking review findings (the plan package keeps the reports in `artifacts/reflect-reports/`); the plan was regenerated and the re-review confirmed all six are gone.

## The 13 recorded manifests (inferred)

The guard test reads 13 named recorded runs under `.dev/reflect/` and checks that each manifest validates and holds exactly the nine known stages. The 13 are the published runs that the shadow-exit rule selects (13 of 31 tracked manifests). That these are the same 13 that the original spec meant is inferred: no file lists them by name. This is why the pull request carries `Refs` only: it does not claim the whole issue is done.

## Corrections and open points

- The design's test table first listed nine valid citations as returning an empty list in a default call. A default call returns one row per citation (nine); the design copy and the plan were corrected before the test was written.
- Open review point: the story's words name `check_citation_file`, while the switch sits on `check_finding_citations`, because only that function knows the citation number a failure report needs. `check_citation_file` is unchanged and stays the single holder of the path, range and quote rules.
- Known and recorded, not changed here: a path with a NUL byte makes a default call raise a plain `ValueError`, and an int `citations` value raises `TypeError` in a default call (the block parser refuses such a finding first).

## What is left for the owner

- Approve or reject the reconciled file list, and say whether the lens commit should be its own pull request.
- Say whether the default-output pin stays in the strict-mode commit or moves back to the guard commit.
- The reflect run folders under `.dev/reflect/` and the hook-written `.dev/decisions/` folder are not part of this pull request.

This pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, against `IronbellyOrg/IronClaude` (base `integration`); the returned URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`. It is never merged by the author.

Recorded runs this evidence quotes (read them from disk): .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/base-gate-summary.md, base-constants.md, t4-base-fail.md, t5-base-fail.md, t8-base-fail.md, t9-base-pass.md.
Full-run log summary (last lines of the final make test run, kept outside the repository): ==== 44658 passed, 91 skipped, 8 xfailed, 9 warnings in 3023.77s (0:50:23) ===== / rc=0
make verify-sync -> ✅ All components in sync.; make lint -> All checks passed!; focused run -> 2316 passed, 3 skipped, 5 warnings in 140.52s (0:02:20)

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
