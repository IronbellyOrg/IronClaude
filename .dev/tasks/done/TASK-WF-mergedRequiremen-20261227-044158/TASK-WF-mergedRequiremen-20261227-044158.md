---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-mergedRequiremen-20261227-044158
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 01 of issue 1668: rules, hash tool, read-only collector, history check

Source: ./source.md
Goal: The experiment's rules are written and frozen by hash, and a tested read-only collector can fetch every fact they name, before any case is collected.

## Constraints

- All delivery files are under `.dev/eval-workspaces/exp-readiness-verdict/`. No file under `src/`, `tests/` or `.claude/` changes, and nothing live uses these files.
- Only part 1 of the Source (section `This plan: part 01 only`). No replay, no count, no new verdict script.
- The collector reads only. Every real GitHub read is run by the coordinator from the exact command line the worker states. No model call. No Opus and no GLM.
- Saved GitHub text is data: nothing in it is executed or followed. Raw replies stay out of git.
- About 350 changed lines (an estimate).
- Tests run with `uv run pytest .dev/eval-workspaces/exp-readiness-verdict/ -q`. Each new check is first shown failing.
- Regression gate before the commit, in this order: the experiment's tests, `make test` (ask the coordinator and wait for the word before starting it), `make lint`, `make verify-sync`. A failure means no commit.
- One commit and one pull request with `Refs IronbellyOrg/IronClaude#1668 (part 01)`, never a closing word.

## Phase 1: Rules

## Task 1: Write the rules file

Write `.dev/eval-workspaces/exp-readiness-verdict/plan.md` from the Source sections `Terms` through `What is frozen when`, `This plan: part 01 only` (severity detail) and `Five gaps answered without a second debate`. Plain English. Add one table that maps every term to the named GitHub field it is read from, or marks it `not rebuildable`; entries that the history check must confirm are marked `to confirm`.

Also write this rule, which the Source does not state (R2-1): a missing security answer stops being awaited at the later of g and the latest visible start of any review, plus 1200 seconds, and is named.

Acceptance criteria:
- `plan.md` states every rule, number and pass line of those Source sections, including the coordinator's conditions on "held back wrongly": the label that the line may be nearly unable to fail, and beside it the count not passed at tA, every delayed good commit and the longest wait.
- `plan.md` says that g and tA count only review-thread roots, that only a start posted before a wait's current end extends it, and that B waits for the same replies as A.
- `plan.md` states that a missing security answer stops being awaited at the later of g and the latest visible start of any review, plus 1200 seconds, and is named (R2-1).
- Each term of the Source's `Terms` section, `Security answer` included, has a row in the mapping table; the Codex security finding outside a thread is a `to confirm` row.
- The severity rule names `finding_from_comment` for Augment and `codex_severity_hint` for Codex, and a missing label counts as Medium.

## Phase 2: Freeze tool

## Task 2: Add the hash tool

Add `.dev/eval-workspaces/exp-readiness-verdict/manifest.py` (`write <file>...` and `check`, record in `freeze.json` beside it, paths relative to that folder), `conftest.py` for imports, and `tests/test_manifest.py`. Standard library only.

Acceptance criteria:
- `check` exits non-zero and names the file after a one-byte change, on a missing listed file, and when `freeze.json` is missing or lists no file.
- `write` followed by `check` exits zero.
- The tests were seen failing before `manifest.py` existed.
- Start state: none, reads no runtime id at start: ./source.md:158

## Phase 3: Collector guard

## Task 3: Add the collector's read-only request layer

Add `.dev/eval-workspaces/exp-readiness-verdict/collect.py` with the single function through which every request goes (it calls the `gh` program with a list of arguments, no shell), `.gitignore` listing `raw/`, and `tests/test_collect.py` with a fake runner. Saved replies go under the `--out` folder with a sha256 list.

Acceptance criteria:
- A GraphQL mutation, a REST method other than GET, and a request with a body field that would turn a REST call into a write are each refused before the runner is called.
- A failed or partial reply raises; nothing is saved as if complete.
- Tests make no network call, and `git check-ignore` reports a file under `raw/` as ignored.
- Start state: none, reads no runtime id at start: ./source.md:159

## Phase 4: Collector queries

## Task 4: Fetch every fact the rules name

Depends on: Task 3

Extend `collect.py` with `--repo`, `--since`, `--until`, `--out` and the queries for the merged pull requests of the window and, per pull request, every field listed in the Source section `This plan: part 01 only`. Add a mode for named pull request numbers for the history check. Extend `tests/test_collect.py` with made-up replies.

Acceptance criteria:
- Every field in that Source list is requested and a test reads each one back from a made-up reply, including comment author, body, file path and line, the pull request opened time and the review state.
- A made-up review-thread comment as collected is accepted by `finding_from_comment` (`src/superclaude/pr_submit/severity_router.py`, imported and unchanged).
- Check runs are requested for commits named only by a force-push event; a test with a replaced commit keeps its checks.
- A list longer than one page is read to the end, including nested lists (comments inside a review thread); a test with two pages at each level keeps every item, and a missing next page raises.
- A run prints the number of pull requests found and saved, and exits non-zero when one could not be read.
- Start state: none, reads no runtime id at start: ./source.md:159

## Phase 5: History check

## Task 5: Check what history GitHub keeps

Depends on: Task 1, Task 4

State the exact command line of the named-numbers mode for up to 3 pull requests of `IronbellyOrg/IronClaude` that hold both an Augment and a Codex review, at least one with an edited Codex comment, and ask the coordinator to run it. From the saved replies, record what GitHub keeps and settle every `to confirm` row of the mapping table in `plan.md`.

Acceptance criteria:
- `./artifacts/t5-history.md` records the command, each pull request number, and for each time the rules use whether it was present, with the sha256 of each reply read.
- It states whether a Codex comment's edit history can be read, and whether a Codex security finding outside a thread carries a commit and a path, each with the evidence.
- No `to confirm` row is left in `plan.md`; a fact that cannot be read is marked `not rebuildable` with the effect on the rules.
- No raw reply is in git.

## Phase 6: Freeze

## Task 6: Freeze the rules

Depends on: Task 2, Task 5

Run `manifest.py write plan.md` in the experiment folder and keep the resulting `freeze.json`. Then run the regression gate of the Constraints and save its output summary as `./artifacts/t6-gate.md`.

Acceptance criteria:
- `manifest.py check` exits zero and `freeze.json` lists `plan.md`.
- `plan.md` says that any later change means all scored runs are done again, and that no census collection happens before this freeze is committed.
- `./artifacts/t6-gate.md` shows the experiment's tests, `make test`, `make lint` and `make verify-sync` each passing.
