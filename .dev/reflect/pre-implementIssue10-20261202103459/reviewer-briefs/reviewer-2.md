## T1 card excerpt

Persona lens: qa (coverage, acceptance criteria that can actually be passed). Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Mode pre: the tasklist has not run yet.

Coverage from the Tier 1 card (.dev/reflect/pre-implementIssue10-20261202103459/t1-card.md):

- Pass 1 (labeled IDs): 0 parsed rows (the spec has no R-, REQ-, SPEC- or T- IDs), so coverage_pct is null.
- Pass 2 (inferred, quote-pinned): 17 rows INF-001 to INF-017 (artifacts/inferred-rows.json).
- Deterministic containment match (threshold 0.6): 14 of 17 matched, coverage_pct_union 0.8235. Unmatched: INF-003, INF-012, INF-015. By reading, INF-003 is covered by Task 1 and Task 4 in different words, INF-015 by Task 4, and INF-012 by the Constraints section only, which is not a task.
- Acceptance-criteria concerns raised: Task 1's "git branch -a output is the same before and after" (tasklist line 42) cannot hold in a shared repository; Task 7's `git diff --name-only origin/integration` (line 130) does not list untracked files.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-02T10:34:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1011 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1011

### .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-103232/source.md:1-30

```text
Implement issue 1011 (RP-14, closeout record of issue 549's transition items) as scoped in @.dev/issues/1011/issue-summary.md, the accuracy check and the issue's Done when list: write one closeout record at .dev/research/review-panel-unify/rp-14-closeout-record.md that records AC4's final research-commit check, AC5, AC6 and AC8 under cards D9-a and D11-a, lists worktrees and branches from read-only commands, and says plainly which items wait for pull requests that are not merged yet.

## Attached inputs (condensed from the files the prompt names; the originals stay in .dev/issues/1011/)

### Issue summary (.dev/issues/1011/issue-summary.md)

Issue 1011 "[Review Panel RP-14] Closeout of #549 transition items", medium, 6 hours. Create a durable record for #549's remaining transition items: AC4's final research-commit check, AC5's worktree requirement, AC6's old-worktree cleanup and AC8's close rule. #549 closed on 2026-12-02 under D9-a (owner's words "D9-A Close it now"); D11-a (owner's words "D11-A") replaces AC5 and AC8 with the repository branch rule `<login>/issue-<N>` and no standing unification worktree. RP-1's accounting and contract test are merged (PR #1055), so its 13 written commit reasons can be cited now. The coordinator archived and removed the worktrees issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction; archive path /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/archive/worktree-leftovers-20261202/. That is completed cleanup to record, not a new problem. The owner lifted the previous-child-must-close start rule. Final programme-completion claims and the final baseline must distinguish current integration evidence from unmerged plans or records.

Allowed implementation file: .dev/research/review-panel-unify/rp-14-closeout-record.md (new on integration), evidence only, estimated under 150 changed lines.

### Accuracy check (.dev/issues/1011/accuracy-check.md), verdict out_of_date against origin/integration ef96fe409731e7b41fad154bcd8bc71e208511c8

- RP-1 record .dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md (PR #1055) gives an individual fate for all 13 commits in `origin/integration..origin/ironbelly/shadow-runs` (first 9874d63fb, last 8994079e8), each "landed under another hash" with #581/#582 and moved-path evidence. Gate C accepts a written reason per commit; an empty log is not required.
- #549 is CLOSED (closing comment https://github.com/IronbellyOrg/IronClaude/issues/549#issuecomment-7332238768); #992 settled row S10 (card D9) and S13 (card D11, message "D11-A, D3-B, D2-B, D6-b, D12-A, D8-A, D7-A, D10-A") carry the owner's answers.
- No worktree or branch is deleted without the owner's typed go (N1). `git branch -a` still shows local and remote shadow-runs and remote issue-997 and issue-998 refs; worktree removal is not branch deletion.
- tests/cli/reflect/test_panel_contract_lint.py already has `test_every_accepted_contract_version_has_a_passing_recorded_example`; tests/cli/reflect/test_verdict_mapping.py has 38 test definitions. RP-1 recorded 1325 passed, 1 skipped on 0a1a8f8de; that is historical, not a fresh RP-14 pass.
- PRs 951 and 953 were OPEN and may change gate inputs; re-check before the final G-A.
- Open chain PRs targeting integration, files branch-only today: 1075 (issue 1010, RP-13 record), 1074 (1009, RP-12 plan), 1073 (1007, RP-10 plan), 1072 (1006, RP-9 plan), 1071 (1004, RP-7 plan), 1070 (1003, RP-6 plan), 1068 (1002, RP-5 plan), 1067 (1001, RP-4 decision/plan record), 1064 (1000, RP-3 inventory). Several are plan packages only. Starting RP-14 no longer needs them closed, but final claims cannot treat them as merged or implemented. Where an item depends on one of them, the record writes "waiting for pull request <n>" and does not guess.

### Done when (from the issue body)

- Gate C: `git log origin/integration..origin/ironbelly/shadow-runs` is empty, or each listed commit has a written reason.
- Evidence for #549 AC5, AC6 and AC8, each with the card D11 answer it relies on; `test -s .dev/research/review-panel-unify/rp-14-closeout-record.md`.
- `orca worktree list` output recorded; card D11 answer quoted with date and words.
- G-A baseline gate, in this order: `make sync-dev`; `make verify-sync`; `make lint`; `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`; `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` prints at least 38. A failure on clean integration is checked against RP-1's record.
- Only the allowed file changed.

### Bans

No worktree or branch deletion (no `orca worktree rm`, no `git worktree remove`). Post nothing on any issue (the coordinator posts, including on 549 and 992). Nothing on 550, 877, 733, 734 or 890. Edit no `src/superclaude/`, tier file, panel template, reflect contract fields, Wave 4R code, test_verdict_mapping.py expectations or evidence from PRs 873, 886, 940. Read-only commands only for evidence: `orca worktree list`, `git branch -a`, `gh pr view`, `gh issue view`; every `gh` call passes `--repo IronbellyOrg/IronClaude`; no Orca `--issue` or `--pr` flags. No secrets or personal data in the record.
```

