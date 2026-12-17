# Codebase context for issue 790 (C9 handoff prompt template)

Source tier: primary (Augment search plus codegraph and direct reads). Facts below were read from files in this worktree on 2026-12-01.

## Two prompt carriers exist today

| Carrier | Files | Who builds it | Can reach a PR? | Pinned by |
|---|---|---|---|---|
| Level-none worker brief | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `brief.py` (`build(issue, stage, route, nonce)`) | Python, closed slots `{N}`, `{STAGE}`, `{NONCE}` only | No: every row says `Outward actions: none` and stops before commit and push | `tests/issue_pipeline/test_brief.py` (golden per status, characters-only test, five lines equal to `WORKER-CONTRACT.md` section 5) |
| Launched-agent prompt | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, rendered by `scripts/orca_worktree.py prompt` (`render_prompt`, line 853) | Python keeps marked blocks (`common`, level, `submit`, stage, `result`) and replaces `<N>`, `<R>` | Yes, via the `submit` block step 4: `/sc:pr-submit --monitor 3 ... --body "..."` | No test found by a name search of `tests/` for the block names (UNVERIFIED that none exists) |

## Facts that shape the design

- `brief.build` has 17 callers, all tests (codegraph). No CLI verb, no production caller. The coordinator does not reach it today.
- The `submit` block has no `Fixes` or `Refs` sentence, no secrets sentence, no regression-gate sentence and no round block.
- The `result` block already carries the worker's report (`outcome`, `artifacts`, `pull_request`); there is no gate-result line. WC-5 (`WORKER-CONTRACT.md:60`) fixes the `worker_done` body shape; a gate field is C11 (#792).
- `sc-closeout-protocol` already settles `already_closed` (`refs/settle.md` closed `how` tokens, `scripts/settle.sh` lines 686, 695, 797) and a hand-back sentence with `issue.handback_text`. Closeout reads `Fixes`, `Closes` and `Refs` as data and never decides done from them (`SKILL.md` Will Not Do).
- No post-merge audit that reads a PR body exists. The plan lists audit rows AU1-AU8 as not built.
- The coordinator's own completion verb `superclaude issue-pipeline complete` posts the result comment and moves Status; it never reads a PR body.
- SEC-16 and `brief.py:1-10`: no issue text may reach a prompt. A round block with earlier PR numbers passes only if the numbers go through an integer-validated builder like `valid_issue_number`.

## Candidate edit places

1. `launch-prompt.md` `submit` block (and a stage-neutral `common` rules block): Fixes/Refs and secrets sentences; gate sentence.
2. `worker-brief.txt` head plus `WORKER-CONTRACT.md` section 5 (kept equal by a test): only if a level-none worker may ever open a PR (it cannot today).
3. A new nine-section template and builder module: only if the owner adopts the 655 order; replaces the owner-accepted brief layout (round 2 findings, R38).
4. `brief.py`: a new `round` argument (integer round number, integer PR list) for the round block.
5. Closeout or a new check: the `Fixes` audit.
