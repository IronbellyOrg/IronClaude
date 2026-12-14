> **Updated 2026-12-03 after a relevance review.** The check is still wanted and still unbuilt on `integration`. The wording changed so that it names the write paths that exist today, points the secret half at the scanner already in the repository, and says that the plan files are not in the repository. The one gating question (how secrets are handled) now sits under "Open decisions for the owner". The original text is in the issue history.

## What was tried
This is item C21 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Current plan: the plan files (`.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, `DECISIONS.md`, `debates/*/VERDICT.md`, `spec/FOLLOW-UPS.md`) were local files and are not in the repository on `integration`. Treat them as optional background; everything this item needs is restated in this issue. Ask the owner if you need them.
- Per-section analysis with every row, status and evidence: the files `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md` were local files and are not in the repository on `integration`. Optional background only.
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.
- Related issues and code to coordinate with (nothing here is merged or closed by this update):
  - PR 1029 (issue 1029 work) put a `Secrets:` rule line in the worker brief (`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `src/superclaude/core/WORKER-CONTRACT.md`). It is a rule told to the worker, not a scan or mask of outgoing text, so this item is only the outgoing-text check.
  - PR 1017 (issue 790) and PR 968 hold the handoff prompt rules (no secrets), the C9 item, already built.
  - `src/superclaude/cli/audit/credential_scanner.py` already has a secret-pattern scanner with `[REDACTED]` masking (`REDACTION_MARKER`, `redact_output`). Reuse it for the secret half instead of writing a new scanner.
  - Issue 1088 (closeout's work report entry step is being dropped) decides which closeout write paths remain.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied unchanged from #716.

### C21. Text hygiene: no em or en dashes and no secrets in what the coordinator writes (655 section 10; rows S10-F18)
  - **Edited 2026-12-02:** report entries are removed from this item. The `superclaude orchestrator report-entry` command will not be built: #795 (C14) was closed as not planned on 2026-12-02, and #720 (restore the work report skill) was closed as not planned the same day. The original text named `report-entry` and `escalate`; neither command exists today.
  - What to build: Every text the coordinator writes for a person (escalations, handoff prompts, PR and issue text) is checked for em dashes, en dashes and for secret-like strings, and a failing text is fixed or masked before it is sent.
  - Done when: a test feeds each path the coordinator uses to send text to a person a text with an em dash, an en dash and a token-shaped string, and each is rejected or masked with a visible marker, while a normal sentence passes.
  - Claimant, find the real write paths first: before building, list the commands or functions through which the coordinator actually writes escalations, handoff prompts, PR text and issue text on `integration` (for example the `superclaude issue-pipeline` commands), and name them in this issue. Put the check where those paths converge, not in a new `report-entry` command. If a planned verb such as `escalate` is still not built, test the path that does exist and say so.
  - Starting list of write paths found on `integration` on 2026-12-03 (the claimant confirms and completes it; `escalate` is not a planned verb):
    - `src/superclaude/cli/issue_pipeline/complete.py`: the only code (with `issue_watch/repo_init.py`) that writes to GitHub. `_comment_body` and the comment posts in `complete` and `advance` build the text posted on an issue.
    - `src/superclaude/cli/issue_pipeline/brief.py` and `handoff.py`: build the worker brief and the handoff record; they take only closed values, no free issue text.
    - `src/superclaude/cli/issue_pipeline/approval_line.py`, `release.py` and `cli.py`: approval text and the verbs that print closed result words.
    - Text written by agents from skill instructions rather than by Python: the claim skill (`src/superclaude/skills/sc-issue-protocol/SKILL.md`) and the closeout skill and scripts (`src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `scripts/settle.sh`). The closeout design already states the rule "no em or en dashes, no secret written anywhere" as text, not as code (`docs/designs/sc-closeout.md`).
  - Research and debate results from our documents:
    - S10-F18: DEC:198 "A debate subagent printed the local Orca auth token into its own transcript" (a real secret leak in this very work); QG2:18 "A style failure is logged, never a block" (OD-4 fail open for naming).
  - Watch out:
    - S10-F18: a secret scan must not itself print the secret into a log; per OD-4 a fail-open mask keeps "the original match ... in the action log", which would store the secret, so secrets need fail-closed with no logging of the match (opposite to the naming rule). False positives on dash scans are low, on secret scans high (the U54 ...

## Open decisions for the owner
- Secret handling policy (the only gating decision). Question: when the check finds a secret-like string in a text the coordinator is about to send, what happens? Options: (A) fail closed, the text is not sent, a closed reason word is printed and the match is never logged or stored (the reading of the S10-F18 note above); (B) mask with `[REDACTED]` and send, still never logging the match; (C) follow OD-4 (fail open, keep the match in the action log), which would store the secret and is not recommended. No comment on #716 or this issue records the owner's ruling yet. Please confirm in chat.

## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are not in the repository; read them from a checkout that has them, or ask the owner. This item does not depend on them.
- Do not wait for or build `report-entry`: #795 is closed as not planned. Closeout's own entry step is being dropped in #1088.
- The worker-side `Secrets:` rule is already in place (PR 1029); do not redo it. Build only the outgoing-text check, and reuse `src/superclaude/cli/audit/credential_scanner.py` for the secrets.