### .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-103232/TASK-WF-implementIssue10-20261202-103232.md:37-42

```text
Acceptance criteria:
- ./artifacts/t1-evidence.md exists, is non-empty and states the integration commit hash and a UTC timestamp at the top.
- The shadow-runs range output is present and its hash count is stated; if it differs from the 13 hashes 9874d63fb through 8994079e8, the file says which hashes are new or gone.
- The four removed worktrees (issue-549-rpanel, issue-997, issue-695, issue-998) are shown absent from the `orca worktree list` output, or the file says which one is still listed.
- Each of the eleven pull requests has its state shown, so later tasks can write "waiting for pull request N" from fact.
- No worktree or branch was changed: `git branch -a` output is the same before and after the capture.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 write one closeout record (source.md:1) | Task 2 | matched 1.0 | tasklist:51 |
| INF-002 records AC4, AC5, AC6, AC8 under D9-a and D11-a (source.md:1) | Task 3 | matched 0.615 | tasklist:63 |
| INF-003 lists worktrees and branches from read-only commands (source.md:1) | Task 1, Task 4 | unmatched by matcher 0.4, covered by reading | tasklist:33, 74 |
| INF-004 says which items wait for pull requests (source.md:1) | Task 7 | matched 0.625 | tasklist:122 (Task 5 at tasklist:92 is the section that actually carries it) |
| INF-005 Gate C written reason per commit (source.md:13) | Task 2 | matched 0.889 | tasklist:51 |
| INF-006 orca list recorded, D11 answer quoted with date and words (source.md:24) | Task 1 | matched 0.727 | tasklist:33 |
| INF-007 G-A in order (source.md:25) | Task 6 | matched 1.0 | tasklist:110 |
| INF-008 grep -c prints at least 38 (source.md:25) | Task 6 | matched 1.0 | tasklist:110 |
| INF-009 failure on clean integration checked against RP-1 (source.md:25) | Task 6 | matched 0.75 | tasklist:110 |
| INF-010 only the allowed file changed (source.md:26) | Task 6 | matched 0.667 | tasklist:110 (Task 7 at tasklist:122 carries the diff check) |
| INF-011 no worktree or branch deletion (source.md:30) | Task 4 | matched 0.778 | tasklist:74 |
| INF-012 post nothing on any issue (source.md:30) | none | unmatched 0.286, Constraints only | tasklist:21 |
| INF-013 no secrets or personal data (source.md:30) | Task 4 | matched 0.75 | tasklist:74 |
| INF-014 waiting for pull request n (source.md:18) | Task 7 | matched 0.7 | tasklist:122 (Task 5 at tasklist:92 is the section that actually carries it) |
| INF-015 completed cleanup to record (source.md:7) | Task 4 | unmatched 0.4, covered by reading | tasklist:74 |
| INF-016 read-only evidence commands, --repo on every gh call (source.md:30) | Task 1 | matched 0.8 | tasklist:33 |
| INF-017 PRs 951 and 953 re-check before G-A (source.md:17) | Task 5 | matched 0.636 | tasklist:92 |
