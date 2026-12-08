# Evidence draft (every row is one citation of the Wave 5 report; the validator re-reads each)

Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-1223. Paths are relative to it. The quoted text must be a substring of the cited line.

PLAN = .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/TASK-WF-ironclaudeAddend-20261208-005415.md
SRC = .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/source.md

| # | Location | Quoted text |
|---|---|---|
| 1 | tests/skills/test_implement_severity_static.py:326 | `("refs/ledger.md", "The same Ruling reco", "definition")` |
| 2 | tests/skills/test_implement_severity_static.py:296 | `\bhalt(s|ed|ing)?\b|E-HALT-QA|E-ARCHIVE-BLOCKED|\bRuling\b` |
| 3 | tests/skills/test_implement_severity_static.py:431 | `assert len({(f, s) for f, s, _ in _ALLOW}) == len(_ALLOW)` |
| 4 | tests/skills/test_implement_severity_static.py:446 | `stale = [_ALLOW[i] for i, c in hits.items() if c != 1]` |
| 5 | tests/skills/test_confirmation_channels.py:47 | `coordinator's reply|relay of a message|coordinator's relay` |
| 6 | tests/skills/test_confirmation_channels.py:48 | `NEGATORS = ("never", "not acceptance", "is not", "not count")` |
| 7 | tests/skills/test_confirmation_channels.py:95 | `the person's dashboard response as WC-3 defines it` |
| 8 | tests/skills/test_confirmation_channels.py:173 | `def test_no_rule_text_lets_a_coordinator_relay_count():` |
| 9 | tests/skills/test_worker_contract.py:5918 | `Reading a dashboard response in this flow is a code follow-up` |
| 10 | tests/skills/test_worker_contract.py:1785 | `def test_wc3_wc13_wc17_do_not_point_to_the_scope_rule():` |
| 11 | src/superclaude/core/WORKER-CONTRACT.md:59 | `A Ruling halt is never asked` |
| 12 | src/superclaude/core/WORKER-CONTRACT.md:60 | `the single governing definition` |
| 13 | src/superclaude/core/WORKER-CONTRACT.md:61 | `Scope (everywhere the person confirms)` |
| 14 | src/superclaude/core/WORKER-CONTRACT.md:64 | `the person is never asked to write a file` |
| 15 | src/superclaude/core/WORKER-CONTRACT.md:67 | `the person's dashboard response as WC-3 defines it` |
| 16 | src/superclaude/core/WORKER-CONTRACT.md:148 | `Only the person's own answer (WC-3, WC-17` |
| 17 | src/superclaude/core/WORKER-CONTRACT.md:150 | `What counts as answered.` |
| 18 | src/superclaude/core/WORKER-CONTRACT.md:328 | `the S14 rule that only the person's own answer settles a terminal ask` |
| 19 | src/superclaude/core/WORKER-CONTRACT.md:453 | `Reading a dashboard response in this flow is a code follow-up` |
| 20 | src/superclaude/core/WORKER-CONTRACT.md:458 | `Only the person's yes in chat starts` |
| 21 | src/superclaude/core/WORKER-CONTRACT.md:463 | `Only the person's yes in chat for that exact worktree` |
| 22 | src/superclaude/skills/sc-implement-protocol/refs/qa.md:248 | `clear user confirmation (a chat message or a dashboard response)` |
| 23 | src/superclaude/skills/sc-implement-protocol/refs/qa.md:254 | `through the two channels that` |
| 24 | src/superclaude/skills/sc-implement-protocol/refs/qa.md:311 | `Do not trust the implementer's report.` |
| 25 | src/superclaude/skills/sc-implement-protocol/refs/qa.md:315 | `Inline when **all** are true` |
| 26 | src/superclaude/skills/sc-implement-protocol/refs/ledger.md:199 | `The same Ruling recorded from a dashboard response` |
| 27 | src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:30 | `A person answers in chat, by a dashboard response or through the coordinator relay.` |
| 28 | PLAN:19 | `the independent final review` |
| 29 | PLAN:31 | `the coordinator then relays it, as clause (c) says, to the agent that records it` |
| 30 | PLAN:44 | `a git diff of the file against HEAD shows hunks only inside the lines of the WC-3 block` |
| 31 | PLAN:54 | `and reading a dashboard response or a relay in this flow is a code follow-up` |
| 32 | PLAN:82 | `The same Ruling recorded from a coordinator's relay of the person's own confirmation` |
| 33 | PLAN:82 | `add one entry, in the same form` |
| 34 | PLAN:87 | `its two new allow-list entries` |
| 35 | PLAN:113 | `Depends on: Task 3` |
| 36 | PLAN:115 | `the relay-line scan lets a line that defines clause (c) mention a relay` |
| 37 | PLAN:124 | `Depends on: Task 7` |
| 38 | PLAN:138 | `then record in ./artifacts/final-state.log` |
| 39 | PLAN:143 | `no untracked or unstaged entry under .dev/tasks` |
| 40 | SRC:30 | `the final review covers the merge commit 9f048cc63 and this follow-up together` |
| 41 | SRC:3 | `This addendum changes that rule to three channels, in a separate follow-up commit made after the merge commit.` |
| 42 | SRC:10 | `a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which counts only when it quotes the person's words and is specific to exactly what is being confirmed` |
| 43 | SRC:11 | `a coordinator's own word, its own inference or summary, or a relay that is generic or not specific to the exact scope or does not quote the person's words` |
| 44 | SRC:14 | `it must say that the coordinator's own reply is not acceptance but its specific relay of the person's confirmation under clause (c) is.` |
| 45 | SRC:16 | `Make no code change.` |
| 46 | SRC:19 | `names the relay channel too. Mirrors stay byte-identical.` |
| 47 | SRC:22 | `the S14 rule that only the person's own answer settles a terminal ask` |
| 48 | SRC:29 | `save outputs and exit codes under ./artifacts/ and write ./artifacts/local-checks.md` |
