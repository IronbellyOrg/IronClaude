## In plain words

Background: the shared secret scanner (`credential_scanner.py`) misses some secrets. The new `/sc:handoff` command already covers these gaps with its own extra checks; everything else that uses the scanner does not.
What each answer does: `D1-a` fixes the shared scanner itself. `D1-b` moves the handoff command's extra checks into the shared scanner, so there is one list. `D1-c` leaves it as it is.
Risks: a wider scanner may flag harmless text and stop work; the closeout script keeps its own copy of the patterns and must change with it.

## [HUMAN]

**TL;DR.** The shared secret scanner reports only the first hit of each kind on a line, drops a whole line when any placeholder word is on it, and knows nothing about several common key formats. **You are asked to choose how to close these gaps.** Nothing is changed yet; the handoff command from issue 1402 works around them in its own code.

**Priority.** High: a check that is meant to catch secrets before they are published misses known formats.

**Decisions: 1 open.** Answer in chat by its reply code (for example `D1-a`). The pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | How should the shared scanner's gaps be closed? | `D1-a`: fix the scanner in place (all hits, placeholder test per hit, new patterns). `D1-b`: move the handoff command's extra patterns into the scanner and have the handoff code import them. `D1-c`: leave it as it is. | `D1-b`, because one list cannot drift apart (Inference) | OPEN. N/A: no dependency |

*Written 2026-12-23 by the issue 1402 worker (draft only; not filed).*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-23T08:41Z), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: a secret in any of the formats below is found by every user of the shared scanner.
- N1: do not loosen any current pattern, and do not print a matched value anywhere.

**Facts** (all paths are repo-relative).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/cli/audit/credential_scanner.py:136-153` uses `pattern.search`, so only the first hit of each pattern on a line is reported. | VERIFIED | `sed -n 136,153p src/superclaude/cli/audit/credential_scanner.py` |
| F2 | `credential_scanner.py:116-121` treats a hit as a placeholder when any placeholder pattern occurs anywhere on the line, so a real secret beside the word "changeme" is dropped. | VERIFIED | `sed -n 116,121p src/superclaude/cli/audit/credential_scanner.py` |
| F3 | `credential_scanner.py:18-49` has no pattern for `sk-ant-`, `sk-proj-` or other `sk-` keys, Google `AIza` keys, JSON Web Tokens, `Authorization: Bearer` headers, credentials inside a URL, or `"private_key":` fields. | VERIFIED | `sed -n 18,49p src/superclaude/cli/audit/credential_scanner.py` |
| F4 | The handoff command already covers these gaps: `src/superclaude/cli/review/handoff/safety.py:41-69` adds the patterns and `safety.py:116` reports every hit. This file arrives with issue 1402 and may not be merged yet. | VERIFIED, volatile | `sed -n 41,69p src/superclaude/cli/review/handoff/safety.py` |
| F5 | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:185` keeps its own copy of the scanner's patterns, and `tests/skills/test_closeout_protocol.py:32` imports the pattern list. | VERIFIED | `grep -rn credential_scanner src tests` |

## What was tried

- **Tried and wrong.** N/A: nothing tried.
- **Rejected.** Editing the scanner inside issue 1402: that plan reuses the scanner unchanged.
- **Proposed.** Per `D1-b`: move the extra patterns and the every-hit, per-hit placeholder logic into the scanner; size about one file plus the closeout copy and tests. Drawback: more text may be flagged in audits. Rollback: revert the pull request. Effort: N/A: not known: no estimate was run.
- **Steps (a proposal until the owner answers).**
  - Step 1: change `credential_scanner.py` to report every hit and to test placeholders against the hit, not the line.
  - Step 2: add the missing patterns, taken from `handoff/safety.py`, and make `safety.py` import them.
  - Step 3: update the copy in `settle.sh` and the tests in `tests/audit/test_credential_scanner.py` and `tests/skills/test_closeout_protocol.py`. In `tests/review/test_review_handoff_safety.py`, the line that asserts the old scanner misses a token beside `os.getenv(` must change, because Step 1 makes the scanner report it.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/audit/credential_scanner.py`, `src/superclaude/cli/review/handoff/safety.py`, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `tests/audit/test_credential_scanner.py`, `tests/skills/test_closeout_protocol.py`, `tests/review/test_review_handoff_safety.py`; keep the diff under 250 changed lines.
- Related issues and pull requests: 1402 (the handoff command; its own wrapper covers these gaps).

## Done when

- [ ] Every format in F3 is reported, and two secrets on one line give two hits: `uv run pytest tests/audit/test_credential_scanner.py -v`.
- [ ] A new test with a secret beside a placeholder word fails without the change and passes with it: `uv run pytest tests/audit/test_credential_scanner.py -v`.
- [ ] Tests, lint and sync pass: `make lint && make verify-sync` and the CI suite. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built for this issue; the handoff command of issue 1402 carries its own extra checks. Your first output is a recommendation to the owner on the open decision, in plain English. Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `grep -n "pattern.search" src/superclaude/cli/audit/credential_scanner.py`: one hit inside `scan_content`; none means the loop already reports every hit.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- N/A: none.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether any real secret has been missed in this repository; whether the wider patterns raise false alarms in current audits.

## [/AGENT]

<!-- issue-template: standard -->
