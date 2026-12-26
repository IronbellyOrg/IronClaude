---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261226-040902
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# State in the dual-surface rule that core documents are home-only

Source: ./source.md
Goal: The "Dual surface" paragraph of the root CLAUDE.md says in one short sentence to name a core document by its home path, with no `.claude/` copy, and the test that pins that section accepts the new text.

## Constraints

- Scope is the coordinator's narrowed text on the issue (the comment marked sc:decide-52 v1): one sentence, no fallback. No file under src/superclaude/ or plugins/superclaude/ changes, and the Makefile (the sync-dev recipe included) does not change.
- Only two files change: CLAUDE.md and tests/core/test_project_claude_md_absolute_rules.py.
- CLAUDE.md is 18,785 bytes and the ceiling `_MAX_CLAUDE_MD_BYTES` is 18846: the sentence with its separating space adds at most 61 bytes. The ceiling is not raised and no other text of CLAUDE.md is shortened or reworded to make room.
- In the test file only the `_HARDCODE_RULE` entry of `_SECTION_SHA256` and the comment above it change. No other fingerprint, key phrase or limit changes.
- The permission to refresh that fingerprint is settled. The owner said in chat on 2026-12-26 at 03:31 UTC: "1228 - run sc:decide and decide yourself". Decide (the tool that recommends an answer) recommended adding the sentence and the coordinator decided yes under those words.
- Nothing under .claude/ is staged. The worker writes nothing on the issue or on pull request 1227.

## Phase 1: Add the sentence and refresh its pin

## Task 1: Add the home-only sentence to the Dual surface paragraph and refresh the section fingerprint

Covers: REQ-1228001, REQ-1228002, REQ-1228003

How the three quoted criteria are met. The first asked for a decision on a project-local fallback for core documents: it is made (no fallback), under the owner's words in Constraints. The second described the work for a yes; the decision is no, so none of it is built and sync-dev stays as it is. The third is the no branch: this task delivers the rule sentence, and its review-thread part is the coordinator's step under After merge.

In CLAUDE.md, section "## ABSOLUTE RULE: Never Hardcode `src/superclaude/` Paths in Installed Primitives" (heading at line 80), the bullet that starts `- **Dual surface:**` (line 96) ends with "skills read `~/.claude/skills/` first, then `.claude/skills/`." Append to the end of that same line, after one space, this sentence: ``Core docs: name `~/.claude/<FILE>.md`, no `.claude/` copy.`` (59 bytes with the space; the new file size is 18,844) (review finding F1). The table row above it (line 91) already gives the home path `~/.claude/<FILE>.md` for a core doc. Change nothing else in the file.

Order of work, so the pin is seen to catch the edit:

- Make the CLAUDE.md edit first and run `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q`. Exactly one test fails: `test_rule_section_is_unchanged` for the `_HARDCODE_RULE` heading. `test_claude_md_does_not_grow` passes. Save the summary as ./artifacts/t1-red.md.
- Then, in tests/core/test_project_claude_md_absolute_rules.py, replace the value of the `_HARDCODE_RULE` entry of `_SECTION_SHA256` (line 42) with the sha256 of the new section, computed the way the test does it (`_sha256(_section(_HARDCODE_RULE))`: the text from the heading line up to the next `\n## `). Directly above that entry add a comment in the style of the issue 1689 comment at lines 36-38, which names: issue 1228; what changed (one sentence added to the dual-surface paragraph: name a core doc by its home path, with no `.claude/` copy); the owner's words "1228 - run sc:decide and decide yourself", chat, 2026-12-26 03:31 UTC; and that the coordinator decided yes under them.

Other maintained copies: a search for "Dual surface" in tracked files outside .dev/ finds only CLAUDE.md line 96; the hits under .dev/ are archived transcripts, saved evidence and research and are not edited.

Tests that read the text of the root CLAUDE.md, found by searching tests/ for the file name: tests/core/test_project_claude_md_absolute_rules.py, tests/core/test_claude_md_worktree_rule.py, tests/core/test_default_branch_agreement.py and tests/core/test_how_we_work_routing_table.py. The other hits read src/superclaude/core/CLAUDE.md or temporary files.

Acceptance criteria:
- CLAUDE.md line 96 ends with the sentence ``Core docs: name `~/.claude/<FILE>.md`, no `.claude/` copy.``, the sentence appears once in the file, and `git diff --stat` shows one changed line in CLAUDE.md.
- `wc -c CLAUDE.md`, on a branch up to date with `origin/integration`, prints at most 18846, and `_MAX_CLAUDE_MD_BYTES` is still 18846.
- ./artifacts/t1-red.md shows `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q` run after the CLAUDE.md edit and before the fingerprint refresh, with one failure, `test_rule_section_is_unchanged` for the hardcode-rule heading.
- ./artifacts/t1-green.md shows, after the refresh, `uv run pytest tests/core/test_project_claude_md_absolute_rules.py tests/core/test_claude_md_worktree_rule.py tests/core/test_default_branch_agreement.py tests/core/test_how_we_work_routing_table.py tests/skills/test_primitive_dual_surface_lookup.py -q` passing with no failure.
- ./artifacts/t1-verify-sync.md shows `make verify-sync` ending with exit code 0.
- The diff of tests/core/test_project_claude_md_absolute_rules.py changes only the `_HARDCODE_RULE` value and adds the comment above it; the comment holds the issue number, what changed, the owner's quoted words with date and place, and that the coordinator decided under them.
- `git diff --name-only` lists CLAUDE.md and tests/core/test_project_claude_md_absolute_rules.py and no path under src/superclaude/, plugins/superclaude/ or .claude/, and not the Makefile.
- Start state: none, reads no runtime id at start: CLAUDE.md:96

## After merge

- Task 1: the Codex review thread on pull request 1227 is answered with the new sentence as the reason and resolved; why after merge: the answer cites the sentence as it stands on the merged development branch; runs: coordinator; check: the thread at https://github.com/IronbellyOrg/IronClaude/pull/1227#discussion_r4835763098 shows the reply and the resolved state; expected: the reply quotes ``Core docs: name `~/.claude/<FILE>.md`, no `.claude/` copy.`` and the thread is resolved
