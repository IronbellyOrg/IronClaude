# Codegraph grounding for TASK-WF-revisionRequest2-20261130-223045

Carried from the archived packages TASK-WF-revisionRequest2-20261130-212206 and TASK-WF-revisionRequest2-20261130-221020 (surgical repairs, fix cycles 1 and 2): the content below is that note, unchanged except this heading and line. The repairs changed plan text only; the draft, the pin and the baseline are the same, so every fact below still holds.

## Run state

- index_state: fresh (`codegraph_status` for this worktree: 4418 files, 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-11-30T17:32:06Z)
- checked_at: 2026-11-30T21:22Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-761
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-761
- access: mcp (lookup tools listed); CLI 1.6.2 at /opt/codegraph/v1.6.2/bin/codegraph
- SUPERCLAUDE_CODEGRAPH_PRIMITIVES: not set
- note: the index holds the worktree as checked out at `44e877319`; the post-baseline code the plan reads is at `origin/integration` `02076ed80`, which this index does not cover, so those reads use `git show`, `git grep` and `git diff` against that ref (the floor). Token: graph:stale does not apply to the index itself (0 pending changes); the code of `origin/integration` is simply outside it.

## Resolved symbols

The source names files, not symbols to change. This plan edits one markdown file (`.dev/issues/761/gap-coverage-761.draft.md`, 2372 lines, sha256 `b3c0bbadc44118a78c2c7be57d0ac9811704a8c5d638ba9f44cf06fc07e1f19c`) and appends to the plan package. Code files named by the source are read-only evidence; they are cited, not changed. Section anchors of the draft (`grep -n` of the opening marker lines): header 3, register 20, summary 280, gap-1 337, gap-2 425, gap-3 519, gap-4 616, gap-5 702, gap-6 798, gap-7 879, gap-8 977, gap-9 1066, gap-10 1144, gap-11 1241, gap-12 1332, gap-13 1425, gap-14 1519, gap-15 1606, gap-16 1699, gap-17 1786, gap-18 1875, simplification 1968, conflicts 2006, story-lines 2150, search-scope 2167, end 2354.

## Dependents

Draft lines that mention a moved source (`awk index($0,"#NNN")`, run on the draft at the hash above):

- #891: lines 69, 275, 276, 289, 296, 318, 324, 365-368, 378, 397, 528-613 (gap 3), 720, 898, 962, 1073-1141 (gap 9), 1142-1238 (gap 10), 1642, 1984, 2017, 2031, 2080-2087, 2159, 2291, 2300, 2301, 2311.
- #698: lines 89, 303, 331, 365, 381, 387, 406, 422, 454-516 (gap 2), 932, 968, 1008-1125 (gap 9 and 10), 1362, 1795-1872 (gap 17), 2018, 2035, 2094-2099, 2299, 2323.
- #901 and #933: lines 95, 200, 206, 326, 649, 1341-1422 (gap 12), 2015, 2042, 2064, 2290, 2309, 2321, 2371.
- #766: lines 139, 710, 724, 743-779, 1340, 1362, 1393, 2302.
- #442: lines 163, 743, 824, 1159-1238, 1458, 2302, 2309.
- #825: lines 173, 1182-1219, 1458, 1547, 1817, 1906.
- #468: lines 261, 2259, 2351, 2370.
- #944, #946, #938, #952, #957, #949, #950, #954, #943: no line (new to the draft).

Code files the draft cites that changed between `44e877319` and `origin/integration` `02076ed80` (`git diff --name-only`, intersected with the backticked paths of the draft): 32 files, listed in the source's "Code and docs" paragraph and in `git diff --stat`; every one is read-only here.

## Pre-check

Run 2026-11-30T21:40Z with git (the index does not cover the pin), read-only:

- Files named by tasks: 20 of 22 exist at the pin (`02076ed80ce47ac078d15bfacec47827b6722953`). The two that do not are the draft and `issue-summary.md` under `.dev/issues/761/`, which are untracked working files by design (the plan reads and writes them in the worktree).
- Symbols the tasks name resolve at the pin: `advance_command` (`issue_pipeline/cli.py:299`), `STAGE_MOVES` (`complete.py:78`), `ADVANCE_MARKER_PREFIX` (`complete.py:40`, also in `predicates.py`), `rearm` (`record.py:758`), `release_worker_command` (`issue_pipeline/cli.py:213`), `unchanged_since` (`predicates.py:296`, it was at line 275 at the baseline).
- Pull requests named exist and are merged: #944 (`ab94754f3`), #946 (`aa48fb18e`), #938 (`ec31480ab`), #933 (`42d9639bb`), #937 (`6bb9f1275`), #945 (`fdea3f932`), #948 (`02076ed80`); #952 is open (`ef95f8bdf`), #951 and #953 are open. Issues #943, #949, #950, #954, #957, #939, #942, #955 and #956 exist and are open.
- Dependents of the changed symbols that no task names: `src/superclaude/cli/issue_watch/repo_init.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/issue_pipeline/test_complete.py`, `tests/issue_watch/test_security_invariants.py` (import `issue_pipeline.complete`); none is cited by the draft, so no task needs it. `launch-level-guard.sh` is named by Task 8.
- Merge SHAs differ from commit SHAs the source quotes (for example #933 merges as `42d9639bb`, its commit is `c48c786af`); Tasks 4 to 6 record the merge SHA in the register.
- The pre-check changes no plan text and no plan status.
