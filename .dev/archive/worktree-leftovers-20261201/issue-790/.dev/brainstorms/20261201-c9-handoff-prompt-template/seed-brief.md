---
topic: "Coordinator C9 handoff prompt template: fixed nine-section order, Fixes or Refs rule, no secrets, hand-back round block, regression gate (issue 790) @.dev/issues/790/issue-summary.md"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-01T05:40:00+00:00
---

# Seed Brief: c9-handoff-prompt-template

Domain note: the incident signal "regression" matched only because of "regression gate" (a test command, not an outage), so the topic is classed `code` (single module family, `issue_pipeline`, with dev verbs and code entities). Dialogue ran unattended-style (no `--interactive`): answers below are taken from the issue, the code and the round 2 findings, not from a person.

## Problem Statement

Issue 790 (item C9 of coordinator issue 716) asks for one worker handoff prompt template with nine fixed, test-pinned sections. The template must tell a worker to write `Fixes <repo>#<N>` in its pull request only when the PR fully delivers the issue and `Refs <repo>#<N>` otherwise, never print or commit secrets, run the repo's regression gate and report it in `worker_done`, and, in a hand-back round, state the round number, earlier PR numbers and remaining items. Closeout must report `already_closed`, and a post-merge audit must flag a `Fixes` line on a PR whose issue still has items left. Today a partial PR that says `Fixes` closes its issue at merge and nothing stops it.

## Known Context

- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `brief.py` build the level-none worker brief: closed slots `{N}`, `{STAGE}`, `{NONCE}`; no issue text may reach it (SEC-16, pinned by `test_output_holds_only_template_characters_plus_the_issue_number` in `tests/issue_pipeline/test_brief.py`). It has no nine sections, no Fixes/Refs line, no secrets line, no gate line, no round block.
- Five of its fixed lines are pinned equal to `src/superclaude/core/WORKER-CONTRACT.md` section 5 by a test, so a head change must edit both.
- Every level-none brief row ends `Outward actions: none` and stops before a commit or push, so a level-none worker opens no PR. The text that tells an agent to write PR text is the `submit` block of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (step 4, `/sc:pr-submit --monitor 3 ... --body`); it has no Fixes/Refs sentence.
- `already_closed` is already reported by closeout (`sc-closeout-protocol` `refs/settle.md`, `scripts/settle.sh`), and closeout's hand-back sentence and `issue.handback_text` exist. The accuracy check on the issue said otherwise; that half of S14-F27 is built.
- No post-merge audit exists (AU1-AU8 "NOT BUILT" in the plan SPEC); `brief.build` has no CLI verb and no production caller today.
- The nine sections come from design 655: (1) issue link, repo, worktree, base branch; (2) goal; (3) plan sections; (4) Orca task-spec fields; (5) do-not-touch and safety; (6) command chain; (7) never merge, never force-push; (8) reporting duties; (9) stop condition. Round 2 findings (`.dev/issuecleanup/b/3/790/findings.md`) flag the nine-section order as IN CONFLICT with the owner-accepted brief layout (R38) and recommend a cut.

## Constraints

- No GitHub issue text in a prompt (SEC-16): round-block PR numbers must pass a pattern-checked builder; the remaining items must be named by file, not quoted text.
- The Fixes/Refs choice is made by the worker or by a plan flag, never decided by a script reading issue text; the skill must state that no script checks it (S07-F25).
- Edit `src/superclaude/` only (never `.claude/`), keep `WORKER-CONTRACT.md` section 5 and the template in step, run `make sync-dev` and `make verify-sync`.
- The round block waits for a person's re-approval (QG1 OD-2); `HANDBACK_MAX` 3 is "not measured". The regression-gate field in `worker_done` is C11 (#792); an implement worker is #733; the round loop is #799; text hygiene is C21 (#802).
- Orca task-spec field names (target, change, constraints, ownership, acceptance) are UNVERIFIED; `worker-start --help` lists only `--task-title`, `--spec`, `--deps`, `--comment`.

## Success Criteria

- A golden test renders the template for a part-done round and asserts `Refs`, for a full-scope issue and asserts `Fixes`.
- A golden test pins the nine section headings and their order against the template.
- A golden test shows a round-2 prompt carries the round number, earlier PR numbers and remaining list, and a round-1 prompt carries no such block.
- The template text carries the no-secrets rule and the gate-and-report rule, each checked by a test.
- Closeout `already_closed` is confirmed by an existing test; the post-merge audit is built, or explicitly deferred with an owner-visible reason.

## Open Questions

- Which carrier holds the nine sections: extend `worker-brief.txt` (level-none, no PR possible) or the `launch-prompt.md` `submit` block (where PR text is written), or a new template?
- Does the owner adopt the nine-section order (655) or the cut-down scope of the round 2 findings (Fixes/Refs, secrets, golden tests only)?
- How does the coordinator reach `brief.build` (no verb, no production caller)?
- Where does the post-merge `Fixes` audit live (closeout step, sweep, or new check), given AU1-AU8 are unbuilt?
- Do S04-F24 (round block) and S02-F27 (gate field) ship in C9 or defer to #799 and #792/#733?

## Enrichment Context

Full artifact: `enrichment/codebase-context.md` (source tier: primary; research skipped, no outside framework named).

- Two carriers exist: the level-none brief (`worker-brief.txt` and `brief.py`, closed slots, cannot reach a PR) and the launched-agent prompt (`launch-prompt.md`, rendered by `orca_worktree.py prompt`, whose `submit` block step 4 is where PR text is written and has no Fixes/Refs sentence).
- `brief.build` has 17 callers, all tests: no production caller.
- Closeout already settles `already_closed` and carries a hand-back sentence; it reads Fixes, Closes and Refs as data only.
- No post-merge audit that reads a PR body exists (plan rows AU1-AU8 not built).
- A round block with PR numbers must pass an integer-validated builder (SEC-16: no issue text in a prompt).
