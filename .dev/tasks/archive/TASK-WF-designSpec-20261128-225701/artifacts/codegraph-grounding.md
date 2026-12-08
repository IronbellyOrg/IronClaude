# Codegraph grounding (workflow run for TASK-WF-designSpec-20261128-225701)

## Run state

- index_state: fresh
- checked_at: 2026-11-28T22:57:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877
- access: mcp (lookup tools listed)
- tokens: none (`codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed"; `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` unset; no init or index running)

## Resolved symbols

| Named in the source | Resolved to | How |
|---|---|---|
| `_has_corresponding_command` (installer skill-name rule, D-8) | `src/superclaude/cli/install_skills.py:40-57` (`(skill_name: str) -> bool`; true only when the name starts with `sc-`, `commands/<name without sc->.md` exists, and the command does not activate the skill by name) | `codegraph_search`, then Read of lines 36-58 |
| `SCHEMA = "review-ledger/1"` (K5 shared model) | `src/superclaude/cli/review/ledger.py:17`; `STATUSES` at line 19; 22 symbols; used by 4 files: `src/superclaude/cli/review/ledger_cmd.py`, `src/superclaude/cli/review/merge_cmd.py`, `tests/review/test_review_ledger.py`, and an experiment copy under `.dev/research/346-review-loop-experiments/p18/ab5/full.py` | `codegraph_node` `symbolsOnly`, then Read of lines 14-25 |
| today's command | `src/superclaude/commands/spec-panel.md` (488 lines at `44e877319`) | Read earlier in the run; sections at lines 256, 266, 453 are cited by the source |
| archive variants | `.dev/experiments/346-validation/phase5/final-bundle/builds/{diffgate,ledger,ponytail,stoprule}/source/spec-panel-<name>.md` (all present) and `.../measurements/diffgate/reviews/instruments/commands/sc/spec-panel-armb.md` (present) | `ls`, `test -f` |
| `product-paths.txt` per build | diffgate 26 lines, ledger 19, ponytail 10, stoprule 16 (armb has no build) | `wc -l` |
| EXISTING promotion targets named by the requirements | `docs/designs/spec-panel-review-loop.md`, `tests/recommend/test_routing_refresh.py`, `tests/skills/test_review_severity_rule.py` (all exist at HEAD) | `ls` |
| findings location | `.dev/research/` exists; `.dev/research/spec-panel-variants-877/` does not exist yet | `ls` |

## Dependents

The plan changes no existing symbol: it writes a new document under `.dev/research/spec-panel-variants-877/` and reads the files above. Dependents are listed for the two symbols the document describes, so that the findings do not misstate them.

| Symbol | Dependents | Resolution |
|---|---|---|
| `_has_corresponding_command` | production: `install_all_skills` (`src/superclaude/cli/install_skills.py:62`) calls it at line 90; tests: `tests/unit/test_cli_install.py` (lines 657-694, 797, 942, via `_install_skills` and five test methods); archived variant tests under `.dev/experiments/346-validation/phase5/final-bundle/builds/{diffgate,ledger,stoprule}/repo-files/tests/skills/` | production call site `call-site-verified` (Grep line 90); the rest `def-line` (shown 14 / total 14) |
| `review-ledger/1` (`SCHEMA`) | `ledger_cmd.py`, `merge_cmd.py`, `tests/review/test_review_ledger.py` | `def-line` (file-level usage from `codegraph_node`; no call site confirmed) |

## Pre-check

Advisory, read-only; the plan file was not changed by this section. Checked at 2026-11-28T23:00Z against the working tree (index_state fresh).

- Files the 19 tasks name: 19 of 20 checked paths exist. The one miss was a pre-check mistake (it looked for `FINAL-REPORT.md` under `final-bundle/`); the plan's own path `.dev/experiments/346-validation/phase5/FINAL-REPORT.md` exists and line 42 reads "Scientific conclusion | Convergence not proven; no validated winner".
- Symbols that resolve: `SCHEMA = "review-ledger/1"` (`src/superclaude/cli/review/ledger.py:17`), `STATUSES` (line 19), `new_ledger` (line 37); `CANONICAL_CAP_TEXT` (`tests/skills/test_review_severity_rule.py:237`) and `AT_CAP_CLAUSES` (line 238); the archived stoprule test imports both at line 15 and asserts them at line 167.
- Defect found and fixed in the plan (Task 8): the plan said the variant ledger script has `new_ledger`; it has `new_state` (`builds/ledger/repo-files/src/superclaude/skills/sc-review-ledger/scripts/review_ledger.py:443`, with `SCHEMA = 1` at line 34). The task now names `new_state`.
- Defect found and fixed in the plan (Task 11): the research report path embedded a `.dev/tasks/to-do/` prefix, which the gate forbids because the folder can move; the task now names the file and a `find` command. The file exists today under `.dev/tasks/to-do/` (one match).
- Dependents of touched symbols that no task names: none. The plan touches no existing symbol; it writes only under `.dev/research/spec-panel-variants-877/`. Neither target folder is gitignored (`git check-ignore` printed nothing).
- Existing files the manifest tasks will mark EXISTING: `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py` exist at HEAD (to be confirmed against the baseline commit by Task 4).
- Count: 19 tasks, 2 defects, 0 open `graph:*` notes.
