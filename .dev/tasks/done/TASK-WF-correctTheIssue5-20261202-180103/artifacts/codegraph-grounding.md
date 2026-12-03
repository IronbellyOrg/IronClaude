# Codegraph grounding

## Run state

index_state: fresh
checked_at: 2026-12-02T18:02:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-555-regression
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-555-regression
access: mcp
Status returned zero changes. No index mutation or initialization was run.

## Resolved symbols

- tests/swarm/test_tmux_detached.py:264-289: _completion_spec and _child_env; :292-412: _assert_completion_bundle; :415-469: eight-case genuine-child test; :472-531: guarded swarm lifecycle test. Full current module read in chunks of at most 80 lines.
- src/superclaude/cli/swarm/commands.py:1347-1361 emits absolute --output and staged spec argv with output cwd; :1027-1032 defaults target/checksum only; :2174-2181 supplies full manifest checksum; :2245-2284 reduces without artifacts argument, persists terminal state and gates marker.
- src/superclaude/cli/swarm/preflight.py:1854-1873 emits full preflight and short contract digests. recipes/bare_review_v1.py:219-243,279-290 states 12-hex in docstring but copies supplied digest unchanged and defaults missing model args empty.
- src/superclaude/cli/swarm/models.py:1563-1580 documents ordinary artifact stamping but empty defaults; reduce.py:677-699 falls back to empty Artifacts. Four ordinary refs are manifest, state, JSONL log and Markdown log; marker is separate.
- Native Read supplies citation authority; graph outline/callers locate these symbols but are not themselves citations.

## Dependents

- _completion_spec: shown/total 2/2 graph callers, both resolution: call-site-verified by Read at tests/swarm/test_tmux_detached.py:427 and :481 (parent regression and swarm lifecycle). _assert_completion_bundle: shown/total 1/1 graph caller, resolution: call-site-verified at :459,466,469 (three calls inside genuine-child test). Task 2 explicitly adds the lifecycle use rather than claiming it exists now.
- Same module's test_detached_session_survives_caller_exit:230-261 is preserved transport-survival coverage. Direct Read confirms its separate launcher and finally cleanup.
- Related tests exist: test_commands_run.py, test_tmux_detached.py, test_non_claude_caller.py, test_three_layer_artifacts.py, test_done_sentinel.py, test_output_confinement.py under tests/swarm/. They are regression selections carried from the predecessor, not graph-proven direct callers of this test helper. No external helper consumers inferred from an empty result.

## Pre-check

PASS: two tasks, one canonical delivery file, two ordered phases, required workflow-plan/1.2 fields and correct package slug/source. Grep gate found no template placeholders/comments, checkboxes or numbered task lines; both task headings have acceptance bullets and Task 2 depends only on Task 1. Source snapshot predates the draft. All named delivery/test/source paths exist; _emit_meta resolved at normalize.py:308-355 and BareReviewV1 at recipes/bare_review_v1.py:203 (Read body :211-290). No source edits proposed. Both actual fixture callers and the proposed helper lifecycle dependent are covered; no additional direct dependent shown. No second readiness call.

The first incremental plan Edit was refused by the freshness hook because its new stub had not yet been Read. One bounded Read satisfied that requirement; the same Edit then applied. No bypass, source mutation or hidden failed check.

Wave 1 structure: Phase 1 input is the partial test plus live issue/comment and narrowed diagnosis; output is completed eight-case coverage and task-1 evidence; checkpoint is full-bundle/content/location and damaged-copy acceptance. Phase 2 depends on Phase 1, takes the shared helper and guarded existing launcher; output is two full-bundle lifecycle cases and task-2 evidence; checkpoint is bounded completion, isolation, cleanup and explicit skips. Planning produces no runtime pass evidence.
