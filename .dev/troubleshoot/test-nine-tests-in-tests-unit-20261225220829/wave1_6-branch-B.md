Persisted by the parent from the worker's returned result (14 hits; condensed to one line each). Paths under /home/coder/workspaces/worktrees/IronClaude/issue-1903/.

{"branch":"B","query_target":"the proxy (audit, curation, import models) and models.py (load, _read) as run under pytest","degraded":false,"hits":[
{"config_path":"pyproject.toml","config_type":"file","framework":"pytest","effective_level":"pytest defaults; no log_cli, log_level or log_file; addopts --strict-markers --tb=short","location":"pyproject.toml:102-110"},
{"config_path":"Makefile","config_type":"file","framework":"make / pytest","effective_level":"`uv run pytest`, no flags or variables added","location":"Makefile:14-16"},
{"config_path":".github/workflows/test.yml","config_type":"pipeline_config","framework":"GitHub Actions / pytest-xdist","effective_level":"-v --tb=short -n auto --dist worksteal; env only CI_LANE and CI_SHARD","location":".github/workflows/test.yml:118-122"},
{"config_path":"tests/conftest.py","config_type":"file","framework":"pytest conftest","effective_level":"no logging fixture for this component","location":"tests/conftest.py:175-210"},
{"config_path":"tests/unit/conftest.py","config_type":"file","framework":"pytest conftest","effective_level":"file does not exist","location":"tests/unit/conftest.py (absent)"},
{"config_path":"tests/unit/test_ccsession_tag.py","config_type":"env_var","framework":"autouse fixture","effective_level":"fresh empty XDG_CACHE_HOME per test; CCSESSION_MODELS_REFRESH=0","location":"tests/unit/test_ccsession_tag.py:51-52"},
{"config_path":"tests/unit/test_ccsession_tiers.py","config_type":"env_var","framework":"autouse fixture","effective_level":"same","location":"tests/unit/test_ccsession_tiers.py:115-116"},
{"config_path":"GW_PROXY_LOGFILE / XDG_CACHE_HOME","config_type":"env_var","framework":"proxy audit log","effective_level":"every audit() line is written; path read once at import","location":"src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:90-94"},
{"config_path":"audit() sinks","config_type":"file","framework":"proxy audit function","effective_level":"stderr plus log file; a file write error is swallowed","location":"src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:151-179"},
{"config_path":"CCSESSION_DIR","config_type":"env_var","framework":"proxy import path","effective_level":"decides which models.py is loaded; nothing records the folder used","location":"src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:209-212"},
{"config_path":"XDG_CACHE_HOME (models.py)","config_type":"env_var","framework":"models.py cache folder","effective_level":"where the downloaded list is looked for","location":"src/superclaude/skills/ccsession-tag/models.py:134-136"},
{"config_path":"CCSESSION_MODELS_VERBOSE","config_type":"env_var","framework":"models.py refresh command","effective_level":"off unless set; not on the proxy's import path","location":"src/superclaude/skills/ccsession-tag/models.py:1054-1055"},
{"config_path":"models.py status command","config_type":"file","framework":"models.py command line","effective_level":"the only place that prints the data source label","location":"src/superclaude/skills/ccsession-tag/models.py:1216-1219"},
{"config_path":"proxy health report","config_type":"file","framework":"health endpoint","effective_level":"reports the data version only","location":"src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:661"}
],"reachability_verdicts":[
{"file_path":"src/superclaude/skills/ccsession-tag/models.py","line":222,"verdict":"filtered_out"},
{"file_path":"src/superclaude/skills/ccsession-tag/models.py","line":243,"verdict":"filtered_out"},
{"file_path":"src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py","line":151,"verdict":"filtered_out"}
]}

Worker's summary: no existing signal about the data source reaches pytest's output or a file when the fallback is taken. Not checked by the worker: no Augment call; how the `shim` fixture starts the proxy; src/superclaude/pytest_plugin.py.
