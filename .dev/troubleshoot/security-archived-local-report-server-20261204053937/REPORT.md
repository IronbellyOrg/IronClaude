# Troubleshoot Report

**Target**: The archived local report server exposes private coordinator state files instead of serving only the generated report page (scope: `src/superclaude/skills/agent-work-report/scripts/page.py`)
**Type**: security
**Tier reached**: 1
**Confidence**: 0.30
**Status**: partial
**Escalation reason**: forced_by_depth_deep
**Test is wrong**: false
**Behavior is documented**: n/a
**Doc context card**: null (Wave 1.5 did not run; scope stop, not `--no-doc-discovery`)
**Duration**: 480 (approximate seconds, from the 05:39:14Z launch to finalization)
**Date**: 2026-12-04T05:43:55Z

---

## Summary

Status is partial: Tier 2 was recommended by the calibrator and by `--depth deep` but was not run, because the issue's own scope limit says to stop when no active code serves the state folder. No code on this branch serves the coordinator state folder; the archived server code exists only at the git tag `archive/pr-684-agent-work-report`, where it starts Python's stock `http.server` rooted at `.dev/coordinator/`. No code change is proposed on this branch and no remediation tasklist package was built. Calibrated confidence is 0.30 because the library-behaviour part of the claim was read from source, not executed.

## Documentation Context

Wave 1.5 documentation grounding did not run (scope stop). Context came from `--context` only.

- **Relevant refs**: `.dev/issues/719/issue-summary.md`, `.dev/issues/719/analysis/analyze-agent-work-report.md`
- **Documented behavior**: not assessed
- **Restrictions honored**: the issue's scope limit (do not restore the archived skill; stop without a code change when nothing active serves the folder)
- **Restrictions overridden**: None
- **Card path**: none written

## Diagnosability Context

**Verdict**: unknown
**Complexity classification**: non-trivial
**Captured-bytes (failing run)**: n/a

Wave 1.6 did not run (scope stop; this is not a `--no-diagnosability-audit` bypass). The archived server is not running and nothing was captured from it, so there is no failing-run output to audit.

## Diagnosis

**Root cause**: UNDETERMINED — producer menu unavailable

**Cause class**: Insecure default (over-broad document root) in archived, non-shipped code

**Falsifiers**: no `diagnosability-tasklist.md` was emitted, so no discriminator rows exist. The missing observation is a run of the archived or an installed copy (a request for `settings.json` and for the folder, and a request with a wrong Host header) on an operator machine; it was not made.

**Detailed explanation**: The headline is forced to UNDETERMINED because calibrated confidence (0.30) is below 0.5 and no failing-run output exists. What the sources establish, without a causal claim about a running system: the archived `ensure_server()` passes `--directory str(state_dir())` to `python -m http.server`, and `state_dir()` is `.dev/coordinator/` (Evidence 1-2). The Python standard library serves files under the directory root and lists directories (Evidence 4). Nothing in this worktree, `HEAD` or `origin/integration` runs that code (Evidence 5-7).

## Evidence

1. `.dev/troubleshoot/security-archived-local-report-server-20261204053937/artifacts/archived-page-ensure-server.txt:12-21` — archived `page.py:318-327` (peeled commit `d7d645dddd42e49a72a734f9c8b6952bcbcb4527`): `subprocess.Popen([... "http.server", str(REPORT_PORT), "--bind", "127.0.0.1", "--directory", str(state_dir())`
2. `.dev/troubleshoot/security-archived-local-report-server-20261204053937/artifacts/archived-common.txt:5-8` — archived `common.py:59-62`: `def state_dir(): d = repo_root() / ".dev" / "coordinator"`
3. `.dev/troubleshoot/security-archived-local-report-server-20261204053937/artifacts/archived-page-ensure-server.txt:8-9` — archived `page.py:314-315`: `urllib.request.urlopen(REPORT_URL, timeout=3).close()` followed by `return` (any successful answer is accepted as the server)
4. `.dev/troubleshoot/security-archived-local-report-server-20261204053937/artifacts/stdlib-http-server-defs.txt` — stdlib `http/server.py` (CPython 3.11.15) lines 674 `self.directory = os.fspath(directory)`, 780 `def list_directory(self, path):`, 789 `list = os.listdir(path)`, 837 `def translate_path(self, path):`; listing happens only when the folder has no `index.html` (`server.py:781`); behaviour-definition: row 1
5. Command: `ls src/superclaude/skills/agent-work-report` in the worktree → `ls: cannot access 'src/superclaude/skills/agent-work-report': No such file or directory`
6. Command: `git ls-tree -r --name-only HEAD | grep -i 'agent-work-report'` → two research notes under `.dev/tasks/to-do/TASK-TECHREF-observer-sweep-dashboard-20261120-040203/` only (count 2 on both `HEAD` and `origin/integration` `6edf3355ef6b5769af343df9517d9745208374a4`)
7. `.dev/troubleshoot/security-archived-local-report-server-20261204053937/tier1-observation.md` items 3, 4, 5, 8, each with its own scope: (3) `git grep -nE 'http\.server.*--directory|--directory.*coordinator|SimpleHTTPRequestHandler|serve_forever' HEAD -- src plugins scripts tests` hit only the ccsession gateway proxy and test fakes; (8) the wider pattern `http\.server|SimpleHTTPRequestHandler|serve_forever|HTTPServer\(|\b8765\b` over the worktree outside `.git`, `src`, `tests`, `plugins` and `.dev` found no matches, and over `.dev` code files (`*.py *.js *.mjs *.ts *.sh`) matched exactly five ccsession test files, none of which mentions `coordinator`, `--directory`, `translate_path` or `os.listdir`; (4) `ss -ltnp | grep ':8765' || echo 'no listener on 8765'` printed `no listener on 8765`; (5) no copy at `~/.claude/skills/agent-work-report`. The wide pattern was not run over `src`, `tests` and `plugins`.

