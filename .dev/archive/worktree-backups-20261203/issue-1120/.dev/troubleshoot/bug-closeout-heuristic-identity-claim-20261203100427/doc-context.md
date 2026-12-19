# Documentation Context Card

**Generated**: 2026-12-03T10:06:30Z
**Wave**: 1.5
**Scope**: src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:173

## Release context

- **Release**: None found (one backlog ledger only)
- **Artifacts**: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md
- **Summary**: Nothing under .dev/releases/current/ or complete/ names the closeout scripts. The backlog ledger only records that the coordinator runs branch-landed.sh once per wake and that issue 674 tracks hardening of the closeout spec; it puts no limit on the wording of the identity-check claims.
- **Confidence**: 0.8

## Architectural docs consulted

- `docs/designs/sc-closeout.md` (absolute: /home/coder/workspaces/worktrees/IronClaude/issue-1120/docs/designs/sc-closeout.md) - verdict: `unknown` - design of the match= comparison; line 282 holds one of the two claims under review.
- `docs/designs/issue-closeout-coordinator-route.md` - verdict: `unknown` - consumer of the MERGED and match= output; does not define the identity check.
- `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`, `refs/result.md`, `refs/settle.md`, `SKILL.md` - verdict: `unknown` - consumers or provenance; found by count grep only, not read by the analyst.

> CAUTION: every document above is `unknown` per the Section 2 currency check (no mtimes collected for this run); treat their claims as advisory. The design document is the file this fix edits, and its own line 3 Status text is stale (it says nothing is built).

## Restrictions / decisions that constrain the fix

- `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:29-34` (header comment) - "... a squash or a two-parent merge never does." (the claim under review)
- `docs/designs/sc-closeout.md:282` (design 4.4 step 4) - "A squash merge never passes ... and a two-parent merge never passes ..." (the claim under review); `:286` the merge_differs rule must stay as it is.
- `tests/skills/test_closeout_protocol.py:828-836,941-947` - the script text, comments included, must not contain merge-base, --is-ancestor, branch --merged, rev-list, git log or python3, no em or en dash, no /home/ or /Users/; the file stays executable.
- `tests/skills/test_closeout_protocol.py:3969-3993` - neither script's text may contain worker-release, worker-stop, worker-abandon, worker-start, orchestration send, gh pr merge, git push, git commit, git add, gh issue reopen, gh issue edit, gh api -X or --method.
- `tests/commands/test_closeout_command.py:135-152` - the plugin copy of branch-landed.sh must be byte-identical to the src copy and executable.

## Re-frame signals

- The reported symptom is real but is a wording overclaim: the code (a heuristic whole-second author time plus subject) is documented as exact. The fix is to say what the check guarantees, not to change the comparison.
- The two-parent-merge half of the claim is exact (a merge commit prints no line for `diff-tree -s --format`), so the corrected wording must keep that half.
- Any comment rewording must avoid the forbidden words above, and the plugin copy must receive the identical text.
