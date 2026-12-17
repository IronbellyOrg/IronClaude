# Hypothesis: the whole-state-folder exposure exists only in the archived page.py (tag archive/pr-684-agent-work-report); this branch has no code that serves the coordinator state folder, so there is nothing active to fix

**Agent**: root-cause-analyst
**Tier**: 1
**Timestamp**: 2026-12-04T05:40:45Z
**Cause class**: Insecure default (over-broad document root) in code that is archived, not shipped
**Claim class**: `mixed` — the archived-source reading is static; "stdlib http.server serves every file under --directory and lists directories" is library behaviour
**Evidence class**: `source_static` — git objects and tracked files were read; nothing was executed
**Verdict direction**: `AFFIRM`
**Consistency with docs**: not_applicable
runs-in=unknown

## Claim

The archived `ensure_server()` starts Python's stock `http.server` with `--directory` set to `state_dir()`, which is `.dev/coordinator/`, so every file in that folder and its directory listing are served on 127.0.0.1:8765 to any local client that sends any Host header. That code exists only at the tag `archive/pr-684-agent-work-report`; the working tree, `HEAD` and `origin/integration` carry no copy of the skill and no other code that serves the coordinator folder. The security finding is therefore real for any archived, installed or restored copy, and requires no code change on this branch.

## Evidence

- `src/superclaude/skills/agent-work-report/scripts/page.py:318-327` at tag `archive/pr-684-agent-work-report` — `subprocess.Popen([sys.executable, "-m", "http.server", str(REPORT_PORT), "--bind", "127.0.0.1", "--directory", str(state_dir())], ...)` (captured in `artifacts/archived-page-ensure-server.txt`)
- `src/superclaude/skills/agent-work-report/scripts/common.py:59-62` at the same tag — `state_dir()` returns `repo_root() / ".dev" / "coordinator"` (captured in `artifacts/archived-common.txt`)
- Command: `ls src/superclaude/skills/agent-work-report` in the worktree → `No such file or directory`; `git ls-tree -r --name-only HEAD | grep -i 'agent-work-report'` → two research notes under `.dev/tasks/to-do/TASK-TECHREF-observer-sweep-dashboard-20261120-040203/` only
- behaviour-definition: row 1 (stdlib `http/server.py` lines 673-674, 780-789, 837)

## Proposed Fix

No code change on this branch. The security requirements of issue 719 (page-only serving, exact Host check, no listing, report-identity check, no remote fonts, server lifetime, token decision) apply only if the skill is restored or an installed copy is patched, and that decision belongs to the owner (issue 720 was closed as not planned).

- No file on this branch would change.
- Existing: none; new tests belong with any future restore.

## Confidence

Self-reported confidence: 0.6

Per-dimension self-assessment:
- Evidence grounding: 1.0 — the archived lines and the negative greps are quoted
- Runtime check: 0.5 — source_static evidence for a library-behaviour claim; self-capped at 0.65 per the filling rule
- Symptom coverage: 0.5 — covers "archived code exposes the folder" but not what older installed copies on other hosts do
- Reproducibility fit: 0.5 — no repro is possible, the code is not running
- Fix directness: 1.0 — no fix is warranted on this branch
- Domain coherence: 1.0 — security claim is consistent with the archived design comment at page.py:309

## Risks

If a copy of the skill exists on another host (an installed copy, the separate IronFlow copy), this branch cannot see it, so "nothing active" is true only for this repository.

## If I'm wrong, it's probably because...

An installed copy of the skill exists on an operator machine that this host cannot inspect.

## Falsification standard

A tracked file on `HEAD` or `origin/integration` that starts an HTTP server rooted at `.dev/coordinator` (the command `git grep -nE 'http\.server.*--directory|--directory.*coordinator|SimpleHTTPRequestHandler' HEAD -- src plugins scripts tests` returning such a hit) would prove the "nothing active" part wrong; it returned only the ccsession-tag proxy and test fakes.

## Evidence classification

- **Claim class**: mixed — static source reading plus stdlib behaviour
- **Evidence class**: source_static — files read, none executed
- **Runtime check performed?**: no — the run-site is unobservable (OBSERVE-VIA: nobody) and starting a server is outside a read-only diagnosis
- **If REFUTE verdict, coverage statement**: not a REFUTE verdict

## Alternatives considered

- The ccsession-tag gateway proxy (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1110`) serves a different purpose (model alias proxy) and is not rooted at the coordinator folder; rejected as the exposure.

## Grounding gaps

- Installed copies on other hosts, Coder forwarding of port 8765 and live browser rebinding behaviour were not inspected.
- Wave 1.5 documentation grounding and Wave 1.6 diagnosability audit did not run (scope stop); see audit.log.
