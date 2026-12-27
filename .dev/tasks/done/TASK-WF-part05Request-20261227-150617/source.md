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

## Blocking findings the new plan must fix

From the review of the first plan (.dev/reflect/coordinator-part05Request-20261227145819/REPORT.md).

B1. Blocking (Safety): verify takes no study or root hash, so a later freeze under another name replaces `plan/freeze.json` and an earlier study's verify passes on changed input (SPEC.md:184). Fix: verify takes the expected study and root hash and returns passed, first differing file and root hash.

B2. Blocking (Safety): a linked folder under `cases/scored/` or `prompts/` is silently left out. Fix: refuse any link among the entries of a frozen folder or in any parent of a frozen path, at freeze and verify.

B3. Blocking (Safety): a committed marker deleted on disk can be replaced (SPEC.md:186). Fix: also refuse a freeze when the marker exists anywhere in git history.

B4. Blocking (Missing): `from package import module` can leave the module out of the fingerprints. Fix: include `package/module.py` or `package/module/__init__.py` when it exists.

Medium: M1 verify may crash on a broken file instead of naming it (compare recorded files first). M2 the proxy may load a downloaded model list from the user's cache (known limit, for part 10). M3 nothing checks that Python loads the repository's `superclaude` (the start check does). M4 the marker may be half written (temporary file, then `os.link`). M5 the listing reads result files from disk, not the committed copy SPEC.md names (kept from part 04, for the coordinator to approve).

Notes: `main` takes the repository and experiment folders; part 11 runs the case checker before the freeze; the reader's input error class must be caught by the scorer.

## Revision 1

- Replaces package: TASK-WF-part05Request-20261227-150141 (archived under .dev/tasks/archive/TASK-WF-part05Request-20261227-150141/)
- Review report: .dev/reflect/coordinator-part05Request-20261227145819/rereview-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part05Request-20261227-150438 (archived under .dev/tasks/archive/TASK-WF-part05Request-20261227-150438/)
- Review report: .dev/reflect/coordinator-part05Request-20261227145819/rereview-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
