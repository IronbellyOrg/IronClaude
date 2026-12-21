# Size of the change (for the pull request body)

Counted with `git diff --numstat origin/integration -- . ':!.dev'` on 2026-12-19, before the commit. `origin/integration` was not ahead of the branch.

| Group | Added | Removed |
|---|---|---|
| Code (`src/superclaude/pr_submit/` x3 files) | 45 | 25 |
| Skill text (`SKILL.md`, `refs/merge-guard.md`) | 44 | 22 |
| Tests (4 files in `tests/pr_submit/`, plus 8 lines of `tests/skills/test_worker_contract.py`: one entry that classifies the new `gh pr comment` line of the ref as never-worker, as its sibling `gh pr ready` entries are) | 79 | 69 |
| Docs and changelog (3 files) | 13 | 7 |

Code and skill text together: 89 added, 47 removed. Tests alone: 79 added, 69 removed.

Reused (nothing new was written for these): `final_release_decision` and `FinalEvidence` (three holds removed, notes added to the RELEASE answer), `--timeout` and `--poll-interval` for the security review wait, `scripts/set-draft-state.sh` for the ready call, the marker loop of `codex_security_review` (split into one helper that `last_codex_reviewed_head` also uses), `gh issue list --search` and `/sc:issue --create` for the out-of-lines issue.

New: no script, option, timer or reference page. One function (`last_codex_reviewed_head`) and one private helper.
