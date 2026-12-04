# Tier 1 observation

No repro available: run-site unobservable (OBSERVE-VIA: nobody). The archived server is not running on this host and no copy of the skill is installed, so nothing was executed. All findings are static reads of git objects and tracked files.

## Captured observations (command + output)

1. `ls src/superclaude/skills/agent-work-report` in the worktree -> `ls: cannot access 'src/superclaude/skills/agent-work-report': No such file or directory`
2. `git ls-tree -r --name-only HEAD | grep -i 'agent-work-report'` -> only `.dev/tasks/to-do/TASK-TECHREF-observer-sweep-dashboard-20261120-040203/research/05-agent-work-report-living-report.md` and `.dev/tasks/to-do/TASK-TECHREF-observer-sweep-dashboard-20261120-040203/scope/03-agent-work-report.md`. The same count (2) was printed for `origin/integration` (6edf3355ef6b5769af343df9517d9745208374a4).
3. `git grep -nE 'http\.server.*--directory|--directory.*coordinator|SimpleHTTPRequestHandler|serve_forever' HEAD -- src plugins scripts tests` -> hits only in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1110`, `tests/skills/api_error_fake_worker.py:158`, `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py`; none is rooted at `.dev/coordinator`.
4. `ss -ltnp | grep ':8765'` -> `no listener on 8765`
5. `ls -d ~/.claude/skills/agent-work-report` -> `No such file or directory`
6. `gh issue view 720 --repo IronbellyOrg/IronClaude` -> `CLOSED NOT_PLANNED [FEATURE] Restore the agent-work-report skill, trimmed and fixed ...`
7. Archived source at tag `archive/pr-684-agent-work-report` (peeled `d7d645dddd42e49a72a734f9c8b6952bcbcb4527`), captured in `artifacts/archived-page-ensure-server.txt` and `artifacts/archived-common.txt`:
   - `page.py:308` `def ensure_server():` with docstring `Serve .dev/coordinator on 127.0.0.1 ...`
   - `page.py:314` `urllib.request.urlopen(REPORT_URL, timeout=3).close()` then `return` (any successful answer is accepted as the server)
   - `page.py:318-327` `subprocess.Popen([sys.executable, "-m", "http.server", str(REPORT_PORT), "--bind", "127.0.0.1", "--directory", str(state_dir())], ...)`
   - `common.py:59-62` `def state_dir(): d = repo_root() / ".dev" / "coordinator"`
   - `common.py:404-405` `REPORT_PORT = 8765`, `REPORT_URL = f"http://127.0.0.1:{REPORT_PORT}/report.html"`
   - `templates/report-template.html:7-10` the `overview-sha256` marker and Google Fonts links (`fonts.googleapis.com`, `fonts.gstatic.com`)

8. Wider negative search (calibrator Notes asked for it): Grep for `http\.server|SimpleHTTPRequestHandler|serve_forever|HTTPServer\(|\b8765\b` over the whole worktree excluding `.git`, `src`, `tests`, `plugins`, `.dev` -> `No matches found`. The same pattern plus `createServer` over `*.py, *.js, *.mjs, *.ts, *.sh` under `.dev` -> hits only in `.dev/issues/392/e2e/run.py`, `.dev/tasks/done/TASK-WF-makeTheAliasOnly-20261105-051649/artifacts/t9-scratch/test_alias_exports_scratch.py`, `.dev/tasks/done/TASK-WF-remediationSourc-20261106-121243/artifacts/capture_shim.py` and `runtime_probe.py`, and `.dev/troubleshoot/deployment-ccsession-proxy-4114-stalls-20261102031709/live-check/orca_close_repro.py` (ccsession gateway test fakes on `127.0.0.1` port 0 where shown; none rooted at `.dev/coordinator`). The first pass (head_limit 20) of the `.dev` prose hits is brainstorm documents that describe the archived server, not code.

## Behaviour definitions

Source: `/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/http/server.py` (captured in `artifacts/stdlib-http-server-defs.txt`):

- `673:            directory = os.getcwd()`
- `674:        self.directory = os.fspath(directory)`
- `780:    def list_directory(self, path):`
- `789:            list = os.listdir(path)`
- `804:        title = f'Directory listing for {displaypath}'`
- `837:    def translate_path(self, path):`

Row 1 of `behaviour-definitions.md` binds to these lines.
