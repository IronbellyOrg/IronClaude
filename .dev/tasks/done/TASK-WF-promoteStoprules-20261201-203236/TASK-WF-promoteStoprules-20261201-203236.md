---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-promoteStoprules-20261201-203236
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Promote the Stoprule spec-panel variant (issue 877, change set 1 of 2)

Source: ./source.md
Goal: The approved Stoprule variant (command, protocol skill, grader agent, frozen rubric, canaries, the 2,050-line `stoprule.py`, design documents, fixtures and two tests) is committed to the repository on branch `clayphi/issue-877-promote` as exactly the manifest rows of `.dev/research/spec-panel-variants-877/findings.md` (section "Stoprule promotion manifest" rows 1 to 16, and "Promotion manifests" mirror rows M1 to M6), every copied test passes, and no file outside those rows changes.

## Constraints

- Scope is the 22 paths of the manifest and nothing else: rows 1 to 16 and mirror rows M1 to M6. Do not edit `src/superclaude/commands/spec-panel.md`, `plugins/superclaude/commands/spec-panel.md`, any Diffgate, Ledger, Ponytail or Armb file, or any other test or doc. A test that fails because of a file outside the rows is a hard blocker: write it to `.dev/issues/877/blocker.md` and stop; never mark a failing check invalid.
- The archive source prefix is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/` (written below as the archive). The command source is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md`. Every NEW row: compare the source sha256 with the manifest value before copying, copy with `cp` (byte-identical), compare the target sha256 again after. A mismatch before the copy stops the task.
- Owner decisions already taken (findings, "Decisions asked of the owner", recommended answers): keep-and-commit with `stoprule.py` kept whole; the #520 conflict accepted with the #549 plan owner as owner and "stoprule's report maps to `review-ledger/1`" as end condition (write the statement to `./artifacts/pr-body.md` for use as the pull request body, in no frozen file); hard-gate text merged hunk by hunk, with the hard-gate part of hunk 4 not copied; design documents under `docs/designs/`; #877 merges before #734; the inherited `src/superclaude/examples/release-spec-template.md` path in the command stays as it is.
- Do not add `## Unattended mode`, `--unattended` or `--report-dir` anywhere (that is issue 734). The command keeps its one disclaimer line that the variant does not accept `--unattended`.
- Never stage anything under `.claude/` (output of `make sync-dev`, gitignored); stage `.dev/tasks`. Open nothing against the upstream repository; the pull request goes to `IronbellyOrg/IronClaude`, base `integration`.
- Findings in `findings.md` mark the installed copies under `~/.claude` as unreachable and accepted (R-1); the archive is the source for every row.

## Phase 1: Copy the byte-identical files

## Task 1: Copy the grader agent, skill, rubric, canaries and script (rows 3, 5, 6, 7, 8)

Create these five files as byte-identical copies from the archive, checking the source sha256 first and the target sha256 after:
- `src/superclaude/agents/finding-grader.md` from `src/superclaude/agents/finding-grader.md` in the archive, sha256 `6e2ec898e7566b443be12fbe0927e55f7112f24eac445bd58d416ab0ed7d0b36`
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, sha256 `d4abb5a231287c8ca5cde17170a1cb055fcc3262e12b3150e03eabfec6c38017`
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json`, sha256 `13bdd1ff4c749e8c1c91ca60959272e6d028990d6543c412c2d8dc3a86bca2c4`
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`, sha256 `dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61`
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, sha256 `0d006cf596b7f43f8632aac5dcb4316101a65d3f24d012a345cefa0cfcf867e2` (2,050 lines, kept whole)

None of the five paths exists before the task (`git ls-files` prints nothing for them). Do not copy `__pycache__` or any other file from the archive skill folder.

