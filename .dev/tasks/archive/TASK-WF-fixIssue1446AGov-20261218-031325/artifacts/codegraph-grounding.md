# Codegraph grounding for TASK-WF-fixIssue1446AGov-20261218-031325

## Run state

- index_state: fresh
- checked_at: 2026-12-18T03:13:25Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1446
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1446
- access: mcp (status answer: "Changes since index: 0 added, 0 modified, 0 removed"; lookup tools listed)
- switch: SUPERCLAUDE_CODEGRAPH_PRIMITIVES unset
- tokens: none

## Diagnosis (the refused command; run before planning, by probing the real guard)

The exact command a worker typed is not on disk. The probe ran the shipped guard (`src/superclaude/hooks/scripts/launch-level-guard.sh`) through the test harness of `tests/hooks/test_launch_level_guard_worker.py` (a bound worker at level worktree) with the preamble form `orca orchestration send --from <handle> --type worker_done --subject "..." --body ... --task-id ... --dispatch-id ... --outcome succeeded --report-path .dev/issues/1446/result.md`.

Allowed: a body of plain words; a body with an apostrophe, `;`, `|`, `&`, `(`, `)`, `<`, `>`, `*`, `{}`, `[]`; a single-quoted body holding backticks; a body naming `issue-pipeline plan-hash`, `.claude/skills`, `make sync-dev`.
Refused (exit 2, reason ESCAPE, PUSH or TAMPER): a double-quoted body with a backtick; a double-quoted body with a dollar sign; a body with a newline; a command over 8192 bytes; a body that names git with commit and push; a body that names `issue-pipeline complete`.

So the preamble form is accepted, and the likely refusals are a markdown-style summary body (backticks, dollar signs, line breaks, a long report) and words the guard reads as another action. Neither the brief nor the launch prompt shows the working form. A full probe file is `.dev/issues/1446/scratch/test_probe.py` (not part of the package).

## Resolved symbols

| Symbol or file | Where | Note |
|---|---|---|
| `build` | src/superclaude/cli/issue_pipeline/brief.py:139 | returns the brief; governed levels go through `_governed` (line 88), which joins `sections["launch"]` at line 133 |
| `_sections` | src/superclaude/cli/issue_pipeline/brief.py:38 | skips lines that start with `#` or are empty; a line `[name]` opens a section; only `{N}`, `{STAGE}`, `{NONCE}`, `{ROUND}`, `{PRS}` are replaced |
| `[launch]` section | src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:51-53 | the `Launch prompt:` line and the `Report:` line (the last line of a governed brief) |
| `result` block | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:82-91 | always kept by `render_prompt`; `<N>` and `<R>` replaced |
| `render_prompt` | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:866 | assembles blocks; replaces `<N>`, `<R>`, `<ROUND>`, `<PRS>` only |
| `LL_RE_CALL`, `LL_RE_TOK` (send or ask check) | src/superclaude/hooks/scripts/launch-level-guard.sh:643-678 | stays unchanged |
| `WSG_BLOCK_TEXT` | src/superclaude/hooks/scripts/worker-stop-guard.sh:28 | pinned by substring asserts in tests/hooks/test_worker_stop_guard_identity.py:370-402 |

## Dependents

- `brief.build`: 43 callers per codegraph (first 20 shown); every shown caller is a test (tests/issue_pipeline/test_brief.py, tests/issue_pipeline/test_handoff.py:851, tests/hooks/test_launch_level_guard_worker.py:338). A grep of `src/superclaude/cli/issue_pipeline/*.py` for the word `brief` found no other module that calls `build`; the production caller sits outside that package or outside the code index (UNVERIFIED, not needed for this change).
- Template text readers: tests/issue_pipeline/test_brief.py (line 21 head, line 543-559 line sequence: `Report:` must stay the last line and `Launch prompt:` the line before it), tests/skills/test_launch_prompt_handoff.py (line 385 result block still three lines), tests/skills/test_issue_protocol.py:358 (rendered prompt ends with `does everything on GitHub itself.`), tests/skills/test_worker_contract.py, tests/skills/test_issue_orca_worktree.py, tests/skills/test_confirmation_channels.py, tests/commands/test_issue_command.py, tests/hooks/test_launch_level_observations.py.
- Brief test that bans words: tests/issue_pipeline/test_brief.py:270-273 refuses the tokens `/sc:implement`, `/task`, `git commit`, `git push` and `/sc:pr-submit` anywhere in a governed brief.
- Mirrors: `plugins/superclaude/hooks/scripts/launch-level-guard.sh` mirrors only the guard (unchanged here); no mirror of the two templates or of the Stop hook was found by `git ls-files`.

## Pre-check

Run 2026-12-18 after the Wave 3 gate (read-only Glob/Grep/Read; codegraph rows were leads only).

- Files named by the 5 tasks: all 18 exist (the two templates, the two hook scripts, tests/issue_pipeline/test_brief.py, tests/hooks/test_launch_level_guard_worker.py, tests/hooks/test_worker_stop_guard.py and its cap, identity, block and registration siblings, tests/skills/test_launch_prompt_handoff.py, test_issue_protocol.py, test_worker_contract.py, test_issue_orca_worktree.py, test_confirmation_channels.py, tests/commands/test_issue_command.py, tests/hooks/test_launch_level_observations.py).
- Helper symbols named by the tasks resolve: `NONCE` (tests/hooks/test_launch_level_guard.py:159), `_bind` (line 150) and `LEVEL_FILES` (line 781, with W, F and FS entries, FS holds the branch line), `_bind_worker` and `_allowed` (tests/hooks/test_launch_level_guard_worker.py:39 and 46), `_render` and `NUMBER` (tests/skills/test_launch_prompt_handoff.py:138 and 32), `WSG_BLOCK_TEXT` (worker-stop-guard.sh:28).
- Dependents of the touched text that no task edits: the `Report:` line is read by one test only (tests/issue_pipeline/test_brief.py:554, position, not wording); the Stop text is pinned by substring in tests/hooks/test_worker_stop_guard_identity.py:370-402 and the plan leaves that text unchanged.
- No dependent of the two templates is left unnamed by the plan except tests that only render them; Task 4 runs the seven template-reading test files named in the grounding note.
- Not checked: whether the coordinator code outside the code index calls `brief.build` (UNVERIFIED, no task edits `brief.py`).
- Tokens: none.
