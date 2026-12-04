c966363c4cf444db15cded4b84efce884ed6057f
Advisory gap (no checklist yes): docs/designs/issue-pipeline-fu1.md:60 still says approvers file only; it is a dated decision record outside the task's file list. Not repaired.
Full-suite note: 19 failed and 11 errors in tests/audit (mirror parity), tests/cli/eval (real-claude smoke, ruff on adapters) and tests/cli/test_verify_sync_hooks.py; one rerun shows FileNotFoundError for .claude/agents/rf-qa-qualitative.md (no sync-dev mirror in this worktree). Not compared with the base commit.
