# Draft notes

Leave a list empty (write "None") when there is nothing to report. Items under New material are kept without a question. Contradictions require the user's words and conflicting evidence.

## New material

- VERIFIED: reflect's base-selection helper checks the explicit base first, then the task-start commit, then runs merge-base against the supplied branch; failure raises a base-unresolved error. Source: `src/superclaude/cli/reflect/config.py:81-109`.
- INFERRED: after a development-branch rename, the fixed default can either fail to resolve or select the old branch's history if that branch remains. Source: the merge-base call in `src/superclaude/cli/reflect/config.py:104`.
- VERIFIED: the branch-role reader reads at call time and raises ValueError for missing or invalid role files and missing required keys; it does not itself provide a fallback. Source: `src/superclaude/cli/branch_roles.py:1-4,32-58`.
- Added the requirement to resolve the tasklist's repository root for role lookup, not assume its parent is the root. Source: `src/superclaude/cli/reflect/config.py:308-312` uses the tasklist's parent as git's working directory, while `src/superclaude/cli/branch_roles.py:39` opens the role file relative to the supplied root.
- VERIFIED: the pr-submit default-base row already describes the live repository default and contains no typed branch name. Preserve this behavior rather than inventing a runtime change. Source: `src/superclaude/commands/pr-submit.md:53`.
- VERIFIED: the default-agreement test compares the project instructions, PR template, reflect constant and pre-push hook to one literal base. Update the test without editing the GitHub files or hook. Source: `tests/core/test_default_branch_agreement.py:17-29`.
- VERIFIED: reflect already has precedence tests, and its fixture returns the same fake commit for any merge-base call. Add an assertion about the chosen branch, not just the returned commit. Sources: `tests/cli/reflect/test_base_precedence.py:51-71`, `tests/cli/reflect/conftest.py:59-74`.
- VERIFIED: worker-brief tests exist alongside the launch-prompt tests named by the description. Added these and the reflect precedence tests to the explicit implementation allowlist. Sources: `tests/issue_pipeline/test_brief.py:1-18,64-66`, `tests/cli/reflect/test_base_precedence.py:51-71`.
- Added safety-focused wording checks: preserve worker prohibitions, approval requirements and merge permissions while converting names to roles. Sources: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:20,55`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:30`, `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:5`.
- Added related context from the validated rulings: #716, #992, #1388, #769, #1385 and #1386, with their states from scout.md and reasons from related-issues.md. No duplicate, overlap or dependency was added.
- Added Medium priority because this is a planned feature with existing explicit-base and task-start workarounds. Sources: the Priority rule set in installed `sc-issue-protocol/refs/create.md:90-99` and `src/superclaude/cli/reflect/config.py:98-102`.
- Added the required command order: brainstorm, design, workflow, implement, using each prior output. This is a proposal, not implementation or publication approval. Source: installed `sc-issue-protocol/refs/create.md:80-85`.
- VERIFIED: the current development role names integration; the issue identifies that base as today's value and requires re-reading it at claim time. Source: `.github/branch-roles.conf:5-8`.
- Added a stop condition if the scan cannot pass without converting more files; do not mask the problem with a baseline or broad exception. This preserves the supplied file scope and the requested path-only allowlist.
- Added the drawback that the allowlist needs maintenance and leaves documents outside this slice, plus rollback limited to this issue's changes and regenerated development copies. These are proposed costs and recovery steps, not observed runtime results.
- Added the full and focused regression commands, lint, sync, whitespace and staged-scope checks as future reviewer steps, not claimed passes. Sources: `Makefile:13-15,48-50,110-172,176-178`, project `CLAUDE.md:106-120`, and the test files listed above.
- Added the required distinction between allowed implementation files, workflow-owned `.dev/tasks/` packages and unstaged generated `.claude/` output. Source: project `CLAUDE.md` staging and source-of-truth rules, plus `Makefile:110-172`.
- Assumption: the proposed implementation can stay under 300 changed lines, excluding generated development copies and workflow-owned plan files; exceeding the file scope requires asking first.
- Assumption: preserving the description's "existing fallback" includes explicit-base and task-start precedence and the current unresolved-base error. Because the role reader itself supplies no fallback, design must settle absent-file compatibility before implementation rather than invent a fixed default or weaken validation.
- Assumption: scan roots and precise branch-reference matching are settled during design from the supplied installed-text boundary; this draft does not invent the unavailable design's exact detector or allowlist.
- Assumption: temporary scanned files can prove rejection of a newly typed branch reference without modifying the checkout; the test also proves documents stay outside the scan.
- Analysis limits: tests, lint and sync were not run. Codegraph MCP lookup tools and Augment search were not listed. Used Glob, Grep and Read after the guarded codegraph status check. Codegraph: index_state=fresh, access=cli, checked_at=2026-12-15T09:21:40Z; degraded: graph:unlisted. The status warned that the index was built by an earlier engine; no rebuild was run.
- Negative evidence: Glob found no same-named plugin copies for auggie-review, impact, pr-submit, launch-prompt or merge-gate. Targeted directory listing found no plugin sc-issue-protocol or sc-coordinator-protocol directory. This does not prove that no differently named copy exists; implementation must check before mirroring. No new plugin surface is proposed.
- Negative evidence: the local directory `.dev/designs/20261210-identity-file` is absent according to the targeted directory listing. The design on the other branch was not read or represented as verified. The supplied four-part description is the scope source.
- Negative evidence: recursive Grep queries for branch_roles and repository-default lookup patterns under src returned no matches. Direct Read verified the named reader and reflect files; those search results are not evidence of no callers. A targeted Grep of reflect commands verified that the CLI passes the explicit base to resolve_config without supplying a separate base branch.

## Contradictions

None
