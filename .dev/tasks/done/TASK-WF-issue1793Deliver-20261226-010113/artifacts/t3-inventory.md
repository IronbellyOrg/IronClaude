# Task 3: deletion inventory for the command file

File edited: `src/superclaude/commands/auggie-review.md` (175 lines before, 143 after; 34 lines removed, 2 lines added). No other file under `src` or `tests` changed. Line numbers below are those after the edit. COMMAND is `src/superclaude/commands/auggie-review.md`; SKILL is `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`. Each covering text was read before its row was written.

The two added lines: line 20 (the trigger paragraph without its last sentence `See "Boundaries → Will Not" below.`) and line 143 (the one sentence under `## Boundaries`). `git diff -U0` shows three hunks: `-20 +20`, `-77,6 +76,0` and `-149,27 +143`. The section `## Unattended mode` (lines 128 to 139) has no changed line; with the usual three lines of context, the last hunk shows lines of that section as unchanged context only.

## Item 1: the section `## MCP Integration` (heading and three bullets, deleted)

| Deleted part | Text that stays and covers it |
|---|---|
| Bullet "litellm (Augment code search)": the search gives background about pushed code of one branch; a result is a lead, never proof; a missing or failing search does not stop the review | COMMAND `## Tool Coordination`, line 82 (the bullet that starts ``- **`mcp__litellm__augment_code-augment_code_search`**``). SKILL Wave 2 step 2, line 230 (`2. **Code search.**`), line 231 ("Tool not listed: record `search:absent` and make no call.") and line 237 ("A result is a lead about pushed code and never proof about the changed code."). |
| Bullet "codegraph": caller and definition cross-check of cited lines, only when the index is fresh and the checkout holds the reviewed version | COMMAND `## Tool Coordination`, line 81 (the bullet that starts `- **mcp__codegraph__codegraph_status`). SKILL Wave 1 step 8, line 200 ("Run the codegraph readiness check once", with the guide `~/.claude/CODEGRAPH.md`), and line 207 ("every codegraph use by the lead and the agent" needs the reviewed checkout). |
| Bullet "Native Read / Grep floor": cross-reference of cited lines with Grep and Read | COMMAND `## Tool Coordination`, line 80 (the bullet that starts `- **Read / Grep / Glob**`). SKILL Wave 1 step 8, line 200 ("Any state other than `fresh` only means Wave 3 uses the local floor of Grep, Glob and Read."). |

## Item 2: the `**Will:**` and `**Will Not:**` lists under `## Boundaries` (14 bullets, replaced by one sentence)

The heading `## Boundaries` stays (line 141). The new sentence (line 143) points to the lists of the skill and repeats the keyword rule.

| Deleted bullet | Text that stays and covers it |
|---|---|
| Will 1: a deep, evidence-based review by the session's own model, with code search as background | SKILL `## Will Do`, line 487 ("Review with the session's own model") |
| Will 2: catch narrow bugs and architectural risks | SKILL `## Will Do`, line 489 ("Catch narrow bugs **and** architectural/anti-pattern risks") |
| Will 3: auto-post the report to the pull request | SKILL `## Will Do`, line 490 ("Post the markdown report to the PR automatically"); COMMAND `## Options`, line 52 (the `--post-pr` row) |
| Will 4: inline comments for Critical and High findings | SKILL `## Will Do`, line 491 ("Attach inline comments for Critical/High findings"); COMMAND line 52 |
| Will 5: validate every file:line citation | SKILL `## Will Do`, line 488 ("Validate every finding's file:line before including it in the report") |
| Will 6: offer the repair chain, gated on the user's confirmation | SKILL `## Will Do`, line 492 ("Offer a deterministic remediation chain"); COMMAND `## Options`, line 54 (the `--remediation-offer` row) |
| Will 7: write the report, the findings files and the audit log to `--output-dir`, and keep the raw diff and the copies in `.dev/evidence/` | COMMAND `## Options`, line 56 (the `--output-dir` row, which names both places); SKILL `## Will Do`, line 493 ("Persist the full audit") |
| Will Not 1: activate on conversational keywords | COMMAND `## Triggers`, line 15, and the new sentence, line 143; SKILL `## Will Not Do`, line 497 ("Activate from conversational keywords") |
| Will Not 2: modify code under review | SKILL `## Will Not Do`, line 500 ("Modify code under review (advisory only)") |
| Will Not 3: approve, request changes or merge the pull request | SKILL `## Will Not Do`, line 498 (strictly `--comment`); SKILL Wave 4 step 1, line 462 ("The human merges; the skill advises."), named in the new sentence |
| Will Not 4: run outside a git working tree or, for a pull request, without a logged-in `gh` | SKILL Wave 0 step 3, line 104 (`git rev-parse --is-inside-work-tree`, STOP if not in repo) and line 105 (`gh auth status`, STOP if unauthed); COMMAND `## Behavioral Flow`, line 66 |
| Will Not 5: bypass the file:line validation step | SKILL `## Will Not Do`, line 499 ("Include findings whose file:line cannot be validated against a real file") |
| Will Not 6: auto-trigger the repair chain | SKILL `## Will Not Do`, line 501 ("Auto-trigger the remediation chain") |
| Will Not 7: post to a pull request when `--no-post-pr` is given | COMMAND `## Options`, line 53 (the `--no-post-pr` row: "Generate the report only; do not touch GitHub") |

The sentence `See "Boundaries → Will Not" below.` in `## Triggers` pointed at the deleted list and is deleted with it; the keyword rule it pointed to stays in the same section (line 15).

## Item 3: the section `## Related Commands` (heading and five bullets, deleted)

| Deleted bullet | Text that stays and covers it |
|---|---|
| `/sc:design` (first step of the repair chain) | COMMAND `## Options`, line 54 (the `--remediation-offer` row); COMMAND `### Remediation chain`, line 116 (the example with the five steps) |
| `/sc:reflect` (the two gates of the chain) | COMMAND line 54 and the example under line 116 |
| `/sc:workflow` and `/sc:implement` (the middle of the chain) | COMMAND line 54 and the example under line 116 |
| `/sc:adversarial` ("Complementary") | No text of the command or the skill covers this pointer. It states no behaviour of this command; it only says that another command exists. That command is described in the routing guide, `src/superclaude/core/HOW-WE-WORK.md`, section `### 3.6 Make a hard decision or compare options` (line 143 of that file). Deleted as the plan and item 3 of the review record say; this row names the loss of the pointer. |
| `/sc:cleanup-audit` ("Complementary") | As the row above: no behaviour, a pointer only. The routing guide describes the command in `### 3.7 Refactor or clean up code` (line 156 of that file). Deleted; this row names the loss of the pointer. |

## Checks

- Headings still present in COMMAND: `## Tool Coordination` (77), `## Examples` (86), `### Remediation chain` (116), `## Unattended mode` (128), `## Boundaries` (141).
- The launch path is unchanged: `## Activation` is still line 70.
- The baseline command: output in `./artifacts/t3-test.log`.
