# Issue 881: next steps (agent plan, 2026-12-08)

Issue 881: `/sc:worktrees` also handles finished worktrees with no merged pull request, and generated `.superclaude` files.
Branch: `ironbelly/issue-881-impl` (same commit as `origin/integration`, 199aa3860).

## What I found (read from the code, the issue and the tests today)

The closeout comment of 2026-12-03 is out of date. Follow-up issue 1168 (the secret-scanning gaps) is CLOSED: pull request 1213 fixed items 1 to 4 and 5, 6, 9 and 12 with tests that failed first, and closed 7, 8, 10 and 11 with reasons. The commit 7d3f0f047 is on `integration`.

Status of the six acceptance criteria in the issue body:

| # | Criterion | Status today | Evidence |
|---|---|---|---|
| 1 | `--as` plus `--apply`, refuse when something would be lost, including a possible secret | Done | `docs/user-guide/commands.md:661`; `tests/worktree_cleanup/test_archive.py`, `test_verbs.py`; issue 1168 closed by pull request 1213 |
| 2 | Ignored `.superclaude/` saved; uv cache and generated `.superclaude/.gitignore` do not keep a worktree | Done | `scripts/worktree_cleanup.py:1247-1282`; tests `test_facts.py:413`, `test_rules.py:162`, `test_archive.py:136`, `test_removal.py:211` |
| 3 | Unreadable process entry outside the worktree is ignored, one inside still keeps it | Done, but only for `chrome-sandbox` | `scripts/worktree_cleanup.py:1471-1536`; tests `test_facts.py:700`, `test_rules.py:709`, `test_removal.py:432` |
| 4 | Symlinks, nested git folders, local-only commits saved and verified, each with a test | Done | tests `test_archive.py:1101, 1154, 2686, 2857`; `test_verbs.py:995` |
| 5 | Dry run over the 2026-11-26 worktrees keeps what it kept, and the side tool in `run-evidence` is retired | NOT done | see below |
| 6 | No force, no `git branch -D`, no `rm`, no source push, no remote delete, no agent or model name in output | Done | `test_safety.py:203, 299`, `test_removal.py:255`, `test_runner.py:924` |

What I ran just now (read-only): `uv run pytest tests/worktree_cleanup tests/commands/test_worktrees_command.py` gave 948 passed. `scripts/worktree_cleanup.py list` over today's 31 worktrees removed nothing and kept all 31; none is kept for ignored `.superclaude` state, the uv cache or an unreadable process entry (the reasons are main checkout, no pull request, commits after the pull request, open issue, detached). One line, `failed: git worktree list failed in /tmp/coder-bmad-live-20261109.hTz8sG5f`, is an old temporary checkout that no longer lists; it did not change the result.

So no code change is open. Two parts of criterion 5 are open.

## Steps

1. **Show criteria 1, 2, 3, 4 and 6 are met.**
   File: `.dev/issues/881/evidence.md` (new). It holds the table above and the pytest output (948 passed) for `uv run pytest tests/worktree_cleanup tests/commands/test_worktrees_command.py`.
   How I show it: the file lists each test name next to its criterion, and the pytest tail is pasted in.
2. **Dry run (first half of criterion 5).**
   Command: `uv run python scripts/worktree_cleanup.py list --out /tmp/wc-881-list` (read only, removes nothing).
   Problem: the 2026-11-26 table was never saved, and those worktrees have since been saved and removed, so "keeps every worktree it kept then" cannot be replayed exactly. What I can show is that the three named examples (`issue-393`, `issue-758`, `iteration-3-work-files`) would no longer be kept for their old reasons, using the saved test cases for those reasons (`test_rules.py:162`, `test_rules.py:709`), and that today's live list keeps all 31 worktrees for reasons that are not the three fixed gaps.
   How I show it: the live table and summary line go into `evidence.md`.
3. **Retire the side tool (second half of criterion 5).**
   Ready-made files are in `docs/designs/issue-881-run-evidence-handover/` (`archive-workspace.sh`, a stub that prints a notice and exits with an error; `README-paragraph.md`). Today `IronbellyOrg/run-evidence` `tools/archive-workspace.sh` is still the full 8.7 KB script and its README (lines 35-36) still tells people to run it. This is a change in a different repository, so I need the owner's yes first (see DECISION NEEDED below).
   How I show it: after the owner's yes, I open a pull request in `IronbellyOrg/run-evidence` that replaces the script with the stub and adds the README paragraph, then record its number and a run of the stub (exit code is nonzero and the notice prints) in `evidence.md`.
4. **Pull request in IronClaude.**
   Content: only `.dev/issues/881/evidence.md` and `.dev/issues/881/next-steps-agent.md` (staged with `.dev/` as the rules say). No script or test change, because none is open. Opened with `/sc:pr-submit --monitor 3 --head ironbelly/issue-881-impl --title ... --body ...`, base `integration`, repo `IronbellyOrg/IronClaude`. Its body links the run-evidence pull request so the closeout can see it.

## DECISION NEEDED

Retiring `tools/archive-workspace.sh` in `IronbellyOrg/run-evidence` changes another repository (an outward action). My recommendation: yes, do it by pull request in that repo, with the stub already prepared in `docs/designs/issue-881-run-evidence-handover/`. Without the yes, step 3 stays open and issue 881 cannot be closed.

Also for the owner: criterion 5's "keeps what it kept on 2026-11-26" cannot be replayed exactly (the old worktrees are gone, no table was saved). I recommend accepting the live list plus the saved test cases as the proof.

## Out of scope

No change to `scripts/worktree_cleanup.py`, no new options, no `--as` change for the coordinator route (the owner's open decision 1 in the issue body already says a person types `--as`).
