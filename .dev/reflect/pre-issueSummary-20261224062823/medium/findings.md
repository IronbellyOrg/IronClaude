# The merged Medium findings of REPORT.md, restated as a findings block

REPORT.md lists these three Medium findings in prose only; the repair tool reads them from a block. No finding, grade or claim is new.

```findings-v2
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "No task runs the full test suite, lint, sync check or allowed-file review; the plan rules give final checks to the executor.", "citations": [{"role": "plan", "path": "TASK-WF-issueSummary-20261224-065022.md", "line_start": 45, "line_end": 45, "quote": "`uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py -q` passes."}]}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Without owner_account_id the report does not drop the signed-in account the watcher drops (cycle.py:780 against cycle.py:1277-1279), so a gain or loss line can be wrong for that account and the guide wording must say so.", "citations": [{"role": "plan", "path": "TASK-WF-issueSummary-20261224-065022.md", "line_start": 85, "line_end": 85, "quote": "say that the loss lines compare who can approve today with who could with role approval on"}]}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "contradiction", "lens": "reflect-pre", "claim": "The guide sentence is true only for a config with role approval off, because the before side is always computed with it off; it should start with: For a config with roles off.", "citations": [{"role": "plan", "path": "TASK-WF-issueSummary-20261224-065022.md", "line_start": 85, "line_end": 85, "quote": "say that the loss lines compare who can approve today with who could with role approval on"}]}
```
