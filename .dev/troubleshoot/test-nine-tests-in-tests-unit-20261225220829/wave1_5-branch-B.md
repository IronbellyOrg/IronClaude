[
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1903/docs/developer-guide/test-suite-and-ci.md",
    "summary": "The only docs/ page on how the suite runs: CI splits the test files into shards (pytest -n auto --dist worksteal); make test and uv run pytest run everything in one process. It names one file that must not share a run (tests/cli/test_verify_sync_hooks.py, in tests/ci_support/lanes.yaml) and states no rule that tests must not leave entries in sys.modules.",
    "currency_verdict": "unknown",
    "reason": "no markers found; line 5 says every line reference is to tag v6.4.0. Parent: mtimes in a fresh git worktree are checkout times, so Step 1 is unobtainable."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/issues/1104/research/RUNBOOK.md",
    "summary": "After the freeze step (line 91) nobody may change the runner (run.py), the scorer, the manifest, the cases or the check's own files; any change needs freeze --replace and a rerun of every paid measure command. run.py:849-860 puts research/run.py in the hashed set; the session tool's models.py is not in it. A fix that edits load_module in run.py breaks the freeze; a fix in the test file does not.",
    "currency_verdict": "unknown",
    "reason": "no markers found; mtime unobtainable (fresh worktree)"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/issues/1104/research/report.md",
    "summary": "Line 110 records that run.py, score.py and manifest.json match the hashes in freeze.json; line 119 names the freeze 20261223T190601Z-1c0c58ea; line 111 says finish.py runs the frozen verify. Same text in addendum.md lines 98-99.",
    "currency_verdict": "unknown",
    "reason": "no markers found; mtime unobtainable (fresh worktree)"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1903/docs/memory/reflect/deviation-patterns-orca-default-worktree-paths.md",
    "summary": "Line 11 records why such loaders write to sys.modules: a script loaded with spec_from_file_location plus exec_module crashes on @dataclass under from __future__ import annotations unless it is registered first. Nothing about removing the entry afterwards.",
    "currency_verdict": "unknown",
    "reason": "no markers found (section heading dated 2026-11-02); mtime unobtainable"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1903/src/superclaude/skills/ccsession-tag/README.md",
    "summary": "Line 24 describes models.py only as the file that checks for, validates and caches the model data; line 22 the proxy as a small local proxy. Nothing documents how the proxy finds models.py; the code at local-gateway-alias-proxy.py:209-212 is the only statement.",
    "currency_verdict": "unknown",
    "reason": "no markers found; read to line 40 only; mtime unobtainable"
  }
]

degraded: false
Negative evidence from the worker: sys.modules appears in one file under docs/; KNOWLEDGE.md and the project CLAUDE.md hold no test-isolation or module-loading rule.