## Proposed Fix

No causal fix established for this branch, and no code change is proposed here. The security requirements of issue 719 (page-only serving of an isolated copy, exact Host check, no directory listing, report-identity check, no remote fonts, documented server lifetime, URL-token decision, tests) apply only if the skill is restored or an installed copy is patched. That choice belongs to the owner (issue 720, the restore vehicle, is closed as not planned).

Next discriminating observation: inspect each host that may hold an installed or older copy of the skill (including the separate IronFlow copy) and check port 8765 there.

## Risk + Rollback

- **Likelihood of regression**: none; no file on this branch changes.
- **Test coverage of the changed code**: n/a (no change)
- **Rollback**: n/a

The residual risk is outside this repository: an installed copy on another host would still serve the whole `.dev/coordinator/` folder, and this branch cannot see it.

## Follow-up tasks

- Decide the delivery route for issue 719's security requirements now that issue 720 is closed (`Suggested type`: docs). Evidence pointer: `.dev/issues/719/issue-summary.md`.
- Check other hosts for installed or older copies of the skill and for a listener on port 8765 (`Suggested type`: observability).

## Grounding Gaps

- Tier 2 (Waves 3, 4, 4.5) did not run although `--depth deep` and the calibrator recommend it (`forced_by_depth_deep`). Reason: the issue's scope limit in `.dev/issues/719/next-steps.md` says to stop without a code change when no active code serves the state folder, and there is no active code to diagnose further.
- Waves 1.5 and 1.6 did not run (same reason); `doc_context_card_path` and `diagnosability_context_card_path` are null; `diagnosability_verdict` is unknown.
- `--fix` Tier 3 was not offered or run: it needs a success status and a code target; no tasklist package was built.
- Wave 1 grounding used Grep, Read and git only; the Augment search and the graph lookup tools were not used (the graph index describes this working tree, not the archived tag).
- The behaviour claim (stdlib `http.server` serves every file and lists directories) was read from source, not executed; no reproducer ran. The "any Host header" sub-claim has no citation.
- The first negative search covered `src plugins scripts tests`; a wider search over the rest of the worktree was added (tier1-observation.md item 8).
- Installed copies on other hosts, Coder port forwarding of 8765 and live browser DNS-rebinding behaviour were not inspected.
- The hypothesis card was formed inline by the orchestrator (`hypothesis_source: inline`); calibration was by the `confidence-calibrator` agent (`tier1-calibration.md`).

## Next Steps

- No discriminator rows exist (no tasklist was emitted); the missing evidence is a run of an archived or installed copy on an operator machine, which this host cannot make.
- Owner decision needed on how issue 719's security requirements are delivered now that issue 720 is closed as not planned. If the skill is ever restored, apply the requirements as acceptance tests before any restore PR.
- To get Tier 2 anyway, re-run `/sc:troubleshoot` without the scope limit; it would add an executed read-only reproducer of the stdlib behaviour.

## Audit

- **Hypothesis cards**: `.dev/troubleshoot/security-archived-local-report-server-20261204053937/tier1-hypothesis.md`
- **Calibration**: `.dev/troubleshoot/security-archived-local-report-server-20261204053937/tier1-calibration.md`
- **Adversarial artifacts** (Tier 2 only): Not invoked — Tier 2 not run
- **Self-review** (Tier 2 only): Not run
- **Task file** (Tier 3 only): none
- **Audit log**: `.dev/troubleshoot/security-archived-local-report-server-20261204053937/audit.log`

## Pipeline Hardening Closure

HC0 not run — applicability unassessed (scope stop). No hardening cards were written.

**Applicable**: false (default, not an HC0 decision)
**Closure verdict**: not_applicable
**Waiver status**: none
**Backtest status**: not_run
**Off-path review**: not_required