Acceptance criteria:
- `sha256sum` of each of the five targets equals the value above, and `wc -l` of `stoprule.py` prints 2050.
- `git status --short --untracked-files=all` shows exactly these five new paths under `src/superclaude/` and nothing else changed under `src/`.
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/` holds exactly the files `SKILL.md`, `refs/canaries.json`, `refs/rubric.md` and `scripts/stoprule.py`.

## Task 2: Copy the design document, five fixtures and the script test (rows 2, 10, 11, 12, 13, 14, 16)

Create these files as byte-identical copies from the archive with the same before and after hash check:
- `docs/designs/spec-panel-stoprule.md`, sha256 `512c8f322959abe9a6c82c126accf457651221a5e965e2b2e420c0a4d9c2eb5d` (design documents land under `docs/designs/`)
- `tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl`, sha256 `46b1dc0673d138ddd35f86ffe024e49abe31bb28352ea959307fb3d747df0097`
- `tests/skills/fixtures/stoprule/ctl-r1/review3-expected.json`, sha256 `3e2618edf14720ebdfa9edcf0fb63e4f3f0e543fd8d130c91f26f2e0de2d356a`
- `tests/skills/fixtures/stoprule/ctl-r1/spec-v2.md`, sha256 `85ac96b46cebba0f9a2d16f0d5632e25c91ec251fcf800738c3f358d3a163f15`
- `tests/skills/fixtures/stoprule/ctl-r1/spec-v3.md`, sha256 `fbe196a7033275eace865af8fe1f4d5aa8534c83514be49876fd76da3e84cb03`
- `tests/skills/fixtures/stoprule/spec-panel-armb-base.md`, sha256 `c8d80346a96cb528fce6cff3bcadfed5bc95d1eee48dea0ac275404314b8df2f` (472 lines; pinned by the command test)
- `tests/skills/test_stoprule_script.py`, sha256 `f82c64b75232ffd7c10d46abe46943ab2b80f9465d65af6cc1ce11bb8409457f`

Acceptance criteria:
- `sha256sum` of each target equals the value above; `wc -l tests/skills/fixtures/stoprule/spec-panel-armb-base.md` prints 472.
- Run `uv run pytest tests/skills/test_stoprule_script.py -q` after Task 1 and this task. If it passes, write the pass count to `./artifacts/pr-body.md`; if any test fails, write the failing test names and output to `.dev/issues/877/blocker.md` and stop (findings OQ-12: a failing copied test stops this promotion and returns the record to the owner).
- The fixture folder `tests/skills/fixtures/stoprule/` contains exactly the five fixture files above.

## Phase 2: The command and its static test

## Task 3: Create the Stoprule command with the nine-hunk edits (row 4)

Depends on: Task 1

Create `src/superclaude/commands/spec-panel-stoprule.md` by copying the archived command (source sha256 `c3f7377b8e422849369f0a1c1c53c5d0b71d1928ca60e45200b3cfd4e3b090ee`, 481 lines), then apply only these hunks of the nine-hunk table in findings.md (Stoprule record, field 4; the full diff is `.dev/research/spec-panel-variants-877/work/diff-stoprule.diff` against `src/superclaude/commands/spec-panel.md` on `origin/integration`; re-derive each hunk from that diff, and re-run the diff against today's command first because it may have changed since the findings):
- Hunk 1: restore today's `mcp-servers: [litellm, context7]`; keep the stoprule `name`, `description`, title and `## Activation` (naming the skill and `E-SKILL-MISSING`); keep the one disclaimer line that the variant does not accept `--unattended`.
- Hunk 2: restore `--target-release`, `--output` and `--improve` in the usage lines; do not restore `--unattended` or `--report-dir`.
- Hunk 3: adopt today's wording of steps 6b and 6d (today's `--target-release` sentence and roadmap frontmatter wording).
- Hunk 4: keep the eight stoprule Review Loop bullets exactly as they are; do not copy today's `## Review-loop prompts (hard gate)` section (blocked owner choice).
- Hunk 5: adopt today's table-template wording ("one row per input class that applies to the guard; the six classes below are the menu, not a quota").
- Hunk 6: keep FR-8 and FR-9 as they are (they point at the frozen rubric B1 to B3); restore today's FR-10 clause that every input class gets a row or a one-line reason.
- Hunk 7: remove the two `sc:roadmap` integration rows (SP-4 to RM-3 and SP-2 to RM-2), because `src/superclaude/commands/` has no roadmap command.
- Hunk 8: keep the renamed example commands (`/sc:spec-panel-stoprule`).
- Hunk 9: promote without `## Unattended mode`.
No other edit. No hunk that changes a rule the frozen rubric controls is adopted. The path `src/superclaude/examples/release-spec-template.md` stays as in the archive.

Acceptance criteria:
- The first line of `src/superclaude/commands/spec-panel-stoprule.md` is exactly `---` and its front matter closes with a second `---` (the check issue 878 asks for; issue 878 was OPEN at the grounding check).
- `grep -c -- '--unattended'` on the file prints 1 and that line contains `does not accept`; `grep -n '^## Unattended mode'` prints nothing; `grep -n 'Review-loop prompts (hard gate)'` prints nothing.
- `diff` of the new command against the archived command shows only the hunks 1, 2, 3, 5, 6 (FR-10 clause) and 7 listed above and no other line.
- `grep -c -- '--report-dir'` on the file prints 0 (read the printed count and ignore the exit status, because `grep -c` exits 1 when it prints 0).
- `diff` of the new command against `src/superclaude/commands/spec-panel.md` shows only stoprule's own differences: name, description, title, Activation, disclaimer, the usage rename and the two dropped flags, hunk 4 (the eight stoprule bullets and the absent hard-gate section), FR-8 and FR-9, the examples rename and the absent Unattended mode.
- The file still names the skill `sc-spec-panel-stoprule-protocol` and the text `at most 2 fix cycles (3 reviews), then escalate to the user with the open blocking findings` (the cap text the copied test pins).

## Task 4: Create the command static test with edited expectations (row 15)

Depends on: Task 1, Task 2, Task 3

