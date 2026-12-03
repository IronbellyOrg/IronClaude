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

## Revision 1: blocking findings of the review of the first plan (supersedes TASK-WF-issueSummary-20261203-121323)

The first plan was reviewed with `/sc:reflect --mode pre` (report: `.dev/reflect/pre-issueSummary-20261203121800/REPORT.md`) and failed with six blocking findings. The new plan must fix each one, and every fact below was checked against the code on 2026-12-03.

Blocking findings to fix:

- B-1. Test outcomes for the `--what` sentence differ from the verdict. A verdict with a dash or token in its `reason` is refused (exit 1, `why=no_verdict`, no GitHub write). A `--what` sentence with a dash or token is not refused: `write_done` replaces it with the default sentence "N files changed." and the issue closes with a posted note that must not hold the token (`settle.sh` lines 725 to 729; existing test `test_verdict_refuses_an_agent_or_model_name_or_a_dash` near line 2065 of `tests/skills/test_closeout_protocol.py` already asserts this for names and dashes). The table test must expect the right outcome for each place.
- B-2. On the verdict path stderr holds two lines: the fixed reason of `text_refused`, then the existing `settle: verdict refused: ...` line of `verdict_refuse` (`settle.sh` lines 548 to 551 and 564 to 566). On the `--what` path only the reason line is printed. Acceptance wording must say "contains the fixed reason, may also hold the verdict refused line, never holds any part of the token", not "holds only the fixed reason".
- B-3. Both callers write the full input into the `WORK` temporary directory before `text_refused` runs (`$WORK/verdict.txt` at line 563, `$WORK/what.txt` at lines 725 to 727), and the exit trap removes the directory. The acceptance must say the new check adds no new file, copy or output; it must not say that no file under `WORK` holds the text.
- B-4. `make verify-sync` compares `src/superclaude/skills` with `.claude/skills` (`Makefile` lines 165 to 182), and `.claude/` holds only `settings.json` in a fresh worktree, so the check fails unless `make sync-dev` runs first. The generated `.claude/` copies are gitignored and are never staged.
- B-5. Do not copy the scanner's regular expressions into `grep -E` unchanged. The `generic_token` class `[A-Za-z0-9_\-\.]` (line 36 of `credential_scanner.py`) loses the hyphen in a POSIX bracket, because the backslash is literal there; write hyphen-last classes such as `[A-Za-z0-9_.-]`. Inside a bracket `\s` must become `[:space:]` as in `[^[:space:]"']`. Patterns that hold both quote characters must be stored so that bash quoting cannot break them. A test sample for `generic_token` must hold a hyphen.
- B-6. The `private_key` pattern begins with five hyphens; `grep` reads such a pattern as an option unless it is passed with `-e`, exits 2, and an `if grep -q` treats exit 2 as no match, so the gate would fail open. Pass every pattern with `-e`, end the options with `--`, and treat a grep exit status above 1 as a refusal with a fixed reason (fail closed).

Defects the new plan must not repeat (they counted toward the route):

- The dash check runs with `LC_ALL=C` (`settle.sh` line 170); the new check must run under the same locale setting.
- The `detect-secrets` pre-commit hook (`.pre-commit-config.yaml` line 39) must pass on every changed file; an allowlist pragma is used only for a pattern line it flags.
- Task text says ten scanner patterns while listing nine table entries: say that `github_classic_token` is covered by the `github_token` entry and keep ten test samples.
- The plan keeps two tests (the one table test the issue asks for, and a scanner agreement test); that stays, and the agreement test is named as a guard for the issue's "use the scanner's existing patterns" line.

## Revision 2

- Replaces package: TASK-WF-issueSummary-20261203-122240 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-122240/)
- Review report: .dev/reflect/pre-issueSummary-20261203121800/rereview-1-report.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
