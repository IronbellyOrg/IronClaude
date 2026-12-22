# Remediation: Troubleshoot Report (worktree cleanup script keeps or cannot save worktrees wrongly, issue 1342)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1342/.dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/REPORT.md

## Summary

- The worktree cleanup script scripts/worktree_cleanup.py keeps or cannot save worktrees for eleven wrong reasons. The shared cause is a list, count or rule that is narrower or wider than what a worktree really holds.
- Reproduced on the current code: the claim settings file, the sync-dev output styles, a dead session lock file and four generated folders are all classed as unknown ignored state, which rule 5 refuses.
- Read from code: the Orca helper process is judged by its command name, a nested .git in the uv cache counts as another checkout, rule 4 counts every mention of an issue, one secret hit stops the whole save with no way to leave a file out, and a save has no file limit.
- One more cause was found and reproduced: the test test_bad_home_and_symlinked_home_are_not_identity_authority in tests/hooks/test_launch_job_identity.py sets HOME to the relative path relative-home and creates relative-home/.cache/uv/sdists-v9/.git in the repository root.
- Owner answers that bind this change (quoted by the coordinator, 2026-12-21): add a --skip path option for archive and retire; the evidence limit is a named constant of about a couple hundred files per saved package, only critical evidence and summaries are saved and the rest is not saved and is deleted, no split archives; rule 4 counts only the issue named in the branch or folder name and the issues the pull request closes, other mentions are shown but not counted; items 7, 8, 9 and 10 of the 2026-12-14 comment are code fixes in scope; everything belongs in this issue.
- Coordinator findings that are also in scope: the Orca helper orca-ide (covered by the command-line rule), the relative-home test, and the false possible-secret refusals on test and gate logs under .dev/issues (they are not saved).
- Full design: adversarial/merged-output.md (items 6 and 8, amendments A1 to A16, implementer notes, Decisions 1 to 6), candidate-fixes.md, the five hypothesis cards and coordinator-addenda.md, all in the troubleshoot folder named under References.

## Files

- scripts/worktree_cleanup.py: all code points listed below.
- tests/worktree_cleanup/: a new test_claimed_state.py plus the existing exact-text and stub edits listed below, and tests/worktree_cleanup/test_safety.py (the Spy for git clean paths).
- tests/skills/test_closeout_protocol.py: rewrite the pin at lines 6018 to 6021 (a live lock is never whitelisted; the script now names the lock path).
- tests/commands/test_worktrees_command.py: OPTION_ROWS, argument-hint, RULES_UNDER_AS, a new --skip bullet under Will Not.
- tests/hooks/test_launch_job_identity.py: change the test at lines 575 to 581 to run from a temporary folder, and add a guard test that leaves no relative-home folder in the repository root.
- src/superclaude/commands/worktrees.md and docs/user-guide/commands.md: describe --skip, the per-package file limit, the narrower issue count, the lock rule, the generated-folder table and the not-saved gate logs; --skip is for a person only, like --as.

## Requirements by item (code points in scripts/worktree_cleanup.py)

