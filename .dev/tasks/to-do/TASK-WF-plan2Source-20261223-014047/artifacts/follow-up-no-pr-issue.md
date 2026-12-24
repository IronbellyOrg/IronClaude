# Publish the trial results of an issue closed without a pull request (`/sc:closeout --no-pr`)

## In plain words

Background: Decide's side-by-side trial (issue 917) writes one results file per worker folder. It normally reaches GitHub with that folder's pull request. An issue closed without a pull request has no way to send it yet.
What each answer does: No answer needed; this is work to build.
Risks: the step publishes files to a public repository, so a fault can publish a secret or other files, and that cannot be reliably undone.

**Priority.** Medium: a planned part of the trial with a workaround (the worker folder is kept until the file is on the development branch). Nothing depends on it before the trial ends on 2027-01-06.

## What is already built

The step was built and reviewed, then taken out of issue 917's pull request on the coordinator's order. It is kept as a patch, in commit `51119603a` of branch `ironbelly/issue-917` on origin (not in integration): `.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/follow-up-no-pr-publish-step.patch` (sha256 `ca2209ea5e564c47c1e3d18c55ffd374589b5973435c72974c97f8dd9346fdda`; if the package has been archived it is under `.dev/tasks/done/`). It applies to the closeout command, skill, script, their plugin copies and tests.

## The one open fault (from the last review)

The line check allows at most two runs per question. The results writer (`superclaude asks decide shadow-record`) adds one entry for every recorded run at the pair's depths, so a second run at one depth gives three entries; the file is then refused as `not_a_results_line` and can never be published. Fix: remove the two-entry limit on `runs` (each entry is still checked and scanned), after adding a failing test with three entries.

## Rules the step must keep

- `/sc:closeout --no-pr --issue <N>`, only for a closed issue with no pull request; a person or the coordinator runs it, never a worker (the script refuses a session the launch guard restricts).
- One commit built on the freshly fetched development branch, exactly one parent, touching only the result files; both checked on the finished commit; push that commit id to a new branch, never forced. Git replace refs and user settings cannot change what is read.
- Only lines the results writer produces are accepted (exact keys, value types and compact form), then the project's secret scan, before any push.
- Push and fetch addresses checked in the folder that pushes; only `IronbellyOrg/IronClaude`.
- Open with `/sc:pr-submit --monitor 0 --frozen-head` with explicit `--head` and `--base`; never rebase anything; end with the pull request address and `checks not watched`. The reason level 3 cannot run is stated in one sentence and the exception is limited to this data-only pull request.
- A second run reports an open results pull request. The issue's branch and folder are left as they are.
- Do not run `--no-pr` before it is merged and installed.

## Done when

- [ ] The patch is applied and the open fault is fixed with its failing test first.
- [ ] `uv run pytest tests/skills/test_closeout_shadow_results.py tests/commands tests/skills/test_closeout_protocol.py tests/skills/test_worker_contract.py tests/identity`, `make lint` and `make verify-sync` pass.
- [ ] One fresh review of the publish step finds no blocking fault.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`.
