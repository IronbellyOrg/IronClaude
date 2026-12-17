## Accuracy check for #819

**Verdict:** current

Checked against `origin/integration` at 1148b90fab69851192de71e8073d09910b3e5d26 (local checkout read; `origin/master` is e20e8cce6d4ed41657556467783f4ffee71f3171), and the pull requests merged since the issue was opened (14 found by a watcher-related search `merged:>=2026-11-24 watcher`, list truncated: no for that search; the unfiltered search that scout.md could not run was not repeated, so PRs that do not mention "watcher" in title or body may be missing).

What could not be checked: the full unfiltered merged-PR list with per-PR changed files (scout.md lookup failed with GitHub 502/504; my filtered search returned titles only, not file lists). For file changes I used `git log --since=2026-11-24 origin/integration -- src/superclaude/cli/issue_watch/ docs/designs/issue-watcher*.md` instead. The local plan files under `.dev/brainstorms/20261120-pr686-unify/` were only grepped for "Q2", not read in full. The "TECHREF:NNNN" and "SPEC.md:NNN" line citations in the issue were not re-checked.

This issue is item W11 only. The issue body also repeats the text of W12 to W15 from #717; those are other issues' work and are listed at the end for context.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Nothing in this item is built yet." / "when a launch outcome is `unknown`, retry once through Orca's operation-id retry" | still true. An `unknown` outcome is recorded (`mark_unknown`) and the cycle ends `launch_unknown`; no code retries. | `src/superclaude/cli/issue_watch/cycle.py:1200-1204` |
| 2 | "`retry_argv` ... is only printed by `status_report`" | still true. `launch.retry_argv` has one caller, `status_report`, which lists `{issue, operation_id, cwd, argv}` for `unknown` entries. | `src/superclaude/cli/issue_watch/launch.py:168-181`; `cycle.py:1446-1463` (only call site, found by grep over `src/`) |
| 3 | "the real argv is confirmed by the live test" (FU-1) | still true: not done. No `docs/designs/issue-watcher-live-test.md` exists; `OPERATION_ID_PATHS` and `OP_UNKNOWN_TEXT` are still marked PROPOSAL, UNVERIFIED. | glob `docs/designs/issue-watcher-live-test*` finds nothing; `launch.py:75-84`; `docs/designs/issue-watcher.md:3` ("never run live") |
| 4 | DES line 103: the retry flag and unknown-outcome reply shapes "are UNVERIFIED" | still true, same line number in the checkout. | `docs/designs/issue-watcher.md:103` (row C16), `:848` |
| 5 | DES line 873: "Q2 accept the full-argv retry form (C20) in place of FR-015's short form." | still true, same line. The code already prints the full-argv form (`--retry-launch <id>` inserted before `--json`). | `docs/designs/issue-watcher.md:873`, `:107` (C20); `launch.py:181` |
| 6 | "I found no owner answer to Q2 in the brainstorm folder." | still true for the brainstorm folder: grep for "Q2" there finds only unrelated review questions (PR 682 review, D08 verdict). Not checked in chat or elsewhere. | grep over `.dev/brainstorms/20261120-pr686-unify` |
| 7 | "FR-21's 'never relaunches' must stay true; ... UNVERIFIED that Orca's retry has that property." | still true as a constraint; the design still lists NG-5 "no automatic Orca retry" and AC-9 "No automatic retry". Building this item changes NG-5 and AC-9. | `docs/designs/issue-watcher.md:76`, `:889`, `:867` (FU-8 gated on FU-1) |
| 8 | Orca's retry needs "the same command from the same directory on the same host" (implied by the cwd stored for the retry) | still true; the entry stores `launch_cwd` and the launcher runs with `cwd=worktree`. | `docs/designs/issue-watcher.md:107`, `:632`; `cycle.py:1446` |
| 9 | Related file `docs/designs/issue-watcher-setup.md` lists FU-8 | still true. | `docs/designs/issue-watcher-setup.md:676` |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1027 | docs(issue-watcher): record the permission mode per session kind and drop the second-approver rule (issue 818, W10) | docs/designs/issue-watcher*.md | None on W11; sibling item W10. |
| #1015 | feat(issue-watch): raise the daily claim cap from 6 to 50 (issue 1013) | src/superclaude/cli/issue_watch/ | None on the retry. Changes the daily cap that FU-11's growth estimate in `issue-watcher-setup.md:679` uses (2,200 a year at the cap is now out of date); matters for W13, not W11. |
| #944, #946, #968 | Implement Status, re-arm, one handoff record per worktree | issue pipeline and issue_watch | No effect on the unknown-launch path found. |
| #851 | open the issue watcher's ship gate | src/superclaude/cli/issue_watch/launch.py (`GOVERNED_LEVELS_ALLOWED`) | No effect on W11; the live launch is gated at the launch level only. |
| #860 | docs(issuecleanup): round 2 alignment review findings | .dev/issuecleanup/b/11/819/findings.md | This is the file the issue's one comment links to. Not read in full. |
| commit 863fb2d6c (issue 816, PR #1031) | alert on three bad cycles, read the audit tail in status, add the shadow check | issue_watch, `issue-watcher-setup.md` | Adds to `status`; no change to the retry list. Not checked line by line. |
| Not known yet | Other merged PRs beyond the watcher search | Not known yet | Not checked (see top). |

### Notes on the sibling text copied into the body (not part of W11)

- W14: "make `check-config` refuse or warn when `state_dir` is not on a local, persistent file system." Partly built since the issue was written or was already partly built: `load_config` rejects a `state_dir` on a network filesystem (`cycle.py:294-295`, list in `NETWORK_FS_TYPES`), and the setup runbook documents it (`issue-watcher-setup.md:98`). Persistence is not checked.
- W12: `slo_numbers` (`cycle.py:1497`) still has no caller in `src/`; the runbook shows an owner-run snippet (`issue-watcher-setup.md:468`).
- W15: `docs/designs/issue-watcher-setup.md` was edited by #1027 and by issue 816 work, so its line numbers and text moved since the issue was filed.

<!-- sc:issue:accuracy-check -->
