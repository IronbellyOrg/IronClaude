# Remediation: Troubleshoot Report for issue 970 (sc:closeout settle.sh refuses a verdict citing files the evidence lists)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/troubleshoot/bug-closeout-settle-refuses-verdict-20261201042925/REPORT.md

## Summary

- settle.sh refuses a valid verdict because the file-membership check pipes the whole evidence table into grep -Fxq, which quits at the first match. The writer is then killed by SIGPIPE (status 141) and set -u -o pipefail turns that into "file not listed", which surfaces as why=no_verdict.
- It was reproduced through the real script: a 35 KB evidence table refuses a file listed first under the target PR, and a 71-byte table settles. In bash alone the same pipeline refuses at and above about 17 KB (0 of 50 refusals up to 11.7 KB, 50 of 50 at 17.6 KB).
- The fix reads the table without a writer process (a here-string) at settle.sh line 586 and at the four sibling pipelines whose status is tested in an if (lines 140, 285, 286, 288). pipefail stays on, with no set -e and no blanket "|| true".
- The issue also lists ten assignment-form early-exit pipelines (lines 130, 139, 304, 559, 572, 583, 595, 616, 783, 1044). They do not cause the refusal (the captured value stays correct and the status is unused) and are converted as behavior-neutral hygiene inside the issue's stated scope.
- Regression tests use evidence tables far above the failure threshold and must fail on the old script and pass on the fixed one. The plugin delivery parity item of the issue is an owner decision (Option A: record and pin the absence of a plugin mirror, the default; Option B: add a mirror with a byte-parity test).
- Three fix proposals were debated and merged (convergence 100 percent, base: the quality-engineer proposal, sanity review PASS). The merged proposal is adversarial/merged-output.md in the troubleshoot output directory.

## Files

- src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh: the five status-consuming pipelines (line 586 required; lines 140, 285, 286, 288 same defect class) become here-string reads, for example if ! grep -Fxq -- "F$TAB$num$TAB$f" <<<"$table"; then at line 586. The ten assignment-form sites (awk exit at 304, 572, 583, 595; head -n 1 at 130, 139, 559, 1044) become here-strings. The two sites whose writer is a command (616 gh api, 783 jq) capture the output first and take the first line with parameter expansion; line 616 keeps its tr -d '\r' step. No comment text may contain a dash character, "/home/", "src/superclaude" or any word banned by the source-scan tests.
- tests/skills/test_closeout_protocol.py: new tests placed after test_verdict_with_cited_facts_that_are_in_the_evidence_passes. A helper builds 9 extra merged PRs of 100 unique paths of about 200 characters (about 185 KB, unmeasured; fall back to at least 70 KB; the 35 KB with 4 extra PRs case already observed to fail is the minimum red-first case). A parametrized accept test cites the first file under the target PR, a file in a middle PR, a target-plus-linked pair, and the last file (over-fix guard). A refusal test with the same big table uses an absent file, a listed path cut by one character, and a file listed only under another PR, with exit code 1, why=no_verdict and zero writes. A links test runs run_issue with --issue 12 and a PR body of many references (state CLOSED, closing=False) and expects links=closing how=already_closed; a second case with body "#12 " followed by many "#7 " expects links=refs so line 288 is covered. A static scan test asserts no "grep -q" pipe fed by printf remains (pattern chosen when written: any flag group containing q or --quiet; exempt grep with a file argument at lines 163, 169, 173, 183, 320; run it on the fixed script and confirm zero hits).
- tests/commands/test_closeout_command.py: test_closeout_has_no_plugin_mirror (Option A, default) with direct assertions, not inside an is_dir check: the canonical settle.sh exists and is executable; plugins/superclaude/skills holds no sc-closeout directory; plugins/superclaude/commands holds no closeout.md. The docstring says that if a mirror is added this test must be replaced by a byte-parity test over scripts/settle.sh.
- docs/designs/sc-closeout.md: optional one-line "Not changed" note near the plugin mirror rows.
- The .claude mirror copies are produced by make sync-dev and are never staged.

## Acceptance

- Run the new accept cases on the UNFIXED script first and record which fail; then apply the fix and rerun; the three early-position cases are predicted to fail before and pass after, and the last-file case passes in both states.
- uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v passes; then uv run pytest, make lint, make verify-sync and bash -n on src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh pass.
- make build-plugin runs and the plugin copy of settle.sh, if any, is compared byte for byte with the canonical script; a missing plugin script is reported and resolved by the owner decision, never counted as a pass.
- Replay the saved PR #964 evidence and verdict through the fixed script in an isolated harness with fake commands and no live writes, recording the evidence table size first; if the live artifacts cannot be recovered, reconstruct the PR and file records and label the replay as reconstructed. Retain the old-script and fixed-script results.
- The existing test_verdict_cites_only_facts_in_the_evidence case a_file_the_pr_does_not_list, the existing truncated-list case at tests/skills/test_closeout_protocol.py lines 2265 to 2271, test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands stay green.
- Put a 15-row audit table in the pull request body (site, form, status consumed or not, input size class, decision) stating plainly that the ten assignment-form sites are not the cause, and state the plugin parity decision and that existing installs get the fix only after superclaude update or superclaude install --force.
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/troubleshoot/bug-closeout-settle-refuses-verdict-20261201042925/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/troubleshoot/bug-closeout-settle-refuses-verdict-20261201042925/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/troubleshoot/bug-closeout-settle-refuses-verdict-20261201042925/tier2-root-cause-analyst-hypothesis.md
- Merged fix proposal: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/troubleshoot/bug-closeout-settle-refuses-verdict-20261201042925/adversarial/merged-output.md
- Impact report (verdict_load, find_issue, cmd_check: one production call site each inside settle.sh, no test names them; status partial, degraded graph:ambiguous and graph:empty because bash is not indexed): /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/troubleshoot/bug-closeout-settle-refuses-verdict-20261201042925/impact/impact.md
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/issues/970/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
- The closure is NOT PROVEN because this diagnosis changed no code. The plan must carry the missing proofs as acceptance criteria: a fix-applied replay through settle.sh issue that returns code 0 and ISSUE settled; the large-table positive, sibling-negative and mixed fixtures failing before and passing after the fix; and an independent review of the fixed script (the sc:workflow pre-review, the sc:implement final review and sc:reflect in post mode).

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261201-051840 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261201-051840/)
- Review report: .dev/reflect/pre-remediationSourc-20261201052421/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
