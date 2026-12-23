# Look at: tests (22 files)

A person decides. Not a removal list.

- `tests/audit-trail/__init__.py` (batch 28): Empty package marker, no references found; removing it could change how pytest names modules in this hyphenated folder.
- `tests/audit/fixtures/__init__.py` (batch 28): Package marker; only dependent found is the relative import in `consumer.py`, itself unused.
- `tests/audit/fixtures/consumer.py` (batch 28): Sample caller of `unwired_callable.py`; no test or loader reading it found.
- `tests/audit/fixtures/execution_context/__init__.py` (batch 28): Empty marker in a folder of Markdown samples read by file path; no import found.
- `tests/audit/fixtures/syntax_error.py` (batch 28): Deliberately broken sample; only lint exclusion `pyproject.toml:176` names it, and no test reading it found.
- `tests/cli/eval/fixtures/__init__.py` (batch 30): Docstring-only package marker; no import of this package found. Harmless, but need unproven.
- `tests/cli/reflect/fixtures/__init__.py` (batch 31): empty package marker; only Python file under `fixtures`; no imports found outside `.dev/` records.
- `tests/pr_submit/fixtures/review-clean.json` (batch 12): never loaded; only comments (test_detection_contract.py:51) plan a later swap from inline data.
- `tests/pr_submit/fixtures/review-interleaved.json` (batch 12): never loaded; only a planned-swap comment (test_detection_contract.py:321).
- `tests/pr_submit/fixtures/review-non-augment.json` (batch 12): never loaded; only a planned-swap comment (test_detection_contract.py:292).
- `tests/pr_submit/fixtures/review-with-findings.json` (batch 12): never loaded; only a planned-swap comment (test_detection_contract.py:71).
- `tests/skills/test_issue_research_runner.py` (batch 45): pytest runs it (pyproject.toml:103), but it only tests one-off research scripts in `.dev/issues/1104/research`.
- `tests/swarm/test_bare_review_golden_regen.py` (batch 46): Regenerates saved expected output using `t2_normalize.py`, which no longer exists; skipped by default, cannot regenerate.
- `tests/sweep/fixtures/captured-tab-map-1.json` (batch 13): capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:37` names it.
- `tests/sweep/fixtures/captured-tab-map-2.json` (batch 13): capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:38` names it.
- `tests/sweep/fixtures/captured-tab-map-3.json` (batch 13): capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:39` names it.
- `tests/sweep/fixtures/captured-tab-map-4.json` (batch 13): capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:40` names it.
- `tests/sweep/fixtures/captured-tab-map-5.json` (batch 13): capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:41` names it.
- `tests/sweep/fixtures/captured-worktree-current.json` (batch 14): captured Orca reply; only reference is tests/sweep/fixtures/SOURCES.md:34; grep found no test loading it.
- `tests/sweep/fixtures/captured-worktree-list.json` (batch 14): captured Orca reply; only references are tests/sweep/fixtures/SOURCES.md:12 and :33; no test loads it.
- `tests/troubleshoot/backtest/conftest.py` (batch 49): auto-loaded by pytest, but no test uses its two fixtures (`replay_scratch_root`, `catch_rate_output_dir`).
- `tests/troubleshoot/e2e-backtest-scenarios.md` (batch 14): manual scenarios, replay suite deferred (line 6); no references outside .dev; unchecked whether superseded.
