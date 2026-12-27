# Outcome of each finding (issue 1764, part 1)

"Fixed" means fixed by this pull request. Commits: `1a241c24f3` for every fixed finding; `9011da953b` adds the non-mapping case of C-0595. A test named after a fixed high or medium finding fails on the old code.
No file is removed, moved or merged, so no reference search was needed: which rollout stages are finished is not known.
No follow-up issue is filed (owner's order), so "known note" is used where the issue names a follow-up issue.

| Finding | Outcome |
|---|---|
| C-0312 | Not a defect: `tests/cli/reflect/fixtures/__init__.py` is an empty package marker |
| C-0382 (high) | Fixed: a preview never opens a window. Test `test_tmux_preview_launches_nothing` |
| C-0383 (high) | Fixed: the old exit file is removed before launch. Test `test_tmux_never_reports_an_old_result` |
| C-0384 (high) | Known note: how reviewers' findings fail the check is left to part 2 of this issue |
| C-0449 (medium) | Fixed: unlisted model names count as one vendor. Test `test_two_unrecognised_reviewers_are_not_vendor_diverse` |
| C-0450 (medium) | Fixed: old scoring files are removed first. Test `test_scorer_never_reads_an_old_contract` |
| C-0451 (medium) | Known note: test-only route switch fixed; --fix and the other flags still have no effect, left to part 2 |
| C-0452 (medium) | Fixed: `--resume` skips only when nothing changed. Test `test_resume_audits_again_after_any_change` |
| C-0591 | Fixed: leftover session and failed launch give a message and exit 2; the window runs this interpreter |
| C-0592 | Fixed: snapshot checkout and removal get 600 seconds |
| C-0593 | Fixed: a base starting with `-` is refused |
| C-0594 | Not a defect: untracked files are skipped on purpose (`_audit_tree_dirty`, "Untracked entries (??) do not make the audit tree dirty"). The first status line is now read whole |
| C-0595 | Fixed: an infinite or unreadable deviation count blocks |
| C-0596 | Fixed: the scorer gets only the time the reviewers left |
| C-0597 | Fixed: only the top block is read or rewritten |
| C-0598 | Fixed: a preview that finds a blocker exits 2 |
| C-0657 | Fixed: the unreachable branch is gone |
| C-0669 (medium) | Fixed: the route depends on the depth only, so tests and real runs choose alike. Test `test_uses_ensemble_route_truth_table` |
| C-1050 | Fixed: both skill checks now also run on a clean checkout |
| C-1148 | Fixed: the missing default folder is dropped |
| C-1154 | Known note: the replay scripts stay, because which rollout stages are finished is not known |

## Other known notes

- `--resume` excuses untracked files in the output folder only; staged or older output forces a new audit.
- An infinite `citations_dropped` still crashes (it does not pass).
- `--resume` does not notice changes git does not report (an ignored or outside `--spec` file), or a different `--spec`, `--base` or `--depth`.

## Files changed outside the allowed list

- Changed outside the issue's file list (`cli/reflect`, `tests/cli/reflect`, the reflect scripts and their tests): `docs/guides/reflect-cli-tools-guide.md` and `docs/testing/release/guides/D12-reflect.md` (they describe the changed preview and resume behaviour), and `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `src/superclaude/commands/reflect.md`, `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` (they describe `--fix`, which has no effect yet).
