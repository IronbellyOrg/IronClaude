# [FEATURE] Release-prep should nest post-release so the release docs are updated before the merge, with no tag needed

## Issue body

## Feature Summary

Make `/sc:release-prep`, the release preparation command, nest `/sc:post-release`, the documentation and install update command, so a release's documentation is updated before the release is merged. Remove post-release's need for an existing release tag. Keep the change minimal and surgical.

## Problem Statement

The owner asks: "it is named post release but doesnt it update documentation files around the release? if so wouldnt that be done as part of the release before merged to master?"

VERIFIED: `src/superclaude/commands/post-release.md` requires an existing tag. Its protocol, `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, stops without one and scans the tagged commit. Step 6 of `docs/developer-guide/release-procedure.md` tells the maintainer to run it only after the tag exists and a person has merged `master` back into `integration`.

VERIFIED: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` allows exactly five preparation files and forbids running post-release. These files cover the version, changelog, release notes and generated retire data, not the wider documentation update.

INFERRED: Under that order, documentation changes from the later update cannot be part of the already tagged release. Moving the update into preparation lets the maintainer include them before release promotion.

## User Story

As the release owner, I want release-prep to use post-release before the release is merged, so that the tagged release carries current user docs, technical docs and install and deploy instructions.

## Proposed Solution

Use the owner's requested direction: "release-prep should use post-release". Nest the existing update work instead of building a second documentation updater.

- Replace the required release tag with an explicit, reproducible code anchor, such as the preparation branch's commit or the `integration` commit after the version bump. Brainstorm and design must choose the anchor and explain what each workstream can and cannot prove before a tag exists.
- Keep prep a thin command around the read-only `scripts/release_prep.py`. Identify which prep steps and checks stay, which overlap the update, and what is cut.
- Decide whether post-release remains a standalone command and what work, if any, still follows the tag.
- Decide how documentation changes reach `integration` before a person merges the release into `master`: the same prep pull request, or another commit or pull request before promotion.
- Update Step 2 and Step 6 of the release procedure. Coordinate the handoffs with `/sc:release`, the release promotion command requested in issue 1269, and `/sc:release-testing`, the candidate testing command tracked in issue 1267. Do not duplicate the existing install proof.
- Reference nested skills only through shared skill parameters with default values. Do not fix another skill's name into the protocol or describe its internals. Reuse existing skills and scripts for each role.

The first run stops after the issue, claim, brainstorm and design. It builds nothing and must not block the owner's upcoming 6.4.0 prep run with the current command.

## Acceptance Criteria

- [ ] Release-prep invokes the existing update work before a person merges the release pull request. The resulting docs reach `integration` in time to ship with the release.
- [ ] A version without a release tag is accepted with the chosen code anchor. The report records the exact commit scanned and distinguishes candidate evidence from anything that still requires a published tag.
- [ ] User docs, technical docs and install and deploy scripts are covered. Real install evidence is retained or reused only when it proves the chosen candidate; a dry run or a missing transcript is not presented as a real install pass.
- [ ] The design lists what stays, changes or is cut in prep, including its script checks. It decides the standalone command's future, any remaining after-tag work and how the documentation commits or pull requests land.
- [ ] The design covers Step 2 and Step 6 and the handoffs to release and release-testing, without duplicating `docs/testing/release/e2e-install.sh`, the shared install and upgrade check.
- [ ] The post-release skill is at most 127 lines, its command is about 100 lines and the prep skill is at most 80 lines. Nested skill choices use shared parameters with defaults, not fixed names or copied internals.
- [ ] The initial work produces the issue, claim, brainstorm and design only. No implementation or real release run is performed, and the current 6.4.0 preparation remains available.
- [ ] When implementation is separately requested, the focused tests and regression gates in Test plan pass, including a test that fails on the current tag-only behavior.

## Out of Scope

