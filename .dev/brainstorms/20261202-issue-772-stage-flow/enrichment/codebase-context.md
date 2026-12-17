# Codebase context for issue 772 (Wave 2A, quality_tier: primary)

Sources: the augment code search on branch `integration` (one query), Grep over this worktree (HEAD 1148b90fa), and the issue thread with its accuracy-check comment. Nothing was run.

## Verified in this worktree

| Fact | Evidence |
|---|---|
| The relaunch sentence in the brief is now at line 27, not 17, and reads "Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value." | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:27` |
| The test pins that sentence: it needs exactly one `Relaunch:` line containing `In review` and `move the Status back`. | `tests/issue_pipeline/test_brief.py:313-318` (fixture copy at line 30) |
| The duties test pins `needs the owner to move the Status back to an allowed value` in the duties text. | `tests/skills/test_worker_contract.py:3992`. The sentence is not found by Grep in the `WORKER-CONTRACT.md` source, so that assertion needs a fresh read before the design relies on it (the grep omitted long lines at `WORKER-CONTRACT.md:331, 339, 363`). |
| The design still holds the relaunch wording at lines 66 and 80 (line 80: "so a relaunch needs the owner to move the Status back to an allowed value"), and line 179 matched too. | `docs/designs/issue-watcher-status-pipelines.md` |
| The coordinator's Never list forbids it to move a Status backward, so only a person can move it back. | `WORKER-CONTRACT.md:366` |
| `_rearm` re-arms a `claimed` entry only for an approver's move to Implement, after an advance-marker check and an Implement-mover check (`implement_mover_check` in `predicates.py`). | `cycle.py` `Watcher._rearm`, search result, plus TASK-WF-followUpToMerged-20261130 |
| `sc-issue-protocol/refs/chains.md` exists and mentions `next-steps` three times; `refs/claim.md` eight times; `templates/launch-prompt.md` thirteen. `orca_worktree.py` is not in the count, so it does not name `next-steps`. | Grep count over `src/superclaude/skills/sc-issue-protocol` |

## What this changes for the design

1. The brief sentence says a relaunch after In review needs the owner to move the Status back. For Implement that is now true (re-arm). For Research, Spec, Plan, Debug it is false while the entry stays `claimed`. A true rewrite is per Status, not one sentence.
2. `chains.md` is a second place that states chains; the accuracy check named only `claim.md` Wave 5. The Full meaning must be aligned in `chains.md` too.
3. The duties test assertion and the contract source disagree on where the sentence lives; verify with a fresh Read before editing either.

No research enrichment: the topic names no outside framework. Deep research is not applicable.
