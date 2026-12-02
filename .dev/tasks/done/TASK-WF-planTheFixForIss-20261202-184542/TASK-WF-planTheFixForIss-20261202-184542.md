---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planTheFixForIss-20261202-184542
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Coordinator project scope for every listing (issue 1094)

Source: ./source.md
Goal: A coordinator's contract and the routing guide state one mandatory project scope for every listing it reads (inbox by its own Run, terminals, worktrees and prompt-wait by its own project), other projects' sessions are ignored except for the read-only peer question of WC-18, tests fail when that wording is removed, and the wording the Coder launch prompt must carry is recorded.

## Constraints

- Wording and tests only. The sweep CLI (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/commands.py`) and `tests/sweep/test_readonly.py` stay unchanged. The accuracy check showed that the sweep CLI is not limited to the checkout it is given (it reads every worktree that the host-wide `worktree ps` lists), so no sentence written by this plan calls the sweep checkout-scoped. Project isolation inside the CLI is a follow-up the owner decides; if the owner includes it, effort and subsystem scope are reassessed first.
- PR 1087 (command frontmatter fix) is unrelated and is cited nowhere.
- The Coder launch prompt (`/usr/local/bin/coordinator-ensure`, Coder issue 516) is outside this repository: it is read as evidence and never edited, and this plan makes no Coder change.
- Edit `src/superclaude/` first, then run `make sync-dev`; never stage anything under `.claude/`. Do not pass Orca link flags (`--issue`, `--pr`) to any command.
- Use installed paths (`~/.claude/WORKER-CONTRACT.md`) inside primitives, never `src/superclaude/...`. The contract was read from `origin/integration`; the checkout has no diff against it (both at 94e9ca1a98d20e246655e4d9730222e899ec665b).
- The new rule text uses MUST and never the word "may", as WC-18 does.

## Phase 1: Design the scope boundary

## Task 1: Write the scope decision record (brainstorm step)

Write `./artifacts/scope-decision.md`. It compares three options for the fix, chooses one, and fixes the wording that Tasks 3 to 7 reuse.

Options to compare: wording only in the contract and guide (the issue's assumption); wording plus a project filter in the sweep CLI; wording plus a recorded Coder launch-prompt requirement. Chosen: wording in the contract and guide plus the recorded Coder requirement, with the sweep CLI isolation named as a separate follow-up for the owner (state why: the CLI's host-wide discovery in `src/superclaude/cli/sweep/probes.py` is real, but changing it is a different subsystem and a larger effort than the 8 hours this issue covers).

The record defines "own project" per listing: for inbox messages the Run the coordinator is bound to (`run_id` equals the output of `orca orchestration run-current`); for terminals, worktrees and prompt-wait rows the project's own worktree folder, or the project's repo id when that is reliable (Task 2 settles which). A row whose project cannot be established is treated as foreign. The record also fixes the clause list that the rule in the contract must hold, one clause per line: own-project-only reading; message filter by own Run; terminal, worktree and prompt-wait filter by own project; filter before any screen, transcript or worker read and before any relay; the `/sc:sweep` report is filtered the same way because its discovery is host-wide; a title match such as `issue-` never establishes a project; a foreign session is ignored and never monitored, relayed for, resumed or started; the only exception is the read-only peer question of WC-18; a foreign worker's question is never relayed as the coordinator's own project's.

Acceptance criteria:
- `./artifacts/scope-decision.md` exists, holds the three-option comparison with the chosen option and the reason, and lists the clause list above verbatim as the single source for later tasks.
- The record states the two corrections from the accuracy check (sweep CLI not checkout-scoped; PR 1087 unrelated) and cites `src/superclaude/cli/sweep/probes.py` and `src/superclaude/core/WORKER-CONTRACT.md` by path.
- The record names the sweep CLI isolation as an owner decision and does not change any file under `src/superclaude/cli/`.

## Task 2: Check the live listing fields (read-only live run)

Depends on: Task 1

Run these read-only Orca commands from the issue's worktree and record only field names and counts, never message bodies and never terminal screens or transcripts: `orca orchestration run-current`, `orca orchestration inbox --json` with a small limit, `orca worktree ps --json`, `orca terminal list --json`, and `orca orchestration worker-list --run <the bound Run>`. This is a live run that is part of the plan and is approved by the owner; it reads metadata of other projects' rows only to count them and never opens their content.

For each listing, write into `./artifacts/live-listing-fields.md` which field identifies the project (expected: `run_id` on inbox messages; worktree path and repo id on worktree and terminal rows), how many rows are own and how many are foreign, and whether the field is reliable. Record the known caveat from the repository's CLAUDE.md: 25 older worktrees still carry the stale project id `github:superclaude-org/superclaude_framework`, so the worktree folder path is the primary filter and the repo id is only a second check. If a command is not available in the executing session, write `not run` for that listing with the reason, and mark the resulting wording as unverified in the file.

Acceptance criteria:
- `./artifacts/live-listing-fields.md` lists, per listing (inbox, worktree ps, terminal list, worker-list), the field used to decide "own project", its reliability, and the own and foreign row counts, or `not run` with a reason.
- The file holds no message body text, no terminal screen text and no transcript text, and the commands run passed no `--issue` or `--pr` flag.
- The file states which filter Task 3 puts in the contract for terminals and worktrees (worktree folder path, repo id, or both) and the fallback for a row without that field (treated as foreign).

## Phase 2: Write the scope rule in the contract and the guide

## Task 3: Add the project-scope rule to the worker contract

Depends on: Task 1, Task 2

Edit `src/superclaude/core/WORKER-CONTRACT.md`. Add a new subsection `### WC-19. Project scope of every listing` directly before `### WC-18. Peer coordinator question (read-only)`, so the existing scan of the WC-18 section in `tests/skills/test_worker_contract.py` (`test_peer_rule_section_never_says_may`) is not affected. The subsection states every clause from `./artifacts/scope-decision.md` in MUST wording outside any table, uses the filter fields that `./artifacts/live-listing-fields.md` settled, names the listings it covers (`orca orchestration inbox`, `orca terminal list`, `orca worktree ps` including `--agent-wait`, `orca orchestration worker-list` with `--run`, and the rows of the `/sc:sweep` report), and keeps the WC-18 exception by naming it.

Also add two pointer sentences with no new rule text: one at the end of the `**The sweep.**` paragraph inside `### Liveness supervision` (each listing is filtered to the coordinator's own project first, WC-19), and one at the end of `### WC-16. Coordinator loop` (rows of the `/sc:sweep` report that belong to another project are ignored under WC-19; the report's discovery is host-wide). No sentence calls the sweep CLI limited to its checkout, no sentence mentions PR 1087, and the rule does not change WC-16's person-started-session text or WC-18.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` contains `### WC-19. Project scope of every listing` immediately before the WC-18 heading, holds each clause of the clause list in MUST wording, and does not contain the word "may" inside the new subsection.
- The inbox clause says messages are kept only when `run_id` equals the bound Run; the terminal, worktree and prompt-wait clause names the folder or repo-id filter and says an unidentifiable row is treated as foreign; the filter is stated to run before any screen, transcript or worker read and before any relay.
- The new subsection names `WC-18` as the only exception, and `uv run pytest tests/skills/test_worker_contract.py` still passes with the contract edited.

## Task 4: Add the rule to the routing guide, the plugin copy and the dev copy

Depends on: Task 3

Edit the `## Orca coordination` section of `src/superclaude/core/HOW-WE-WORK.md`. Add one bullet, outside the three marker-delimited machine-read blocks (level table, routing table, other commands), directly before the bullet `- **A coordinator asks the peer project's coordinator, read-only, before it asks a human.**` so the peer group that `_peer_group` in `tests/core/test_how_we_work_routing_table.py` reads is unchanged. The bullet starts with a bold lead sentence (a coordinator reads only its own project's sessions), carries the same clauses as WC-19 in short form, points to `WC-19 in ~/.claude/WORKER-CONTRACT.md` for the full rule, names the WC-18 read-only peer question as the only exception, is ASCII only and contains no `src/superclaude` path.

Then copy the edited guide byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, and run `make sync-dev` so the project `.claude/` dev copies follow (they are gitignored; stage nothing under `.claude/`).

Acceptance criteria:
- `src/superclaude/core/HOW-WE-WORK.md` has the new bullet inside `## Orca coordination`, before the peer bullet, and none of the three marker blocks changed.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical to the source guide (`uv run pytest tests/commands/test_routing_plugin_parity.py` passes).
- `make verify-sync` passes, and `uv run pytest tests/core/test_how_we_work_routing_table.py tests/cli/test_how_we_work_install.py tests/recommend tests/core/test_claude_md_routing_block.py` passes with the guide edited.

## Phase 3: Pin the wording with tests that fail when it is removed

## Task 5: Pin the contract clauses in the worker-contract test

Depends on: Task 3

Edit `tests/skills/test_worker_contract.py`. Add one `RULE_PHRASES` entry per WC-19 clause, with keys starting `scope-` (for example `scope-own-project-only`, `scope-inbox-own-run`, `scope-listings-own-project`, `scope-filter-before-read`, `scope-sweep-report-filtered`, `scope-title-not-identity`, `scope-foreign-ignored`, `scope-wc18-only-exception`, `scope-no-foreign-relay`), each holding the exact phrase from the contract. The existing parametrized `test_rule_check_fails_when_rule_removed` then removes each phrase and requires the check to fail, so deleting any clause fails a test. Also add `test_scope_rule_section_never_says_may` (the section from the WC-19 heading to the WC-18 heading has no `\bmay\b`), `test_scope_rule_sits_before_wc18` (the WC-19 heading comes before the WC-18 heading), a test that the two pointer sentences (the sweep paragraph and WC-16) are present, and a `MUST` to "may" mutation test for the `scope-` entries in the style of `test_peer_rule_check_fails_when_must_becomes_may`.

Acceptance criteria:
- `tests/skills/test_worker_contract.py` has one `scope-` entry per clause of the WC-19 clause list, and `uv run pytest tests/skills/test_worker_contract.py` passes.
- Evidence in `./artifacts/removal-check-contract.log`: the output of a run with one WC-19 clause deleted from a temporary copy of the contract (through the tests' `_patched_copy` pattern or a manual copy outside the repository) showing the matching `scope-` test fails, and a normal run showing it passes.
- `make lint` passes for the edited test file, and no existing `RULE_PHRASES` key is renamed or removed.

## Task 6: Pin the guide bullet in the routing-guide test

Depends on: Task 4, Task 5

Edit `tests/core/test_how_we_work_routing_table.py`. After the peer-rule tests, add a `_SCOPE_HEADING` constant (the bold lead of the new bullet), a `_SCOPE_CLAUSES` map of clause name to exact phrase, a `_scope_group(text)` helper that reads from that bullet to the next `\n- **`, and `_check_scope_group(text)`. Add tests that mirror the peer tests: the bullet is inside `## Orca coordination` and before the peer bullet; it is outside the three machine-read blocks; it uses installed references only and is ASCII; it points to `WC-19 in ~/.claude/WORKER-CONTRACT.md`; it names the WC-18 exception; and parametrized tests that remove each clause (and turn each MUST into "may") and require `_check_scope_group` to fail. Add one test that reads `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and finds the same bullet, so a mirror that drifts fails here as well as in the parity test.

Acceptance criteria:
- `tests/core/test_how_we_work_routing_table.py` contains the scope tests above, one clause entry per clause in the new guide bullet, and `uv run pytest tests/core/test_how_we_work_routing_table.py tests/skills/test_worker_contract.py tests/commands/test_routing_plugin_parity.py` passes.
- Evidence in `./artifacts/removal-check-guide.log`: a run with one scope clause deleted from a temporary copy of the guide showing the matching test fails, and a normal run showing it passes.
- The issue's regression gate is run after the last repository edit and its result is written to `./artifacts/regression-gate.log`: `uv run pytest`, `make lint` and `make verify-sync` all exit 0, or each failure is listed with the proof that it also fails on a clean `origin/integration` checkout.

## Phase 4: Record the Coder launch prompt requirements

## Task 7: Record what the Coder launch prompt must say

Depends on: Task 3

Write `./artifacts/coder-launch-prompt-requirements.md`. It records, for the owner or the Coder coordinator, the paragraph the Coder template (the single `PROMPT_TEMPLATE` rendered by `/usr/local/bin/coordinator-ensure`, Coder issue 516) must add so the standing coordinator prompt states the same scope as WC-19: project name and Run id slots filled by the script, the inbox filter (keep only `run_id` equal to the bound Run), the terminal, worktree and prompt-wait filter (worktree folder of the project), filtering before any screen, transcript or worker read and before any relay of a session's content (a foreign worker's question is never relayed as the coordinator's own project's), and the WC-18 read-only peer question as the only exception. Give the paragraph as paste-ready text, then state plainly that the Coder change is separate, is not made in this repository, that the installed script was read as evidence only, and that Coder issue 516's current status and the template's source were not checked. The coordinator, not the worker, posts or files it.

Acceptance criteria:
- `./artifacts/coder-launch-prompt-requirements.md` holds the paste-ready paragraph, and every clause in it matches a clause of WC-19 in `src/superclaude/core/WORKER-CONTRACT.md` (same filters, same exception, same order: filter first, then read).
- The file states that `/usr/local/bin/coordinator-ensure` was not edited and that no file outside this repository was changed.
- The file lists the open points a Coder owner must settle (where the template source lives, how the Run id and project folder reach the prompt) as questions, not as decisions.
