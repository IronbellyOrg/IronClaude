## In plain words

Background: the shared secret scanner (`credential_scanner.py`) misses some secrets. The new `/sc:handoff` command already covers these gaps with its own extra checks. The closeout script, which checks text before it is posted, uses a copy of the scanner's patterns and does not know the missing formats.
What each answer does: `D1-a` fixes the shared scanner and leaves the handoff command's own list in place. `D1-b` fixes the scanner and moves the handoff command's extra patterns into it, so the Python code has one list. Both also update the closeout script's copy. `D1-c` leaves everything as it is.
Risks: wider patterns may flag harmless text, and the closeout script then refuses to post it. That script exists in two identical copies, and both must change.

## [HUMAN]

**TL;DR.** The shared secret scanner reports only the first hit of each kind on a line, drops a whole line when any placeholder word is on it, and knows nothing about several common key formats. **You are asked to choose how to close these gaps.** Nothing is changed yet; the handoff command from issue 1402 works around them in its own code.

**Priority.** High: the closeout script's check for secrets, which runs before text is posted to GitHub, lets known key formats through.

**Decisions: 1 open.** Answer in chat by its reply code (for example `D1-a`). The pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | How should the shared scanner's gaps be closed? | `D1-a`: fix all three gaps in the scanner and leave the handoff command's own list in place. `D1-b`: fix all three gaps in the scanner, move the handoff command's extra patterns into it and have the handoff code import them. `D1-c`: leave it as it is. | `D1-b`, because one Python list cannot drift apart (Inference) | OPEN. N/A: no dependency |

*Written 2026-12-23 by the issue 1402 worker (draft only; not filed).*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-23T08:56Z), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: a secret in any of the formats below is found by the shared scanner, the handoff command and the closeout script's check.
- N1: do not loosen any current pattern, and do not print a matched value anywhere.