Create `tests/skills/test_spec_panel_stoprule.py` by copying the archived test (source sha256 `a870bb31f275c8bf365346920f3090f1cc23c75741cd33316edcefd2350b8294`, 286 lines), then edit only the expectations that the hunks of Task 3 change: the allowed-edit line numbers and constants that pin the base text (position constants at about lines 54 to 61), and the drift test `test_variant_equals_the_base_outside_the_replaced_blocks` plus `test_variant_has_no_unattended_mode` at about lines 193 to 201 so that the allowed edits of hunks 1, 2, 3, 5, 6 (FR-10) and 7 are accepted and nothing else is. Do not edit the test that pins the rubric sha256 (`RUBRIC_SHA12 = "dbc4926c7421"`), the base fixture hash `BASE_SHA256`, the 472-line assertion, or the cap-text assertion at about line 167. Read the test and the new command before editing; each edit is the smallest one that makes the test describe the promoted command.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_stoprule.py -q` passes with no skipped or xfailed test added by this change; the pass count is written to `./artifacts/pr-body.md`.
- Reverting any one adopted hunk in the command (checked once by hand, then restored) makes the drift test fail, which shows the edited expectations are not vacuous.
- The sha256 of the rubric test assertion lines is unchanged from the archive (`diff` of the lines containing `RUBRIC_SHA12` between archive and target prints nothing).

## Phase 3: Edits to the two existing files

## Task 5: Add the design-document pointer and the routing-test addition (rows 1 and 9)

Depends on: Task 2

Row 1: in `docs/designs/spec-panel-review-loop.md`, add one bullet after the existing bullet at line 158 (archive line 159) that points to `docs/designs/spec-panel-stoprule.md`; take the wording of the bullet from the archive copy `docs/designs/spec-panel-review-loop.md` (sha256 `e1d16bc955d68d2205f37b8cea0893b5b2f1ed54320d1e61b6e7d7a603b4523b`), do not copy the whole file, and change no other line. Row 9: in `tests/recommend/test_routing_refresh.py` add `"spec-panel-stoprule"` to the set `_POST_REFRESH_ADDITIONS` (line 37, currently `{"closeout", "graph", "impact", "issue", "sweep", "worktrees"}`), keeping the set sorted, and change no other line (the archive copy has 690 lines against 704 here, so it is never copied).

Acceptance criteria:
- `git diff --stat` for these two files shows one added line in `docs/designs/spec-panel-review-loop.md` and one changed line in `tests/recommend/test_routing_refresh.py`.
- `uv run pytest tests/recommend/test_routing_refresh.py -q` passes (the shipped-command comparison at lines 661 to 662 now sees `spec-panel-stoprule` on both sides).
- The new pointer bullet's link target `docs/designs/spec-panel-stoprule.md` exists.

## Phase 4: Plugin mirror and the local checks

## Task 6: Mirror the command, agent and skill into the plugin and run the local checks (rows M1 to M6)

Depends on: Task 1, Task 3, Task 4, Task 5

Create these six NEW files as byte-identical copies of the promoted source files (same `cp` and hash checks as Task 1; do not hand-edit them):
- `plugins/superclaude/commands/spec-panel-stoprule.md` from `src/superclaude/commands/spec-panel-stoprule.md` as edited by Task 3
- `plugins/superclaude/agents/finding-grader.md`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` (sha256 `dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61` checked again)
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`
Then run the local checks for the change set: `make sync-dev` followed by `make verify-sync`, `make lint`, and `uv run pytest` over the touched areas (`tests/skills/test_stoprule_script.py`, `tests/skills/test_spec_panel_stoprule.py`, `tests/skills/test_review_severity_rule.py`, `tests/skills/test_spec_panel_review_loop.py`, `tests/recommend/`, `tests/commands/`, `tests/core/`, `tests/cli/`), then the full `uv run pytest` once. Compare the full-suite failures with the same suite on `origin/integration` in a temporary checkout made with `T=$(mktemp -d)`; remove it with `rm -rf -- "${T:?}"`. A failure that exists only on this branch is fixed inside the 22 manifest paths or becomes a blocker; a failure that also exists on `origin/integration` is reported in the pull request body as pre-existing.

Acceptance criteria:
- `cmp` of each mirror file against its `src/superclaude/` source prints nothing.
- `make verify-sync` exits 0 and `make lint` exits 0; `git status --short --untracked-files=all` lists no path under `.claude/` as staged and no path outside the 22 manifest paths and `.dev/` (the `.dev/` folders are the plan package and `.dev/issues/877/`).
- All tests of the touched areas pass; the full-suite result and the list of pre-existing failures (if any) are written to `.dev/issues/877/stoprule-test-evidence.md` for the pull request body.
- `git add .dev/tasks` has been run (the package stays staged) and no file under `.claude/` is staged.
- `./artifacts/pr-body.md` states the accepted #520 conflict, its owner (the #549 plan owner) and the end condition "stoprule's report maps to `review-ledger/1`", and holds the pass counts of Task 2 and Task 4: `grep` of the file finds `review-ledger/1`, `#549`, `plan owner` and each pass count.
