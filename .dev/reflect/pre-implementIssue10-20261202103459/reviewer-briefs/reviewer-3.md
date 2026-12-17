## T1 card excerpt

Persona lens: refactorer (structure, ordering, scope and maintainability of the plan). Mode pre: the tasklist has not run yet.

Risks and recommendations from the Tier 1 card (.dev/reflect/pre-implementIssue10-20261202103459/t1-card.md):

- Blast radius is one new Markdown file under .dev/research/review-panel-unify/; nothing imports it. The regression surface is zero code; the risk is evidence accuracy and over-claiming (calling branch-only plans merged).
- Open pull requests (1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064) can merge while the plan runs; Task 1 captures their state once, so Task 5 can be stale by the time Task 7 ends.
- G-A depends on make targets sync-dev, verify-sync and lint, which exist in Makefile (lines 109, 166, 48); verified.
- R1: change Task 1's last acceptance bullet to a scoped check (the four named worktrees stay absent and no ref the capture touched changed), as RP-1 section 6 did.
- R2: change Task 7's diff bullet to `git diff --cached --name-only` after `git add`, listing the record and `.dev/tasks` only.
- R3: add to Task 7 that the record header's integration hash is re-read with `git rev-parse origin/integration` and corrected if it moved.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-02T10:34:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1011 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1011

### .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-103232/TASK-WF-implementIssue10-20261202-103232.md:19-24

```text
- The record is the only product file this plan adds or changes. It is new on integration and should stay near 150 changed lines.
- Evidence commands are read-only: `orca worktree list`, `git branch -a`, `git log`, `git ls-tree`, `gh pr view` and `gh issue view` (each `gh` call passes `--repo IronbellyOrg/IronClaude`). Delete no worktree and no branch. The coordinator already archived and removed issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction; the record states that as completed cleanup.
- Post nothing on any issue. Never touch issues 550, 877, 733, 734 or 890. No Orca `--issue` or `--pr` flags.
- Do not edit `src/superclaude/`, the tier file, panel templates, reflect contract fields, Wave 4R code, `tests/cli/reflect/test_verdict_mapping.py` expectations, or evidence from pull requests 873, 886 and 940. Do not edit the RP-1 record; cite it.
- Where an item depends on an open chain pull request (1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064), the record writes "waiting for pull request N" and never claims that work as merged or implemented.
- No secrets, tokens or personal data in the record or in the artifacts.
```

### .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-103232/TASK-WF-implementIssue10-20261202-103232.md:114

```text
From the implementing worktree, after rebasing onto `origin/integration`, run in this order and append each command with its output and exit status to ./artifacts/t6-ga.log: `make sync-dev`; `make verify-sync`; `make lint`; `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`; `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. The pytest run includes the accepted-contract-version test in `tests/cli/reflect/test_panel_contract_lint.py`. If a command fails, record the exact failing test ids and compare them with the RP-1 record's clean baseline; do not skip a command and do not change source or tests to make it pass. Re-read the state of pull requests 951 and 953 first (`gh pr view N --repo IronbellyOrg/IronClaude --json state`); if one has merged, say so in the log and run on the fresh `origin/integration`.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-017 PRs 951 and 953 re-check before G-A (source.md:17) | risk 2 | covered by Task 6 | tasklist:114 |
| INF-014 "waiting for pull request <n>" (source.md:18) | risk 2 | covered by Task 5, state captured once in Task 1 | tasklist:23 |
| INF-016 read-only evidence commands (source.md:30) | risk 1 | covered by Constraints and Task 1 | tasklist:20 |
| INF-013 no secrets or personal data (source.md:30) | risk 1 | covered by Task 4 and Constraints | tasklist:24 |
