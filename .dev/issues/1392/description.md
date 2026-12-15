Slice 2 of the branch identity work (issue 1268): stop typing branch names in installed text, and fix the one code default that names the wrong base branch once `staging` exists.

Background: the branch identity file `.github/branch-roles.conf` names the development, staging and release branches, and its reader `src/superclaude/cli/branch_roles.py` is merged. Slice 2 of the design (`.dev/designs/20261210-identity-file/design.md`, section 6, on the branch `clayphi/release-identity-file`) was never filed as its own issue, so it has no owner and no link from the runbook. It needs only the file (slice 1a) and is independent of the GitHub files and the safety floors (slices 1b and 1c). It does not block creating `staging`.

What this issue covers, in four parts:

1. Typed branch names in installed text. Take the typed branch names out of the text the install copies to other projects, or replace each with the role word, in: `src/superclaude/commands/auggie-review.md`, `src/superclaude/commands/impact.md`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, the default-base row of `src/superclaude/commands/pr-submit.md`, and `CLAUDE.md` (its fallback `gh pr create ... --base integration`; the Branch structure line may state today's values once). Tests that pin this text (for example `tests/skills/test_launch_prompt_handoff.py`) are edited where they fail. Not changed: `issue_watch/defaults.py` and the prompt fixture `evals.json`.
2. Hole 5, the wrong default base. `_DEFAULT_BASE_BRANCH = "integration"` in `src/superclaude/cli/reflect/config.py` (line 44 today) computes the wrong base in a repository that has no development branch of that name. Read the base from the roles file with the existing fallback, and update the test that pins the default (probably `tests/core/test_default_branch_agreement.py`).
3. The review-rule sentence in `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` (line 5) still says "into `integration` or `master`". It is wrong the day `staging` exists. Fix this one first.
4. The test that keeps names from being typed again: new `tests/identity/test_no_typed_names.py` (test T1 of the design). It lands in this slice because only now does the scanned tree pass without a list of files still to convert. Shrunk form: a path allowlist, no counts, no baseline file, no stale-row check, no scan of docs.

Acceptance criteria:

- A search of the installed text for the typed names finds none outside the path allowlist of `tests/identity/test_no_typed_names.py`.
- `_DEFAULT_BASE_BRANCH` no longer hard-codes `integration` for a repository without that branch, and its pinning test passes.
- `refs/merge-gate.md` line 5 names the roles, not `integration` and `master`.
- `tests/identity/test_no_typed_names.py` exists and passes, and fails when a typed name is added outside the allowlist.
- Every file that has a copy under `plugins/superclaude/` is mirrored, and `make sync-dev` and `make verify-sync` pass.

Out of scope: slice 3 (documents; done by whoever next edits each file), and slice 4 (creating and proving `staging`, issue 1268).

Tracked from: the staging runbook, `docs/developer-guide/branch-protection.md`, section "Rename a branch role".
