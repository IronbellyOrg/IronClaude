# Summary: #772 [FEATURE] Stage flow through the watcher: moving between Research, Spec, Plan and Debug, what Pipeline Full means, and a build step

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/772
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 16 hours (design and owner answers are done; what is left is text fixes in about 10 files, one new check module with a CLI verb, and tests)
- spec-route: design — the brainstorm and design already exist (PR #1059) and the owner answered (a) to (d); the next step is a plan from the existing design spec, not a new brainstorm.

## What the issue asks for

The issue asked the owner four questions about stage chaining, a build step, a code check of stage claims, and the meaning of Pipeline Full, and asked to fix texts that say moving the Status back relaunches a claimed issue and a wording conflict in the launch prompt. The owner answered (a) to (d) on 2 Dec 2026 (design section 10), and PR #1059 merged the brainstorm and the design. No code, prompt, template or test has changed yet.

What remains to deliver:

1. Relaunch sentence, one line in four places, with the line from design spec 6.3: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:27`, `src/superclaude/core/WORKER-CONTRACT.md:395` (the first check wrongly said this one was already clean), `docs/designs/issue-watcher-status-pipelines.md:81` and `:95`. Update `tests/issue_pipeline/test_brief.py` and `tests/skills/test_worker_contract.py`; add a test that "move the Status back to an allowed value" appears in none of the four files. Edit `WORKER-CONTRACT.md` at its source, then `make sync-dev`.
2. One description of Full (design spec 6.1), put in five files: `src/superclaude/skills/sc-issue-protocol/SKILL.md:17`, the `--pipeline` row of `src/superclaude/commands/issue.md:16`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `refs/claim.md` Wave 5 step 3, and `docs/designs/issue-watcher-status-pipelines.md` (table row at line 19, the Ready row at line 24, and section 14.4). Owner answer S18 also names `docs/designs/sc-issue-command.md:44`. Remove "one local commit" and "also implements, no commit or push" everywhere. State the manual versus watcher difference once. The other five out-of-date sentences go to #774.
3. Launch prompt (design spec 6.2 and 6.5): in `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` rewrite the Worktree wait paragraph and the plan exception (lines 35-37) so plan prints no wait line, and change "stage nothing" at line 40 to "stage nothing yourself; the commands you run may stage `.dev/tasks/`". Fix the matching final-output text in `refs/claim.md`, `docs/user-guide/commands.md:338` and `docs/designs/sc-issue-claim-pipeline-flag.md:232`. Add a Worktree-with-Plan render test.
4. Design section 14.4 sentence (D11) reworded so it agrees with the coordinator's continuation of a person's move.
5. The stage-claim check (D1 to D8 of the design spec): new `src/superclaude/cli/issue_pipeline/stage_steps.py` (`STAGE_CHAINS`, `check_next_steps`, six reasons plus `next-steps-missing` and `next-steps-unreadable`); new `steps-check` verb in `src/superclaude/cli/issue_pipeline/cli.py` that prints `ok sha256=<hex>` or `refused:<reason>`; callers in `refs/claim.md` Wave 5 step 4b (repair once, then `W-NEXT-STEPS-INVALID` and a blocked handoff), the coordinator H2 check and level-none adoption in `WORKER-CONTRACT.md`; `continue.md` guard in Wave 8 (D6); final-output text for a blocked claim. Per the owner answer S10, at Pipeline None a bad step list is reported and does not block the start. No change to `cycle.py`, `record.py`, `launch.py`, `END_STATUS`, `STAGE_MOVES` or `orca_worktree.py`.
6. Tests per design spec section 7: new `tests/issue_pipeline/test_stage_steps.py` and `tests/issue_pipeline/test_steps_check_cli.py`; extend `tests/skills/test_issue_protocol.py` (table equals `chains.md`, Full sentence identical in five files, Wave 5 names `steps-check`) and `tests/skills/test_worker_contract.py`. Gate: `uv run pytest`, `make lint`, `make sync-dev`, `make verify-sync`.
7. The two UNVERIFIED items of Problem 2 (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED unless the owner checks them; Full is not called verified end to end before the owner checks it on a real issue.

Out of scope, by the owner answers: Full Submit through the coordinator stays refused until amendment A5 (its text was not found in the repository); the ship gate (open since PR #851) is not changed.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` | The design: decisions D1 to D11, text for every fix, test table |
| `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` | The merged requirements (R-D1 Full sentence, R-T1 relaunch line) |
| `src/superclaude/cli/issue_pipeline/stage_steps.py` | New: chain table and check function (does not exist yet) |
| `src/superclaude/cli/issue_pipeline/cli.py` | New `steps-check` verb beside `handoff-create` |
| `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` | Line 27: relaunch sentence |
| `src/superclaude/core/WORKER-CONTRACT.md` | Line 395 relaunch sentence; H2 and level none sentences to add |
| `docs/designs/issue-watcher-status-pipelines.md` | Lines 19, 24, 81, 95 and section 14.4 |
| `src/superclaude/commands/issue.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `docs/designs/sc-issue-command.md` | The "also implements" sentence |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `refs/chains.md` | Wave 5, Wave 8, final output; chain table |
| `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `templates/next-steps.md` | Worktree and Plan wording; "stage nothing" |
| `tests/issue_pipeline/test_brief.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_issue_protocol.py` | Tests that pin the current wording |
| `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py` | Facts the texts must match; not changed |

Plan sources: for `/sc:reflect --mode pre`, use `--spec .dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` (merged requirements in the same folder as secondary context). No tasklist plan exists for this issue: no `.dev/tasks/` package for 772 was found, so the next step is `/sc:workflow` on the design spec.

## Analysis

- `.dev/issues/772/analysis/analyze-issue_watch.md` (from the 2 Dec 2026 claim; this re-claim was told to leave other files in the folder untouched, so the deep analysis was not re-run. The design spec's own grounding section and the evidence in `accuracy-check.md` supersede it where they differ, notably that `WORKER-CONTRACT.md:395` still has the relaunch sentence.)