**Facts** (all paths are repo-relative).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/cli/audit/credential_scanner.py:136-153` uses `pattern.search`, so only the first hit of each pattern on a line is reported. | VERIFIED | `sed -n 136,153p src/superclaude/cli/audit/credential_scanner.py` |
| F2 | `credential_scanner.py:116-121` treats a hit as a placeholder when any placeholder pattern occurs anywhere on the line, so a real secret beside the word "changeme" is dropped. | VERIFIED | `sed -n 116,121p src/superclaude/cli/audit/credential_scanner.py` |
| F3 | `credential_scanner.py:18-49` has no pattern for `sk-ant-`, `sk-proj-` or other `sk-` keys, Google `AIza` keys, JSON Web Tokens, `Authorization: Bearer` headers, credentials inside a URL, or `"private_key":` fields. | VERIFIED | `sed -n 18,49p src/superclaude/cli/audit/credential_scanner.py` |
| F4 | The handoff command already covers these gaps: `src/superclaude/cli/review/handoff/safety.py:41-69` adds the patterns, `safety.py:102-104` tests a placeholder against the hit's own value, and `safety.py:116` finds every hit. This file arrives with issue 1402 and may not be merged yet. | VERIFIED, volatile | `sed -n '41,69p;94,120p' src/superclaude/cli/review/handoff/safety.py` |
| F5 | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:205-215` holds its own copy of the scanner's patterns. `tests/commands/test_closeout_command.py:169-171` requires every file of that skill to be identical in `plugins/superclaude/skills/sc-closeout-protocol/`. | VERIFIED | `sed -n 205,215p src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh; sed -n 159,176p tests/commands/test_closeout_command.py` |
| F6 | No code under `src/` calls `scan_content`; only tests do. `safety.py:21-25` imports the scanner's pattern lists. | VERIFIED | `grep -rnE "credential_scanner\|scan_content" src tests` |
| F7 | `src/superclaude/cli/review/handoff/policy.py:65-74` hashes the pattern names and the source of `safety.py`, not the source of the scanner. `src/superclaude/cli/review/handoff/eval/freeze.py:56-57` freezes both files for an eval study. | VERIFIED, volatile | `sed -n 65,74p src/superclaude/cli/review/handoff/policy.py; sed -n 56,57p src/superclaude/cli/review/handoff/eval/freeze.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried.
- **Rejected.** Editing the scanner inside issue 1402: that plan reuses the scanner unchanged.
- **Proposed.** Per `D1-b`: give the scanner the every-hit and per-hit placeholder rules, and move the extra patterns into it; size: the 11 files listed below. Drawback: the closeout script may refuse more harmless text. Rollback: revert the pull request. Effort: N/A: not known: no estimate was run.
- **Steps (a proposal until the owner answers).**
  - Step 1: change `credential_scanner.py` to report every hit and to test placeholders against the hit's own value, as `safety.py:94-104` does, not against the line. Make `to_dict` (`credential_scanner.py:77-87`) hide every real hit on the line: today it hides only its own hit and prints a placeholder's line in full.
  - Step 2: move `EXTRA_PATTERNS` from `safety.py` into `credential_scanner.py` as its own list, have `scan_content` read both lists, and have `safety.py` import it. Keep these patterns without a placeholder exemption, as `safety.py:39-41` does today. In `policy.py`, add the regex text of every pattern to the hash without reading another file, so that a changed pattern still stops the reuse of an old run. Correct the opening comments of `safety.py` and `policy.py`.
  - Step 3: add the new patterns to the list in the `src` copy of `settle.sh`, rewritten for `grep -E`, which has no look-behind, and name the new kinds in the `src` copy of `refs/settle.md`. Copy both files byte for byte to the plugin folder. Run `make sync-dev`; never stage `.claude/`.
  - Step 4: update the tests. `tests/audit/test_credential_scanner.py`: the new formats, two hits on one line, a secret beside a placeholder word, and `to_dict`. `tests/skills/test_closeout_protocol.py`: one sample per new pattern, a coverage check that reads both lists, and a new example in `test_the_gate_does_not_reuse_the_scanner_placeholder_exclusion` whose own value is a placeholder. `tests/review/test_review_handoff_safety.py`: the line that asserts the old scanner misses a token beside `os.getenv(` must change. `tests/review/test_review_handoff_policy.py`: a changed regex under the same name changes the hash.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files (`D1-a` and `D1-b`; `D1-c` changes none): `src/superclaude/cli/audit/credential_scanner.py`, `src/superclaude/cli/review/handoff/safety.py`, `src/superclaude/cli/review/handoff/policy.py`, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `tests/audit/test_credential_scanner.py`, `tests/skills/test_closeout_protocol.py`, `tests/review/test_review_handoff_safety.py`, `tests/review/test_review_handoff_policy.py`; keep the diff under 250 changed lines.
- Related issues and pull requests: 1402 (the handoff command; its own wrapper covers these gaps).

## Done when

- [ ] Every format in F3 is reported, and two secrets on one line give two hits: `uv run pytest tests/audit/test_credential_scanner.py -v`.
- [ ] A new test with a secret beside a placeholder word fails without the change and passes with it: `uv run pytest tests/audit/test_credential_scanner.py -v`.
- [ ] Tests, lint and sync pass: `make sync-dev && make lint && make verify-sync` and the CI suite. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built for this issue; the handoff command of issue 1402 carries its own extra checks. Your first output is a recommendation to the owner on the open decision, in plain English. Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `grep -n "pattern.search" src/superclaude/cli/audit/credential_scanner.py`: one hit inside `scan_content`; none means the loop already reports every hit.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- A `/sc:handoff` eval study is frozen and not finished: changing `credential_scanner.py` or `safety.py` makes its freeze check fail.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether any real secret has been missed in this repository; whether the wider patterns make the closeout script refuse harmless text in practice.

## [/AGENT]

<!-- issue-template: standard -->
