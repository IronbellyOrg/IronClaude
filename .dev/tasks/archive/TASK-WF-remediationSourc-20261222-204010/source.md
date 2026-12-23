# Remediation: Troubleshoot Report for issue 1622 (six open review findings from PR 1610 on the governed pre-push ignore check)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1622/.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/REPORT.md, as ruled by the coordinator on 2026-12-22 (audit.log), including the F2 closure of f2-closure-result.md in the same folder. Source files only; never install a hook, never stage anything under .claude/.

## Summary

On the unchanged version 5 launch-level pre-push hook (src/superclaude/hooks/scripts/launch-level-pre-push.sh), probes in a fixture observed the following. A symlinked core.excludesFile is hashed as irregular on both sides, so emptying its target after the claim lets a push of an ignored path through (F1). A forged refs/remotes ref on a new branch hides a leak commit because both new-ref walks use --not --remotes (F2). A nested rule directory renamed away and back, and info/exclude blanked and restored, both inside the ignore decision, are not seen by the rule-file stat check (two shapes of F3; the ordinary rule-file swap is already refused by an existing test, so it needs no change). A shallow file toggled inside the history walk lets an ignored path into remote history, and a persistent shallow file is not refused by the hook (F4). An excludes path that ends in a newline is hashed from a stripped decoy (F5). A backslash in a path makes the hook hash word unreadable against the claim digest and refuses a clean push (F6). A closure for F2 that excludes only the object ids reported by git ls-remote for the push remote was tested in the fixture: the forged ref is refused, a clean new branch is allowed, an unreachable remote is refused with a clear message, and a clean branch is allowed while the remote holds a commit the clone never fetched.

## Files

- src/superclaude/hooks/scripts/launch-level-pre-push.sh (version line 2 from 5 to 6; l2_fhash, l2_exclude_state, l2_grafts, l2_rule_recheck, l2_rule_changes, l2_candidates, the header comment; keep the L2_GIT=/usr/bin/git seam at line 26)
- plugins/superclaude/hooks/scripts/launch-level-pre-push.sh (byte-identical mirror)
- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py (_l2_exclude_hash, _l2_exclude_state, L2_VERSION_LINE)
- tests/hooks/test_launch_level_pre_push.py (regression tests; the probe functions of the run folder are the failing-first versions)
- tests/hooks/test_launch_level_pre_push_records.py (the arguments-are-ignored test and any test that runs a new-branch stream without a URL argument)
- tests/hooks/test_launch_level_pre_push_probes.py (only if one of its tests runs a new-branch stream without a URL argument)
- tests/skills/test_issue_l2_install.py
- tests/cli/test_install_hooks.py (L2_VERSION_LINE and L2_HOOK_SHA256)
- tests/hooks/fixtures/launch-level-pre-push-v5.sh (new, digest-pinned copy of the version 5 hook, next to the untouched v4 fixture)
- CHANGELOG.md
- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md and docs/designs/sc-issue-launch-level-hook.md (the lines that name version 5, and the header promise about the network)
- docs/developer-guide/release-pipeline.md (only the line that names the pre-push hook version)
- docs/developer-guide/branch-protection.md (only the line that names the pre-push hook version)

## Fix per finding

