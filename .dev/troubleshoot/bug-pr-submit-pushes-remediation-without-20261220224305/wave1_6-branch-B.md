# Wave 1.6 branch B: log-config inspection (analyst result, persisted by the parent on receipt)

The harness flagged the analyst's text as instruction-shaped (pattern `settings-json`, because it names `.claude/settings.json` in a search note). It holds no directive; it is treated as data.

| Config | Type | Reachability | Note |
|---|---|---|---|
| `src/superclaude/pr_submit/run_log.py:88,134-137,67-78` | file (custom JSONL writer `RunLog`, no stdlib logging) | reaches_sink | Every valid event is appended and fsynced to `monitor-run-<PR>.jsonl`. The only filter is that `event_type` must be one of the 45 `EventType` values. No level, no env var, no disable switch. The `pr_not_open` halt has no code producer: SKILL.md tells the agent to append it. |
| `run_log.py:429` | pipeline_config | reaches_sink | Default directory `<cwd>/.dev/pr-monitor/pr-<N>-<ts>/`; `--output-dir` bypasses it. |
| `fsm.py:83,120,174` | argparse `--output-dir` | reaches_sink | Picks the directory only. |
| `SKILL.md:324,326,330,331` | prose protocol | filtered_out | The run log is opened at Wave 0 only for L3 with `--merge-guard draft`; with `off` it is first opened at Wave 1; at `--monitor 0` there is no run log. |
| `SKILL.md:338,339,329` | prose protocol | filtered_out | The `pr_not_open` halt is gated on "L3 with `--merge-guard draft` only". The always-on guard at line 338 reads three fields and none is the PR state. With `--merge-guard off` no `pr_not_open` event is written and nothing blocks the push. This is a skipped check, not a log filter. |
| `src/superclaude/commands/pr-submit.md:57,61` | slash-command table | reaches_sink | Documents `--merge-guard {draft,off}` and `--output-dir`. |
| `pyproject.toml:107-116` | pytest | unknown | No log settings. |
| `tests/pr_submit/conftest.py:84-89`, `.gitignore:257` | fixture, ignore rule | reaches_sink | Tests write the run log to a temp dir; the real run-log folder is untracked. |

Negative evidence (analyst): no `import logging`, `getLogger`, `LOG_LEVEL`, `DEBUG`, `os.environ` or `getenv` in `src/superclaude/pr_submit/*.py`; `.env.example` has no log entries; no `logging.*`, `pytest.ini`, `tox.ini` or `setup.cfg` at the repo root; no `--no-run-log` style switch exists. Not checked: `.github/` workflows and the `Makefile` (a grep of them for run-log or log-level terms found nothing; none was read).

Parent note: the analyst did not read `refs/merge-guard.md` in full. The parent read section 3 (lines 153-159) itself in this run: it states the OPEN read applies "whatever the guard phase is", and SKILL.md loads that ref for draft mode only (line 339).
