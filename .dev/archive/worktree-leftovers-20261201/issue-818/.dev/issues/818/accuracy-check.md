## Accuracy check for #818

**Verdict:** out_of_date

Checked against `origin/integration` at 488b1dda8, and the pull requests merged since the issue was opened (97, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Nothing in this item is built yet." | still true | `grep -i "permission"` over `src/superclaude/cli/issue_watch/*.py` finds only the collaborator query (`generate.py:12,123`) and a file-open comment (`record.py:396`); no code reads or records a launched session's permission mode. |
| 2 | "the S17 record names the observed permission mode of the launched session" / "state it in the go/no-go record" | changed | There is no S17 record to write into. The unification plan is superseded by the merged watcher design (R38, per `.dev/issuecleanup/b/11/818/findings.md`). The real home is the live-test record `docs/designs/issue-watcher-live-test.md`, which does not exist (`ls` fails). The setup runbook says the owner commits it (`docs/designs/issue-watcher-setup.md:619`). |
| 3 | "SETUP section 14.2 (`origin/master`): 'Do not add a second approver before FU-6. Per-actor permission checks inside the launched session are not built.'" | still true | `docs/designs/issue-watcher-setup.md:629` has the sentence; `:628` says "Record the mode you saw"; `:674` and `docs/designs/issue-watcher.md:865` list FU-6 "Before a second approver". |
| 4 | "adding a second approver is refused or flagged until a check exists" | changed (conflicts with built behaviour) | `src/superclaude/cli/issue_watch/defaults.py:28` `BUILTIN_APPROVER_LOGINS = ("ironbelly", "clayphi")`, used at `generate.py:234`, so the generated config already holds more than one approver. `cycle.validate_approvers` (`cycle.py:323`) accepts any number of ids; `cli.py:214-224` check-config only warns `approver_is_launch_account`. A refusal would reject the generated config. Open #753 says every maintainer and admin must always be allowed to approve. |
| 5 | "the plan keeps the approver list (S11-F28), so a second approver stays possible; D01 text says 'an allowed approver' (`DECISIONS.md:152`)" | still true | `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md:152` has that text. |
| 6 | "Current plan (local files, not pushed): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` ... `DECISIONS.md` (43 recorded decisions) ... `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`" | changed | These files are now tracked on `origin/integration` (`git ls-tree` lists `spec/SPEC.md`, `spec/FOLLOW-UPS.md`, `DECISIONS.md`, `sections/section-11.md`). The "not pushed" note is out of date. The plan itself is superseded by the merged watcher design (R38). |
| 7 | "Pull request 697 ... and the follow-up issues 698 and 699" | changed | #698 is now CLOSED (the issue pipeline and watcher share the approvers file at `issue_pipeline/stage_predicates.py`, so the earlier sequencing worry no longer holds). |
| 8 | "Parent issue: #717 ... Sister issues ... coordinator #716, TUI dashboard #718" | still true | #717 is OPEN; #823 (W15 runbook, which would quote the mode) is OPEN; #722 (shared login, limits what "per-actor" means) is OPEN. |
| 9 | Premise that the launched session's mode is still unobserved ("read the permission mode of the session the poll launches during the live test") | still true, with a new fact | The launch argv carries no permission flag: `launch.py:144` `launch_argv` returns the 12-element argv, pinned by `tests/issue_watch/test_launch.py:169-174` (no `--dangerously-skip-permissions`, no `--permission-mode`) and `test_security_invariants.py:16` (T10). The live test has not run, so no mode was observed. |
| 10 | Implied: the ship gate is closed so only Pipeline None launches | changed | `launch.py:48` `GOVERNED_LEVELS_ALLOWED = True` (PR #851, "open the issue watcher's ship gate"). Governed levels can now launch, so the mode record matters more than it did on 2026-11-24. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #851 | feat(issue): open the issue watcher's ship gate after the launch-level observations (#394, #441) | `src/superclaude/cli/issue_watch/launch.py` | Ship gate is open (`GOVERNED_LEVELS_ALLOWED = True`); the permission-mode record is now more urgent. |
| #860 | docs(issuecleanup): round 2 alignment review findings for issues 782 to 823 | `.dev/issuecleanup/b/11/818/findings.md` | Records that the "block a second approver" half conflicts with R4, #753 and the generated approver list; recommends standing alone with the block half removed, or folding into #823. |
| #759 | fix(issue-watch): retry first-run setup for a config left disabled by a failed first run (#751) | `src/superclaude/cli/issue_watch/*` | Touches the watcher area; no effect on the permission-mode or approver claims. |
| #850 | feat(issue): the claim stops while a blocked-by issue is open | `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | No effect on the issue's content. |
| 92337992f, d50de8e6e, 8a4d6046f, a7697c957 (issue 891 and PR 944 follow-ups, in `git log origin/integration -- src/superclaude/cli/issue_watch`) | Implement Status and stepwise Status movement; approver's Status move re-arms an Implement claim | `src/superclaude/cli/issue_watch/*` | Approvers now also gate Implement re-arming, so the approver set matters in more places; the FU-6 precondition is unchanged. |
| #983 | feat(ccsession): serve agent requests outside the role tier limit (issue 932) | `src/superclaude/skills/ccsession-tag/*` | No effect (model routing, not permissions). |

<!-- sc:issue:accuracy-check -->