- F1 and F6, hook l2_fhash: use [[ -f $1 ]] without the symlink exclusion so a link to a regular file is hashed (a dangling link, loop, directory or pipe stays irregular), and hash by standard input with sha256sum 2>/dev/null <"$1" so the printed name is a dash and a backslash name is never escaped; rewrite the comment at lines 550 to 551. Python _l2_exclude_hash: lstat; for a link, os.stat it and return irregular if that raises; a non-regular result is irregular; then read and hash as today.
- F5, hook l2_exclude_state: read the git config value with a status suffix (printf '.%d' "$?"), remove exactly one trailing newline, keep the refusal when a newline remains. Python _l2_exclude_state: removesuffix of one newline on the top, common and excludes values and return None when a newline remains.
- F4: keep the common directory found in l2_grafts in L2_COMMON; add l2_shallow that refuses with PATHS-UNKNOWN 'history is shallow' when the common directory has a shallow file or link (git treats an empty file as shallow too); call it at the end of l2_grafts, after l2_rule_changes, after l2_candidates and first in l2_rule_recheck. A marker that exists only inside one git call is a stated residual; its test records the observed outcome.
- F3 exclude sources: record stat -L -c '%i %s %z' of info/exclude and the excludes file inside l2_exclude_state, compare in l2_rule_recheck before the second baseline call; a missing file is recorded empty and compared equal, never refused.
- F3 nested rule directory: record the identity ('%i %z') of the directory that holds each rule file with the existing rule-file stat and compare it in l2_rule_recheck. This is a new check that has not been run. It must be proven by the failing-first regression test (the nested rule directory renamed away and back during check-ignore must be refused after the change and was allowed before), or the plan reports the shape as not covered with the observed result. Ancestors above the immediate directory are a stated residual.
- F3 ordinary rule-file swap: no change (the existing test test_rule_file_swapped_while_git_decides already refuses it).
- F2: in l2_rule_changes and l2_candidates replace --not --remotes by the object ids that git ls-remote --refs reports for the push URL (the hook's second argument, which git passes as the URL the push really uses, so a worker cannot point the lookup at another repository by editing remote.NAME.url while pushing elsewhere through pushurl; read it at the top of the script, refuse a new-branch push when it is empty or starts with a dash, and pass it after -- so it can never be read as an option; the fixture probe used the first argument, the remote name, and that is replaced), kept only when git cat-file --batch-check says the clone holds them as a commit or tag; run ls-remote once per push; when ls-remote fails refuse with PATHS-UNKNOWN naming the failure status. Record in the header and in the design document that a push of a new branch now reads the remote's refs and that the second argument is no longer ignored for a new branch (the existing test test_option_named_remote_and_args_are_ignored in tests/hooks/test_launch_level_pre_push_records.py pins that arguments are ignored: its updates-only rows stay valid, its name and comment are updated, and a new test shows that a new-branch push whose URL argument starts with a dash is refused without any ls-remote call). Residual risks to state in the PR and the changelog: a remote that needs credentials the cleared environment lacks refuses every governed new-branch push; the number of remote refs may exceed the argument or record caps (consider listing only refs/heads and refs/tags); neither was tested. The F2 tests are the four functions of probes/test_f2_closure_probe.py rewritten as repository tests. Existing tests that run the hook directly on a recorded new-branch stream without a remote argument (for example tests/hooks/test_launch_level_pre_push.py test_no_write_no_network uses update streams only, others may differ) must pass the remote name as the hook argument; that adjustment is part of this finding.
- Release cascade: hook version 5 to 6 (source and plugin mirror byte-identical), L2_VERSION_LINE in orca_worktree.py and tests/cli/test_install_hooks.py, L2_HOOK_SHA256, the new v5 fixture with its digest test, the docs lines that name version 5, and a CHANGELOG sentence that no existing install is covered until a person claims again. Run make sync-dev then make verify-sync; stage only the src and plugins side.

## Acceptance

- For each of F1, F4 (persistent file), F5, F6, F3 exclude sources, F3 nested rule directory and F2 a regression test exists that fails on the version 5 hook and passes on the version 6 hook, each with a clean control that stays allowed; where a shape cannot be closed the test records the observed outcome and the plan reports it as not covered
- The hook and _l2_exclude_hash still agree on an unchanged excludes file (a symlinked file, a path with a backslash, an unset path and an ordinary file all give the same word on both sides)
- These existing tests keep passing unchanged: test_allowed_new_branch, test_allowed_new_branch_no_remote_refs_clean, test_refused_forged_tracking_ref_on_update, test_rule_file_swapped_while_git_decides, test_graft_made_after_the_check_cannot_hide_a_commit, test_hostile_home_config
- uv run pytest tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_pre_push_probes.py tests/hooks/test_launch_level_pre_push_records.py tests/cli/test_install_hooks.py tests/skills/test_issue_l2_install.py tests/identity/test_staging_parity.py -q passes
- uv run pytest tests/skills/test_issue_protocol.py -q, make lint and make verify-sync pass
- The change is limited to the files listed under Files
- No new lint or type errors introduced
- The pull request body names issue 1622 once and says Refs (not Fixes), because the residuals above leave some review threads without a full fix

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1622/.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1622/.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/audit.log
- Hypothesis card (chosen, runtime evidence): /home/coder/workspaces/worktrees/IronClaude/issue-1622/.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/tier2-probe-evidence-hypothesis.md
- Captured probe output: /home/coder/workspaces/worktrees/IronClaude/issue-1622/.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/observations.jsonl
- F2 closure result and probe: /home/coder/workspaces/worktrees/IronClaude/issue-1622/.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/f2-closure-result.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1622/.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/impact/impact.md
- Criteria of the issue: /home/coder/workspaces/worktrees/IronClaude/issue-1622/.dev/issues/1622/criteria.md

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: latched
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
