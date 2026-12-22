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
