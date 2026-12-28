1e69c83c1abd4532f86b71e466d8468cd3c93353
**Earlier blocking findings:** none, this is the first review.

## Findings

F1.1 ac=T3.AC4 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:161 anchor="Paths under `<repository root>/.venv` are ignored in the host checkout match" chk=y,n,n,n family=venv-ignore-overmatch fix=Replace each whole path that starts with the `.venv` folder only when `os.path.normpath` of it stays inside `.venv`, and add fake transcripts for `HOST/.venv/bin/../lib/x` and `HOST/.venv/lib/.../x.py` that must not be marked broken. covers="Paths under `<repository root>/.venv` are ignored in the host checkout match": The pattern refuses to ignore a `.venv` path if `/..` appears anywhere later in it. So `.venv/bin/../lib/x`, which is still inside `.venv`, is marked "the transcript names the host checkout". A shortened path such as `.venv/lib/.../x.py` is too, because `/...` also starts with `/..`. A good session would then be repeated and could get its bug replaced. I found this by reading the pattern, not by running it, and I do not know how often real transcripts contain such paths.

F1.2 ac=T3.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:115 anchor="a committed, ignored-file, changed or deleted tracked edit is caught" chk=n,n,n,n family=mode-only-edit fix=Include the file's permission bits in the fingerprint: A session that only changes a tracked file's permissions (for example `chmod +x`) is not reported as an edit, because only contents and link targets are compared. The edit kinds the criterion lists are all caught.

## Acceptance criteria

Paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/`.

| Criterion | Mark | Citations |
|---|---|---|
| T3.AC1: the session imports its own folder's code and gets no parent token or key | met | `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:187-188`, `:211-212`; `.../tests/test_repro_first.py:293-306` |
| T3.AC2: the two prompts | met | `.../repro_first/session.py:109-110`; `.../repro_first/arm_a.md:1`; `.../repro_first/arm_b.md:3`; `.../tests/test_repro_first.py:309-318` |
| T3.AC3: separate sessions, edits caught, missing answer is wrong, processes and proxy stopped | met (note F1.2) | `.../repro_first/session.py:76-85`, `:128`, `:214`, `:233-235`; `.../repro_first/check.py:209`, `:260`; `.../tests/test_repro_first.py:321-359`, `:450-466` |
| T3.AC4: limits and broken-session rules | **unmet (F1.1)** | `.../repro_first/session.py:159-175`. The limit, served model, service error, fix name and missing figures rules match the text. Only the `.venv` exception over-matches (`:161`). |
| T3.AC5: saved outputs | met | `.../repro_first/session.py:133-135`, `:254-266`; `.../repro_first/judge.py:52`; `.../tests/test_repro_first.py:398-413` |
| T3.AC6: live path with a stubbed proxy | met | `.../repro_first/session.py:88-106`; `.../tests/test_repro_first.py:416-447` |
| T3.AC7: start state, no runtime id read at start | met | `.../proof.py:192`; `.../repro_first/session.py:198-200` |

In the table, `...` stands for the folder named above it.

The saved test run reports 451 passed (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t5-test-4.md:8`).

I ran nothing (no shell). I took the fake `claude` program to be executable only because the tests start it directly and pass.
