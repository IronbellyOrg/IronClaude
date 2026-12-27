Issue 1671, part 05, one change request: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, build `ftd/freeze.py` (freeze, verify, write the marker, the launch-start check and the marker listing) with a command entry file, with no model call. Scope and acceptance: @.dev/issues/1671/sub-issues/05-freeze-verify-marker.md ; rules: FR-22, FR-23, FR-24 (the comparison only), FR-37 of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md and deliverable 5 of its section 6; layout: sections 2 to 6 of @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md ; pattern, followed and not called: `src/superclaude/cli/review/grader_eval/freeze.py`; known limits: the last two sections of the folder's LEFT-OUT-RULES.md.

## Fixed by part 04 (merged, pull requests 2009 and 2021)

- The scorer reads `study` and `root_hash`, two texts, from the freeze file and ignores other keys (plan decision P1). The freeze file keeps these names and writes no key twice.
- A marker is `markers/<study name>.json` with a `study` key (P2). The scorer's `ftd/score.py` already reads markers and takes each outcome from the last line of the study's result file; do not count the same thing twice: the listing and the scorer use one function.
- A check record has the format `ftd-check/1` in `ftd/formats.py`: study, root hash, moment, passed, first differing file.

## Scope of this plan

- In: `ftd/freeze.py`, its command, its tests on made-up file sets (also a made-up git repository for the committed-marker check), README and LEFT-OUT-RULES lines, the checks of the whole change.
- Not in: any model call, the runner (part 10), the analysis plan, the pass-rule file, the arms file, markers and the real freeze (part 11), real cases, any change under `src/`.
- Name every point the documents leave open as a plan decision for the coordinator. SPEC.md wins over DESIGN.md. Open points seen so far: which files make the frozen set while the runner does not exist and how the imported `src/superclaude/` files are found; how files are ordered and combined into the root hash; what "committed" means for the marker (and for the freeze file); what counts as a scored row and as a launch record; added or removed files inside a frozen folder; symbolic links and paths that leave the repository; the result folder layout the listing reads.
- No model name in code or tests. No network. Under 1,500 counted changed lines, without `.dev/tasks`.
- A part is named "issue 1671, part NN". No task creates a GitHub issue. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 05)" and uses no closing word.
- Checks: the experiment folder's tests, `make lint`, `make verify-sync`, ruff on the folder. The part's text asks for `make test`; it is not run locally: the coordinator said the hosted checks are the full gate (msg_ecaebc9d578e).
- Nothing under `.claude/` and nothing under `.dev/issues/` is ever staged. The plan makes no commit, push or pull request.