- Building the feature in the first run, or running release preparation, testing, tagging or publication as part of filing and designing it.
- Blocking or changing the owner's imminent 6.4.0 run with the current prep.
- Replacing existing skills or creating another install-proof script.
- Moving or rewriting an existing release tag, bypassing review or merging on the owner's behalf.
- Editing or staging generated `.claude/` copies as source changes, or changing historical release evidence.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` and `src/superclaude/commands/release-prep.md` currently restrict edits to five files and forbid the post-release call. Their boundaries and handoff need coordinated changes.
- VERIFIED: `scripts/release_prep.py` reads state and runs eight checks. Its changed-file check accepts the fixed prep paths and a release-notes path, but treats other tracked changes as unrelated. INFERRED: nested documentation edits need a bounded landing and resume policy, not a blanket acceptance of dirty files.
- VERIFIED: `src/superclaude/skills/sc-post-release-protocol/SKILL.md` requires a tag in Wave 0 and reads that tag in Wave 1. Its existing sections cover user docs, technical docs, real install evidence, reports and manifests. The main file currently exceeds the requested 127-line limit.
- VERIFIED: `src/superclaude/commands/post-release.md`, the user interface, also requires an existing tag. The protocol's `refs/additive-diff.md`, the instructions for updating only changed material, compares tags; `templates/post-release-manifest.json`, its saved coverage record, stores a tag; `templates/post-release-report.md`, its report form, asks for version and tag. INFERRED: removing the tag prerequisite must account for these records and repeat runs, not just remove the first stop.
- VERIFIED: `docs/developer-guide/release-procedure.md` separates preparation in Step 2 from after-tag updates in Step 6. `.github/branch-roles.conf`, the branch mapping, names `integration` for development, `staging` for candidate tests and `master` for releases. A person controls the release merges.
- VERIFIED: `docs/testing/release/e2e-install.sh` already accepts a candidate commit or tag and can use a local archive for an unpublished commit. `tests/skills/test_release_testing_e2e_install.py` checks the shared runner with stand-in programs. UNVERIFIED: no real candidate install was run during this drafting pass; these tests are not proof of one.
- VERIFIED: `tests/release_prep/test_check.py`, `test_propose.py` and `test_script_rules.py` in the same folder cover checks, refusal and resume behavior, and read-only script rules. `tests/skills/test_release_prep_protocol.py` pins the five-path staging line and currently allowed nested calls; `tests/commands/test_release_prep_command.py` pins matching command and skill boundaries.
- VERIFIED: `tests/skills/test_post_release_base_branch.py` pins exact tag resolution, tag-based baselines and removal of the old before-tag route. `tests/docs/test_release_procedure.py` pins the current Step 6 commands. These checks must change deliberately with the new contract.
- UNVERIFIED: a source command for `/sc:release` was not found by the targeted lookup of `src/superclaude/commands/release.md`. Coordinate its planned handoff through issue 1269 rather than assume an implementation exists.

## Related Issues/PRs

- [IronbellyOrg/IronClaude#1321](https://github.com/IronbellyOrg/IronClaude/issues/1321), release-prep (CLOSED): the existing preparation work this feature extends; named by the owner.
- [IronbellyOrg/IronClaude#1270](https://github.com/IronbellyOrg/IronClaude/issues/1270), post-release update (CLOSED): the existing update work to reuse; named by the owner.
- [IronbellyOrg/IronClaude#1269](https://github.com/IronbellyOrg/IronClaude/issues/1269), `/sc:release` (OPEN): coordinate the planned release handoff and what remains after tagging.
- [IronbellyOrg/IronClaude#1267](https://github.com/IronbellyOrg/IronClaude/issues/1267), release-testing (OPEN): coordinate candidate evidence and reuse the existing install proof.
- [IronbellyOrg/IronClaude#429](https://github.com/IronbellyOrg/IronClaude/issues/429), the owner's related tracking issue (OPEN): context named by the owner; the precise shared work is Not known yet.
- Related [IronbellyOrg/IronClaude#571](https://github.com/IronbellyOrg/IronClaude/issues/571), the 6.0.0 release plan (CLOSED): historical documentation and install-check context, not a request to move the update before tagging. This is the Related ruling from the related-issue check.

Issue states come from the supplied scout; relationships come from the owner's description and the related-issue ruling. No blocking dependency is asserted.

## Priority

Medium: planned feature, which is the Medium trigger in the issue priority rules; the owner can use the current prep for 6.4.0.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Every pull request for this feature opens directly against `integration`, not `staging` or `master`. This does not change the person's separate release-promotion process.

Allowed files: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `scripts/release_prep.py`, `src/superclaude/commands/release-prep.md`, `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its existing `refs/` and `templates/`, `src/superclaude/commands/post-release.md`, `docs/developer-guide/release-procedure.md`, `tests/release_prep/*.py`, `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_post_release_base_branch.py`, `tests/commands/test_release_prep_command.py` and `tests/docs/test_release_procedure.py`. The release-testing protocol and its shared install runner are read-only dependencies for this proposed scope. Assumption: keep the implementation diff under 800 changed lines, including tests and any redistribution into existing reference files; design must validate that estimate. Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3 --base integration`. The first run stops after design. Workflow, implementation and pull request submission are later work, only when separately requested.

Steps, in order:

- Step 1: Brainstorm the smallest nesting contract using the two skills, commands, script checks and release page. List what is cut and compare candidate anchors and landing choices without choosing them by assumption.
- Step 2: Design the shared parameters and defaults, exact scanned commit, saved coverage records, standalone behavior and remaining after-tag work. Review the existing incremental-update instructions and templates. Compare the existing release-testing install evidence before adding any install work. Record handoff changes for issues 1269 and 1267. Stop here in the first run.
- Step 3: If implementation is requested later, write a checked workflow for the allowed files and tests. Keep prep thin and the script read-only. Change only the restrictions and checks that conflict with the approved nesting contract, and use existing reference files to keep the main skills within the owner's size limits.
- Step 4: Implement the checked workflow, update the tests and Step 2 and Step 6 together, and run the gates below. Submit the feature pull request directly to `integration` through the required monitor. Leave merges and actual release promotion to the owner.

Drawback: preparation will include a wider documentation review, and candidate evidence cannot prove that a not-yet-published tag is installable. Rollback: revert the feature changes through a pull request into `integration`, restore the prior prep and after-tag contracts together, and leave existing tags and historical evidence untouched.

## Test plan

These are proposed checks for later implementation, not results from this filing pass. Assumption: use the existing text-contract tests and fake-state script tests for automation, plus a separately authorized live candidate check for actual nesting and install evidence.

- Tests to add or change: in `tests/skills/test_release_prep_protocol.py`, require the update call through a shared default parameter before prep completion. This test must fail on today's protocol, which forbids the call. In `tests/skills/test_post_release_base_branch.py`, replace the tag-only requirement with checks for the approved no-tag anchor, exact commit reporting, invalid-anchor refusal and prior tagged-manifest handling. Keep safeguards for tagged runs if the design retains that interface.
- Tests to add or change: in `tests/release_prep/`, cover the approved documentation landing and repeat-run rules, unrelated-change refusal, all retained check failures and read-only execution. In `tests/commands/test_release_prep_command.py` and `tests/docs/test_release_procedure.py`, check matching interfaces and the revised Step 2 and Step 6 order. Add size checks for the requested skill limits without weakening unrelated checks.
- Regression gate:
  - [ ] `uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/skills/test_post_release_base_branch.py tests/commands/test_release_prep_command.py tests/docs/test_release_procedure.py -v` passes the new and retained focused checks.
  - [ ] `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` keeps the existing install-runner tests passing; report skips, and do not call this a real install proof.
  - [ ] `make test` passes the full suite.
  - [ ] `make lint` passes code and architecture checks.
  - [ ] `make sync-dev` refreshes the generated development copies, then `make verify-sync` reports no drift. Do not stage those generated copies.
  - [ ] `make verify-deps` and `make lint-architecture` both pass.
- How a reviewer verifies:
  - [ ] After separate authorization, run `/sc:release-prep X.Y.Z` in a disposable candidate session, substituting a valid untagged test version. Confirm the nested update completes before the prep stop, the report identifies the selected commit, and the chosen landing route includes the docs before release promotion. Do not use the owner's imminent 6.4.0 run as this experiment.
  - [ ] Use `bash docs/testing/release/e2e-install.sh --scenario U1 --candidate <candidate-sha> --dry-run`, substituting the selected commit, to inspect the existing fresh-install route without performing an install. A dry run is not install evidence. Review the real release-testing transcript for that candidate, or record the missing proof honestly; do not build a duplicate runner or claim a published-tag install before publication.
  - [ ] `git diff --check` passes. `git diff --stat` stays within the agreed estimate. `git diff --cached --name-only` lists only the allowed implementation files and the required `.dev/tasks/` workflow records, with no generated `.claude/` files or historical evidence changes. Tests, lint and sync checks above pass.

[masked line]

## Comments

(none)

## Merged pull requests

(none)

## Commits

(none)
