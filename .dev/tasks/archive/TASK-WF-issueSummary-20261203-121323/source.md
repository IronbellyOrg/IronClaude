# Summary: #802 Coordinator C21: Text hygiene: no em or en dashes and no secrets in what the coordinator writes

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/802
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`; security-change override despite the small implementation scope)
- Effort estimate: 4 hours
- spec-route: brainstorm — Every Complex issue routes through brainstorm, then design; retain the already-decided smallest scope and fail-closed policy.
- Plan sources: No dedicated implementation plan found on origin/integration. `.dev/tasks/done/TASK-WF-design-20261201-072839/source.md` mentions #802 as a deferred redactor limit, not an executable plan; its masking wording is superseded. Current sources are the updated issue, `.dev/issuecleanup/c-items-review-20261203/802.md`, and existing settle.sh/scanner code.

## What the issue asks for

Extend text_refused in settle.sh to refuse token-shaped strings using the credential scanner's existing patterns. Keep dash refusal; do not send refused text, and print only a fixed reason without printing or logging the match. One table test must feed dash text, synthetic token text and a normal sentence, asserting refusal/pass behavior and no printed token. Agent-written PR/issue text remains under the written rule; complete.py, brief.py, a wider write-path survey, masking-and-send and fail-open behavior are out of scope.

The 4-hour estimate covers safe pattern reuse from the shell gate, a fixed refusal reason and focused tests. Secret-leak prevention is a security change, so the claim rubric makes it Complex even though the code change is small. Keep input handling private, do not serialize scan detections or create new logs, and review temporary-file use so scanning creates no additional stored copy of matched text. Preserve PR #1127's latest retry/reopen fix, already on integration.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` | text_refused checks dashes, markers, titles and denied names. It returns 0 for refusal and 1 for accepted text; callers check verdict text and the what sentence. Add secret refusal here. |
| `src/superclaude/cli/audit/credential_scanner.py` | Reuse existing secret patterns, not masking-and-send. Detection objects hold original matches and must not be printed or serialized. Placeholder behavior is separate and must not silently weaken refusal. |
| `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` | Distributed mirror must stay in sync with canonical changes through the existing packaging workflow. |
| `tests/skills/test_closeout_protocol.py` | Existing mocked harness and dash/no-secret-output tests; add synthetic-token refusal and captured-output assertions without real credentials or GitHub writes. |
| `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/core/WORKER-CONTRACT.md` | Existing worker Secrets rule stays unchanged; this check does not protect every transcript or agent-written post. |
| `docs/designs/sc-closeout.md` | Existing no-dash/no-secret policy; code enforcement here is only the owner's narrowed outgoing-text subset. |
| Issue #1088 | Separate removal of closeout's entry step may reduce callers. Do not restore report-entry or broaden the checker. |

## Analysis

None: the accuracy check found the issue current, so no analysis ran. Verified against origin/integration at `37d470350c999b97a150c8b50de76ebb981bbfe0`, including settle.sh change `a7c9d209d7a2395256f02d374b55fe734e92b3ef` from PR #1127. Codegraph and Augment tools were unavailable; used git show/git grep and file reads. No tests or live posts ran.
