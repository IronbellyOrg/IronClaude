**Priority:** Medium

## In plain words

Background: The `scripts/` folder holds two scripts nothing references (`githubhttps.sh`, `cleanup.sh`), two analysis scripts without input data, a README that indexes none of the folder's scripts, and nine code review findings. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: no: remove both scripts, their two entries in the test list and the `scipy` dependency, after a reference search.
- `D1-b`: yes: build the writer and wire `--task-type`.
- `D1-c`: leave them as they are.

Risks: if nothing is done, this stays true: a leftover script rewrites the global git settings when run, and two analysis scripts read a data file nothing writes; nothing in the product is broken. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The `scripts/` folder holds two scripts nothing references (`githubhttps.sh`, `cleanup.sh`), two analysis scripts without input data, a README that indexes none of the folder's scripts, and nine code review findings. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: a leftover script rewrites the global git settings when run, and two analysis scripts read a data file nothing writes; nothing in the product is broken.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Will workflow metrics ever be collected (the input of `scripts/ab_test_workflows.py` and `scripts/analyze_workflow_metrics.py`)? | `D1-a`: no: remove both scripts, their two entries in the test list and the `scipy` dependency, after a reference search. `D1-b`: yes: build the writer and wire `--task-type`. `D1-c`: leave them as they are. | `D1-a`, because the project's own note says nothing writes the data file (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: No script in the folder is unreferenced, and the README lists what is there.
- N1: Do not touch `scripts/build_superclaude_plugin.py` (plugin sub-issue), `scripts/reflect_*.py` (reflect sub-issue) or the swarm scripts (swarm sub-issue).
- N2: Do not refactor `scripts/worktree_cleanup.py`.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | Nothing outside `.dev/` names `githubhttps` or `cleanup.sh`. | VERIFIED | `git grep -n -E 'githubhttps\|(^\|[^_a-z])cleanup\.sh' -- . ':!.dev' ':!.claude-audit' ':!docs/testing'` |
| F2 | `scripts/cleanup.sh` calls `scripts/validate_pypi_ready.py`, which does not exist. | VERIFIED | `sed -n '99p' scripts/cleanup.sh; ls scripts/validate_pypi_ready.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: small: 9 code review findings (2 medium) and 8 cleanup items; about half a day. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Remove `scripts/githubhttps.sh` and `scripts/cleanup.sh` after the reference search; run the suite.
  - Step 2: Answer D1 and apply it.
  - Step 3: Fix `scripts/gen_retired_install_data.py:107` and the low findings.
  - Step 4: Rewrite `scripts/README.md` as an index of the folder.

## Test plan

- Run before and after the change: `uv run pytest tests/skills tests/merged_pr_log tests/org_rulesets tests/worktree_cleanup tests/complexity_facts -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `scripts/**` without `build_superclaude_plugin.py`, `reflect_*.py`, `run_swarm_real_e2e.sh`, `swarm_env_readiness.sh` and `precommit_verify_bare_review_sync.sh`; the tests that list scripts; `pyproject.toml` (the `scipy` line only); keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/27-scripts-folder.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/27-scripts-folder.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1740 open (worktree save script).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/skills tests/merged_pr_log tests/org_rulesets tests/worktree_cleanup tests/complexity_facts -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] Tests, lint and sync pass: `uv run pytest tests/skills tests/merged_pr_log tests/org_rulesets tests/worktree_cleanup tests/complexity_facts -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `git grep -n -E 'githubhttps|(^|[^_a-z])cleanup\.sh' -- . ':!.dev' ':!.claude-audit' ':!docs/testing'`: must still show fact F1.
3. `sed -n '99p' scripts/cleanup.sh; ls scripts/validate_pypi_ready.py`: must still show fact F2.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not touch `scripts/build_superclaude_plugin.py` (plugin sub-issue), `scripts/reflect_*.py` (reflect sub-issue) or the swarm scripts (swarm sub-issue). Do not refactor `scripts/worktree_cleanup.py`.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The code review findings; `scripts/worktree_cleanup.py` and `scripts/ci_selection.py` were only partly read by the code review.

## Findings

21 statements about 9 files or subjects (audit 1, the cleanup audit of 2026-12-23: 4; audit 2, the code review of 2026-12-25: 9; audit 3, the three-pass cleanup audit of 2026-12-25: 8). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/27-scripts-folder.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/27-scripts-folder.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `scripts/cleanup.sh` (strongest grade: delete candidate; audits 1 and 3 disagree: audit 1 says look at, audit 3 says delete; the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays)
  - Re-read (VERIFIED): Search for `cleanup.sh` as a file name: 0 hits. `scripts/validate_pypi_ready.py`, which it calls, does not exist.
  - C-1144 · audit 3 · delete candidate · DELETE: STALE: no reference anywhere, replaced by `make clean`, and it points to a script that does not exist (line 99, `scripts/validate_pypi_ready.py`; glob: 0 files). Dynamic loading ruled out: (1) not importable (shell); (2) folder scans of `scripts/` ... [VERIFIED]
  - C-1162 · audit 3 · broken reference · `scripts/cleanup.sh:99` · `scripts/cleanup.sh:99` -> `scripts/validate_pypi_ready.py` (not in the `scripts/**` listing). [NOT RE-READ]
  - C-1024 · audit 2 · low · `scripts/cleanup.sh:46` · cleanup.sh never removes egg-info folders and points to a script that does not exist Evidence: `safe_remove "*.egg-info" "Egg-info directories"` [NOT RE-READ]
  - C-1025 · audit 2 · low · `scripts/cleanup.sh:69` · cleanup.sh deletes backup and temp files across the whole tree, including .git, .venv and .dev, with no confirmation Evidence: `find . -name "*.bak" -type f -delete 2>/dev/null || true` [NOT RE-READ]
  - C-0204 · audit 1 · look at · no live referrers; manual cleaner overlapping `make clean` (Makefile:73) but deletes more, including *.bak files [NOT RE-READ]
- `scripts/githubhttps.sh` (strongest grade: delete candidate; audits 1 and 3 agree (delete); the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays)
  - Re-read (VERIFIED): Search for `githubhttps` outside `.dev/`, `.claude-audit/` and `docs/testing/`: 0 hits.
  - C-0003 · audit 1 · delete candidate · one-off debug: rewrites global git config, probes unrelated repo; 5 dynamic checks clear (grep "githubhttps": 0 outside .dev/.claude-audit; .dev history only) [VERIFIED]
  - C-1143 · audit 3 · delete candidate · one-off personal setup: rewrites global git config and probes an unrelated third-party repo; transient, no successor needed (grep: 0 references, pattern: "githubhttps", searched src/ tests/ docs/ scripts/ plugins/ skills/ agents/ .github/ and root files; no ... [VERIFIED]
  - C-1149 · audit 3 · delete candidate · `scripts/githubhttps.sh`: DELETE. Already tracked in Pass 1; 0 references re-confirmed. [VERIFIED]
  - C-1026 · audit 2 · low · `scripts/githubhttps.sh:4` · githubhttps.sh rewrites the user's global git configuration and contacts an unrelated outside repository Evidence: `git config --global url."https://github.com/".insteadOf "git@github.com:"` [NOT RE-READ]
- `scripts/ab_test_workflows.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1006 · audit 2 · medium · `scripts/ab_test_workflows.py:150` · The A/B report recommends promotion for small gains and calls large gains marginal Evidence: `variant_b_stats["mean"] > variant_a_stats["mean"] * 0.8` [NOT RE-READ]
  - C-1147 · audit 3 · low · FLAG: STALE: it analyses a data file that nothing writes (`docs/memory/README.md:42`: "documented design; nothing writes it"). Decide whether workflow-metrics collection will ever be built. If not, delete this script with `analyze_workflow_metrics.py`, the ... [NOT RE-READ]
  - C-0202 · audit 1 · look at · manual A/B tool, referenced only by `docs/memory/` notes; no code or test uses it. [NOT RE-READ]
- `scripts/analyze_workflow_metrics.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1146 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: the `--task-type` option is parsed (line 326) and advertised (line 10) but never used: `main` calls `generate_report(args.period)` only (line 335). The input file has no writer either. Decide together with `ab_test_workflows.py`: ... [NOT RE-READ]
  - C-1022 · audit 2 · low · `scripts/analyze_workflow_metrics.py:326` · analyze_workflow_metrics.py accepts --task-type and ignores it Evidence: `parser.add_argument("--task-type", help="Filter by specific task type")` [NOT RE-READ]
  - C-0203 · audit 1 · look at · manual metrics tool, referenced only by `docs/memory/` notes; no code or test uses it. [NOT RE-READ]
- `scripts/gen_retired_install_data.py` (strongest grade: medium; only audit 2 names this file)
  - C-1007 · audit 2 · medium · `scripts/gen_retired_install_data.py:107` · The retire-data generator reads shipped skills from disk folders, so a leftover untracked folder hides a removed skill Evidence: `return [p.name for p in base.iterdir() if p.is_dir()] if base.is_dir() else []` [NOT RE-READ]
- `scripts/release_prep_write.py` (strongest grade: low; only audit 2 names this file)
  - C-1027 · audit 2 · low · `scripts/release_prep_write.py:87` · release_prep_write.py edit reads tags from origin without the check that origin is not the upstream project Evidence: `tags = rp._tags()` [NOT RE-READ]
  - C-1028 · audit 2 · low · `scripts/release_prep_write.py:105` · release_prep_write.py edit rewrites the version files before it knows the changelog can be cut Evidence: `if not _set_version(path, key, version):` [NOT RE-READ]
- `scripts/complexity_facts.py` (strongest grade: nit; only audit 2 names this file)
  - C-1031 · audit 2 · nit · `scripts/complexity_facts.py:226` · The gh error message of complexity_facts.py prints 'view' where the issue number belongs Evidence: `raise RuntimeError(f"gh {args[0]} view {args[1]}: {first}")` [NOT RE-READ]
- `scripts/` (strongest grade: note; only audit 3 names this file)
  - C-1158 · audit 3 · note · `reflect_*.py` · Scripts called only by their own tests: the five `reflect_*.py`, `complexity_facts.py`, `complexity_manifest_check.py`, `merged_pr_log.py`, `staging_parity.py`, `apply_org_rulesets.py` (the last four are also described in docs). [NOT RE-READ]
- `scripts/README.md` (strongest grade: note; only audit 3 names this file)
  - C-1155 · audit 3 · note · `scripts/README.md`: FLAG. Indexes none of the folder's scripts; lines 20-36 are publishing-era leftovers. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