- Item 1 settings file: a pass in gather_facts right after classify_status. The file .claude/settings.local.json is accepted as generated only when it is a regular non-symlink file under a small size cap, strict UTF-8, parses with no duplicate keys and no NaN, and equals the claim content in CLAIM_SETTINGS (a tuple duplicated from the writer src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py, compared after canonical dumping and using is False, not == False). Anything else, including a merge with a person's keys, stays refused. A drift test runs prepare_worker_settings and checks its output is in CLAIM_SETTINGS.
- Item 1 output styles: not a BUILD_OUTPUT_PATHS entry. In the same gather_facts pass a file .claude/output-styles/NAME is accepted only when src/superclaude/output-styles/NAME exists in the worktree and is byte-identical (regular files, no symlink, size cap). A person's own or changed copy stays refused.
- Item 2 Orca helper: in processes_inside and in the note text of scan_processes, ignore an unreadable own-user entry whose command line was read when normpath of argv[0] starts with /opt/Orca/ and a later argument starts with --type= and neither the worktree path nor its real path is in the line. This covers orca-ide and any later name. A missing command line keeps the worktree. The chrome-sandbox rule is unchanged. Tests include the rows from the quality card (opt/Orca dot-dot tricks, no --type, worktree path inside, lookalike folders).
- Item 3 uv cache: a filter after the loop in walk_worktree that drops nested entries whose path parts contain the pair in GENERATED_CHECKOUT_PATHS equal to (.cache, uv). Not all of BUILD_OUTPUT_PATHS.
- Item 4 rule 4: COUNTED_SOURCES equal to (closing reference, branch name, folder name). open_issues keeps an issue only when one of its sources is counted. Mentions (title or body, Orca card comment, Orca reference, Orca linked issue) stay in the issues list and the table and never count. A failed lookup of an uncounted reference becomes a shown note, not a failure; a counted reference still fails closed. Open points to record in the pull request: single-digit issue numbers are not matched by the two to four digit name pattern; Orca linked issues are excluded on a literal reading.
- Item 5 --skip: a repeatable option on archive and retire only, never on list or prune. Whole path components only; empty, dot, absolute, dot-dot and backslash values are refused with exit 64; a skip that matches nothing refuses before anything is written; a skip that cuts through a nested git folder refuses; it applies to save candidates only and never to tracked patches. Skipped paths are never read or hashed, are cleared at retire through the dropped registry, and are recorded in MANIFEST.md.
- Item 6 per-package limit: SAVE_MAX_FILES equal to 200, a named constant, tested at L and L plus 1 with monkeypatch. Order in archive_worktree: enumerate candidates (untracked_dev, ignored_dev, and untracked_outside_dev when a reason is given); remove the anchored not-saved names and the skip matches; expand nested folders per candidate; drop at the limit by unit (a nested git folder is one unit) ranked by class (summaries .md .txt .json .yaml .patch under 1 MiB first), then shallower, smaller, name; never drop anything outside .dev and .superclaude (an overflow there refuses); only then run check_save_paths, digests, nested and secret scans on the kept set. Dropped paths: lexical and containment checks and an lstat of regular file or symlink at drop time; a failing one is left in place and keeps the worktree with a message; separate registry accepted by the git clean check only; the clear step runs when digests or dropped; a MANIFEST-only folder when the kept set is empty; a late drop forces a new folder within the three-folder cap, at the cap it reuses and logs; VERIFIED line gains dropped and limit only when something was dropped. The rank key has no coverage term.
- Item 6 not-saved names: NOT_SAVED_NAME_GLOBS equal to (gate-*.log, gate-*.txt), matched on the file name only for a path exactly .dev/issues/DIGITS/NAME; such files are never read or scanned, do not count toward the limit, are recorded in MANIFEST, and are deleted at retire.
- Item 7 dead lock: only the exact path .claude/scheduled_tasks.lock; JSON with an int pid above 0; the process folder for the running pid exists under proc_root; the lock pid folder raises FileNotFoundError; the lock file is regular, not a symlink, owned by the running user and under a size cap. proc_root (default /proc) is threaded through gather_facts, assess and the retire re-check. Everything else stays refused. The test in tests/skills/test_closeout_protocol.py is rewritten so a live lock is still never whitelisted.
- Item 8 generated folders: GENERATED_FOLDERS_BY_REPO, a fixed table keyed by lowercase owner/repo parsed from the origin, entries anchored at the worktree top: .tmp/vitest-zod-cache, .anti-slop-plugin, .cache/typecheck, out. The implementer reads the exact owner/repo string for IronOrca from that repo and records it. Unknown repos, unreadable or non-GitHub origins keep refusing. SECRET_NAME_RE applies to every path under an entry. A test fails if any entry equals or contains .env, .claude/history, .claude/projects, .serena (except cache) or .git.
- Item 9 message: append a hint naming --as to the changed-tracked refusal in _rule5 when there is no reason; update the exact-text tests.
- Item 10a: _rule5 stops refusing untracked files outside .dev when a reason is given; archive_worktree saves them with the name check, the token check and the URL-password check (first_secret gains a urls flag, required for these paths), and digest parity; they count first and are never dropped.
- Item 10b: resolve_selector also accepts REPOFOLDER/WORKTREEFOLDER compared with the base name of the repo path; a still-ambiguous name stays refused.
- Item 10c: no change (idle floor).
- Relative-home test: tests/hooks/test_launch_job_identity.py test at lines 575 to 581 gets a temporary working folder (monkeypatch.chdir) before the loop; a guard test asserts no relative-home folder is left under the repository root.

## Acceptance

- Run the worktree cleanup tests, the worktrees command test, the closeout protocol test and the hook identity test; the new tests fail on the current code and pass after the change, and the 946 baseline tests of tests/worktree_cleanup still pass apart from the listed exact-text and stub edits.
- The named tests listed in the troubleshoot cards exist and are used as regression checks, including the drift test for CLAIM_SETTINGS, the Spy oracle for git clean paths, the file limit boundary tests, the not-saved gate log test, the refused file among dropped files test and the late drop test.
- Archive of a claimed worktree holding only the claim settings file and the sync-dev output styles prints VERIFIED or nothing to save; a settings file with any other content, an unknown output style file and a live lock still refuse.
- The change is limited to the files listed under Files.
- No new lint or type errors are introduced; the repository test and lint commands named by the Makefile and CLAUDE.md pass.
- The docs listed under Files describe the new option and rules, contain no em dashes or en dashes, and do not name the src superclaude path inside the command file.
- The pull request body lists every design choice that is not an owner ruling as agent default, not an owner ruling: the item 8 table, the four folder entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion, and the single-digit issue pattern.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1342/.dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1342/.dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1342/.dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/tier1-hypothesis.md
- Merged design with amendments: /home/coder/workspaces/worktrees/IronClaude/issue-1342/.dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/adversarial/merged-output.md
- Test breakage list and test designs: /home/coder/workspaces/worktrees/IronClaude/issue-1342/.dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/tier2-quality-engineer-hypothesis.md
- Coordinator follow-ups: /home/coder/workspaces/worktrees/IronClaude/issue-1342/.dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/coordinator-addenda.md
- Impact warning: /home/coder/workspaces/worktrees/IronClaude/issue-1342/.dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/impact/impact.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure, spec section 5.4.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261221-203714 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261221-203714/)
- Review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261221-203714-20261221204130/adversarial/merged-output.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261221-212505 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261221-212505/)
- Review report: .dev/tasks/archive/TASK-WF-remediationSourc-20261221-212505/artifacts/re-review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
