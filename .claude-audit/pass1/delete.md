# Delete candidates (9 files)

Recommendations only. Nothing was deleted. Each line is the scanning agent's own evidence.

- `docs/Templates/__init__.py` (batch 17): empty, outside package and tests, no loader found (grep: 0 references outside `.dev/`, pattern: "docs/Templates|docs\.Templates")
- `docs/swarm/lens-contribution-policy.md` (batch 55): pointer only; successor `docs/dev/lens-contribution-policy.md`; no dynamic loading (all 5 patterns) (grep: 0 references outside .dev and docs/testing, pattern: "swarm/lens-contribution-policy")
- `scripts/githubhttps.sh` (batch 01): one-off debug: rewrites global git config, probes unrelated repo; 5 dynamic checks clear (grep "githubhttps": 0 outside .dev/.claude-audit; .dev history only)
- `src/superclaude/__version__.py` (batch 18): stale 0.4.0, superseded by __init__.py:8 (grep: 0 references outside .dev, pattern: "from superclaude\.__version__|__version__\.py"); dynamic loading checked
- `src/superclaude/cli/pipeline/validation_text.py` (batch 22): no callers; v6.0.0 PROCESS-LOG.md:173 calls it dead code (grep: 0 references outside `.dev/`, pattern: "\bvalidation_text\b")
- `src/superclaude/cli/recommend/models.py` (batch 22): unused settings class; recommend/commands.py:25-26,307 defines its own paths (grep: 0 outside references, pattern: "RecommendConfig")
- `src/superclaude/cli/vocabulary.py` (batch 24): Word lists for a removed scanner; 0 imports (pattern `(from|import)\s+[\w.]*\bvocabulary\b`), no dynamic loading; `PROJECT_INDEX.json:93` lists it.
- `tests/pr_submit/fixtures/rereview-then-decline.json` (batch 11): never loaded; scenario tested inline at test_auggie_fallback.py:73; dynamic loads checked (grep outside .dev: 0 references, pattern: "rereview-then-decline\.json")
- `tests/run_ledger/fixtures/run_create_stdout.json` (batch 12): payload duplicated inside posttooluse_run_create.json; grep "run_create_stdout": 0 matches outside .dev; five dynamic patterns: none.
