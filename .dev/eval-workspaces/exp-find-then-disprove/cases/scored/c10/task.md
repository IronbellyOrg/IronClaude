# Task

Read every push address in the gate's identity function

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, change `_origin_repository` (lines 1888-1900) so it runs `_git(root, "remote", "get-url", "--push", "--all", "origin")` instead of `get-url origin`. Split the output into lines, strip each line and skip blank lines. Reduce each line with the four existing patterns (`^ssh://[^/]+/`, `^git@[^:]+:`, `^https?://[^/]+/`, `\.git$`), never the joined text. Return the repository only when there is at least one line, every reduced line matches `_PUBLISH_REPOSITORY`, and all reduced lines are the same string; return None in every other case, including empty output and a `RemediateError`. Update the docstring to say the identity is the push destination. In `_gate_record` (lines 1903-1944) keep the substring "origin cannot be read" in the unreadable reason and extend it to say the push addresses are unreadable or name different repositories; change the mismatch reason to say this checkout pushes to the identity it found; neither reason may contain a raw URL. Update the `_gate_record` docstring where it says "origin" so it says push destination.

Constraints:
- The gate script `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` stays standard library only and fails closed: any unreadable or differing push address returns no identity, so the record lifts nothing.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`; its line 325 is pinned byte for byte by a key in `tests/skills/test_worker_contract.py` (line 3443).
- No reason text may contain a raw URL, because a URL can carry a credential.
- New text added to `remediate.py` must not contain the literal words git push, git add, git commit or gh pr; a write-verb scanner in `tests/skills/test_worker_contract.py` reads the skills tree.
- Out of scope, to be named in the pull request and not fixed here: the server name is still dropped by the reduction; the four reduction patterns run in sequence; a bare relative path reduces to owner/repo; the gate is not re-run at push time.

Acceptance criteria:
- `_origin_repository` calls `_git` with the arguments remote, get-url, --push, --all, origin and returns None for empty output, for one unreadable line, and for lines that reduce to different repositories.
- With no pushurl configured the gate behaves as before: the existing tests in `tests/skills/test_plan_gate.py` (lines 604-675) and `tests/skills/test_plan_gate_head.py` pass unchanged.
- The reason strings contain no URL, and "origin cannot be read" is still a substring of the unreadable reason (the assertion at `tests/skills/test_plan_gate.py` line 649 passes).
- The new and changed text in `remediate.py` contains none of the words git push, git add, git commit or gh pr, and `tests/skills/test_worker_contract.py` write-verb classification tests still pass.
- Callers: `_gate_record` is the only caller of `_origin_repository` and `gate` the only caller of `_gate_record`; neither signature changes.
