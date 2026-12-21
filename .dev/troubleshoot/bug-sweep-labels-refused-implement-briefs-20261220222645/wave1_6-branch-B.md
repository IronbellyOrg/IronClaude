# Wave 1.6 Branch B (log-config inspection), returned by troubleshoot-analyst, persisted by parent

branch: B  degraded: false  query_target: logging configuration for the sweep package and whether rows[].policy reaches a sink.

| config_path | config_type | framework | effective_level | location |
|---|---|---|---|---|
| pyproject.toml | pipeline_config | pytest | none set (no log_level, log_cli, log_file) | pyproject.toml:107-116 |
| .github/workflows/test.yml | pipeline_config | GitHub Actions + pytest | none (only -v, --tb=short) | .github/workflows/test.yml:47 |
| Makefile | pipeline_config | make + pytest | none | Makefile:15, 20, 39 |
| src/superclaude/cli/swarm/config.py | file | swarm package (different package) | INFO, swarm only; not wired to sweep | swarm/config.py:110 |

reachability_verdict for rows[].policy: reached_sink = true, sink_kind = report file (text and paired .json) in the sweeps output folder, plus the JSON payload on stdout (commands.py:668). It does not reach a log. No log level, config or env var can turn the value on or off; the datum is deterministic and appears only in report JSON (rows[].policy) and in unit tests calling policy_of directly.

Path to sink: classify.py:1140 `ClassifiedRow(policy=policy_of(row))`; report.py:1028 JSON `"policy": r.policy`; report.py:652 text mapping `"frozen" if r.policy == "frozen" else "unknown"`; module.py:112-116 publishes text and JSON; commands.py:668 `click.echo(payload)`.

Negative evidence: no logging, structlog, loguru, warnings.warn or print in src/superclaude/cli/sweep (only `fingerprint(` substring matches at contract.py:136 and module.py:300); no log keys in pyproject.toml, .github/workflows or .env.example; no Dockerfile, docker-compose, logging.yaml or log_config.py.

Worker did not read: policy_of and _freeze_codes bodies (out of its lens), boundary-guard.yml and contract3-generator-constraint-lint.yml in full, .env.example in full.
