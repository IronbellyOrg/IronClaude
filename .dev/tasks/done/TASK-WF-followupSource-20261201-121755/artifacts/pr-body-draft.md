# Pull request draft for issue 790 (for the owner; open it with `/sc:pr-submit --monitor 3`)

## Suggested title

feat(issue-pipeline): worker brief gets Secrets, Issue line, Regression gate and round block; closeout audit flags a merged closing PR with items left

## Suggested body

### Summary

The coordinator's own worker brief now carries the rules a launched worker needs when it opens a pull request, and closeout gets a read-only check after merge. Nothing in this pull request writes to GitHub, reopens an issue or edits one.

### What changed in the brief

The brief is built by `brief.build` from `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`.

- `Secrets:` line in the head, word for word the line in section 5 of `src/superclaude/core/WORKER-CONTRACT.md`. Every level gets it, because it is one of the fixed lines copied from the contract.
- `Issue line:` and `Regression gate:` lines, at level `full-submit` only (the only level that opens a pull request). The Issue line says to name the issue on exactly one line of the pull request body, `Fixes` only when every acceptance criterion is delivered once it merges, otherwise `Refs`. The Regression gate says to run the repository's own checks before any commit or push and, when a check fails or cannot run, to make no commit and no push and end `failed` or `blocked`.
- A round block (`Round <n> for issue <N>`, the earlier pull requests as `#21, #15`, and the remaining items read from `.dev/issues/<N>/remaining.md` as data), at level `full-submit` and round 2 or more. `brief.build` gets two keyword-only arguments, `round_no` and `prior_prs`, validated like `render_prompt` (refusals `bad-round` and `bad-prs`). Round 1 output is byte-identical to the brief without them.
- Pinned order of a `full-submit` brief: the head (which holds `Secrets:`), the launch marker, `Issue line:`, `Regression gate:`, the round lines (round 2 or more), `Launch prompt:`, `Report:`. This differs on purpose from the order the source lists the items in (Fixes or Refs, secrets, gate, round): `Secrets:` stays in the head because it is a fixed contract line, and a test compares line indexes to pin the order.
- The slots stay free of issue text: `{N}`, `{STAGE}`, `{NONCE}`, `{ROUND}` and `{PRS}` are filled only from validated whole numbers, closed words or a 32-hex nonce.

### Item 2 was already built

Closeout already reports `already_closed` for an issue GitHub closed at merge. It is the early closed-state branch of `cmd_issue` in `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (the `issue_out already_final how=already_closed none "$extra"` line), pinned by `test_issue_closed_is_already_final_and_never_closed_twice` in `tests/skills/test_closeout_protocol.py`. No code change: this pull request leaves that branch, `do_close` and that test alone.

### The post-merge audit

`settle.sh audit <PR> --issue <N> --dir <D> --verdict <file> --match <M>` reports a merged pull request that names an issue with a closing word while the done-check lists criteria not delivered, whether the issue is open or closed. It prints one `AUDIT` line (`clear`, `flagged` with `remaining=<k>`, or `escalated` with a `why` token), calls no `gh` write verb, and never changes an `ISSUE` line. The closeout skill runs it as step (d) of wave 2 and prints it in a new `audit` field of the result block; a flagged result uses a fixed hand-back sentence that names the issue number and the count and says nothing was reopened or edited.

### Files

Brief: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_launch_prompt_handoff.py`.

Closeout: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `src/superclaude/skills/sc-closeout-protocol/refs/result.md`, `src/superclaude/skills/sc-closeout-protocol/templates/result.md`, `src/superclaude/commands/closeout.md`, `tests/skills/test_closeout_protocol.py`.

### Limits

There are four limits.

1. The text tests prove that each sentence is present and in order, not that an agent obeys it.
2. The audit needs a model-written verdict, so it runs only inside a closeout session.
3. A `Fixes` line still closes the issue at merge; the audit cannot stop that.
4. The audit only reports and reopens nothing.

### Deferred, not in this pull request

- 792: the `worker_done` gate field.
- 733: the unattended mode of `/sc:implement` (the unattended brief).
- 799: the hand-back round loop, its cap and the launch side.
- 802: text hygiene and a secrets redactor.

### Issue

Refs IronbellyOrg/IronClaude#790
