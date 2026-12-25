**Priority:** Medium

## In plain words

Background: The skills reflect, adversarial, auggie-review and troubleshoot contradict themselves in eight places, keep one procedure (`refs/remediation-handoff.md`) in three hand-edited copies, and the troubleshoot test data includes files git ignores. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: eight medium contradictions in the texts of four review skills make an agent's behaviour depend on which sentence it reads; a `gh` call in one skill does not name the repository. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The skills reflect, adversarial, auggie-review and troubleshoot contradict themselves in eight places, keep one procedure (`refs/remediation-handoff.md`) in three hand-edited copies, and the troubleshoot test data includes files git ignores. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: eight medium contradictions in the texts of four review skills make an agent's behaviour depend on which sentence it reads; a `gh` call in one skill does not name the repository.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Each contradiction is settled in favour of what the code does.
- G2: The review skill's `gh` calls name the repository.
- N1: Do not change the adversarial scoring rubric (issue 376 owns that).
- N2: Do not change the reflect command line (its own sub-issue).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `refs/remediation-handoff.md` exists in three skills. | VERIFIED | `ls src/superclaude/skills/*/refs/remediation-handoff.md` |
| F2 | `.gitignore:86` ignores `*.log`, and three `.log` files under `tests/troubleshoot/fixtures/` are tracked. | VERIFIED | `sed -n '86p' .gitignore; git ls-files 'tests/troubleshoot/fixtures/**/*.log'` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 37 code review findings (8 medium, 15 low ones about wording) and 11 cleanup items; about 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Add `--repo` to the `gh` calls at `sc-auggie-review-protocol/SKILL.md:329`.
  - Step 2: Settle the eight medium contradictions (`sc-adversarial-protocol/SKILL.md:2086, 2545`, `sc-reflect-protocol/SKILL.md:449, 603`, `refs/promotion-adapters.md:128, 149`, `sc-troubleshoot-protocol/SKILL.md:664`).
  - Step 3: Keep one `remediation-handoff.md` and point the other two skills at it, or add a test that pins the shared part.
  - Step 4: Add an exception rule in `.gitignore` for the tracked test `.log` files.
  - Step 5: Fix the low findings; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/troubleshoot tests/skills tests/adversarial -q`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/skills/sc-reflect-protocol/**`, `src/superclaude/skills/sc-adversarial-protocol/**`, `src/superclaude/skills/sc-auggie-review-protocol/**`, `src/superclaude/skills/sc-troubleshoot-protocol/**`, `tests/troubleshoot/**`, `tests/skills/**` that pin these texts, `.gitignore` (one exception rule); keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/18-skills-review-family.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/18-skills-review-family.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #376 open (adversarial rubric); #1261 and #1093 open (troubleshoot); #974 open (reflect matching); #1413 open (severity-rule sentence in 12 files).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/troubleshoot tests/skills tests/adversarial -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `git check-ignore -v tests/troubleshoot/fixtures/procedures/verdict-source/marker.log` prints nothing.
- [ ] Tests, lint and sync pass: `uv run pytest tests/troubleshoot tests/skills tests/adversarial -q`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `ls src/superclaude/skills/*/refs/remediation-handoff.md`: must still show fact F1.
3. `sed -n '86p' .gitignore; git ls-files 'tests/troubleshoot/fixtures/**/*.log'`: must still show fact F2.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the adversarial scoring rubric (issue 376 owns that). Do not change the reflect command line (its own sub-issue).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All code review findings here (they are about wording an agent follows; none was tried in a live session).

## Findings

56 statements about 25 files or subjects (audit 1, the cleanup audit of 2026-12-23: 7; audit 2, the code review of 2026-12-25: 42; audit 3, the three-pass cleanup audit of 2026-12-25: 7). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/18-skills-review-family.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/18-skills-review-family.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` (strongest grade: medium; only audit 2 names this file)
  - C-0887 · audit 2 · medium · `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:2086` · Return contract field unresolved_conflicts is an integer in one place and a list in another Evidence: `type: "list[string]"` [NOT RE-READ]
  - C-0888 · audit 2 · medium · `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:2545` · Adversarial pipeline mode forbids --source but its generate phases need it Evidence: `source: "Inherited from --source or upstream phase merged_output"` [NOT RE-READ]
  - C-0931 · audit 2 · low · `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1310` · Invariant probe table schema lists five categories while the probe emits six Evidence: `format: "One of: state_variables, guard_conditions, count_divergence, ...` [NOT RE-READ]
  - C-0932 · audit 2 · low · `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:2609` · Pipeline artifact routing looks for variants where Mode A and Mode B never write them Evidence: `path_pattern: "<pipeline_output>/<phase_id>/variant-*.md"` [NOT RE-READ]
  - C-0933 · audit 2 · low · `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:2801` · Blind mode replaces every model-name word in artifact text, which rewrites real content Evidence: `patterns: ["opus", "haiku", "sonnet", "claude", "gpt", "gemini"]` [NOT RE-READ]
  - C-0981 · audit 2 · nit · `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:643` · Leftover build placeholder tells the agent Mode B generation is not wired yet Evidence: `action: "Placeholder: variant generation handled in Phase 6 (T06.02)"` [NOT RE-READ]
- `src/superclaude/skills/sc-adversarial-protocol/__init__.py` (strongest grade: medium; only audit 3 names this file)
  - C-1224 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers and edit line 178. (full profile: `.claude-audit/pass2/batch-14.md`) [NOT RE-READ]
- `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (strongest grade: medium; only audit 2 names this file)
  - C-0889 · audit 2 · medium · `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:329` · Review skill posts to a pull request with gh calls that do not name the repository Evidence: `- Summary comment: 'gh pr review <PR> --comment --body-file <output-dir>/REVIEW.md'` [NOT RE-READ]
  - C-0934 · audit 2 · low · `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:40` · Skill relies on --force and --resume flags that the command does not define Evidence: `- '--depth deep' requested but the diff exceeds 5000 lines without '--force' (too ...` [NOT RE-READ]
  - C-0935 · audit 2 · low · `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:138` · Chunking thresholds overlap and the 5000-line stop is stated two different ways Evidence: `- ≤ 1500 diff lines OR ≤ 15 files: single Auggie invocation` [NOT RE-READ]
  - C-0936 · audit 2 · low · `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:330` · Skill and severity rubric disagree on which findings get inline pull request comments Evidence: `- Inline comments for each Critical and High finding (in '--depth deep' mode also for ...` [NOT RE-READ]
  - C-0982 · audit 2 · nit · `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:148` · Wave 1 exit check expects input files in a folder the steps never write to Evidence: `**Exit criteria**: 'diff.patch' (if applicable), 'files.txt', and 'metadata.json' ...` [NOT RE-READ]
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (strongest grade: medium; only audit 2 names this file)
  - C-0893 · audit 2 · medium · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:449` · Escalation table default row stops at T1 when the coverage floor or scope limit is missed Evidence: `| 8 | Default | STOP at T1 |` [NOT RE-READ]
  - C-0894 · audit 2 · medium · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:603` · The reflect skill says only its last wave writes outside the output folder, but an earlier wave writes a tracked file in the repository Evidence: `Write docs/memory/reflect/deviation-patterns-{slug}.md <merged> # Wave 5 persist ...` [NOT RE-READ]
  - C-0991 · audit 2 · medium · Reflect promotion moves task folders by default and its resume path removes the source without re-running the gate [NOT RE-READ]
  - C-0946 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:95` · Promote-anyway text counts 7 other gate conditions; the gate has 9 Evidence: `- '--promote-anyway': override 'status: partial' gate condition (all other 7 ...` [NOT RE-READ]
  - C-0947 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:270` · Budget table has no row for 52 to 64 turns Evidence: `| '6 ≤ N < 52' (inclusive 6: N=6 enters this band, NOT the previous) | Allow T1; if ...` [NOT RE-READ]
  - C-0948 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:374` · Fallback F1 is defined two ways Evidence: `- **F1**: retry the probe once after a short backoff.` [NOT RE-READ]
  - C-0949 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:706` · Line-number citations into other files point at unrelated lines Evidence: `Empty-response / partial-parse / missing-file guards apply per ...` [NOT RE-READ]
  - C-0950 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:838` · Contract field name differs from the name the gate reads Evidence: `adversarial_convergence_score: <float> | null` [NOT RE-READ]
  - C-0951 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1078` · Reflect skill and refs rely on flags that the command and the skill's own input list do not define Evidence: `**Default remediation.** Surface in report with 'Documentation note' recommendation: ...` [NOT RE-READ]
  - C-0952 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1877` · Will Not list says missing skills stop the run, while the body says fall back Evidence: `- Silently downgrade missing skills (sc-adversarial, sc-workflow-protocol): STOP ...` [NOT RE-READ]
  - C-0953 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1942` · Testability row asserts an implication the contract says can be false Evidence: `| §6.1 step 5.6 unreachable → real-boot-proven Regression | 'yaml_field' | ...` [NOT RE-READ]
  - C-0997 · audit 2 · low · Two skills define flags that their command files never declare [NOT RE-READ]
  - C-0998 · audit 2 · low · The reflect skill carries a large amount of maintainer and build-history text that is installed into every project [NOT RE-READ]
- `src/superclaude/skills/sc-reflect-protocol/__init__.py` (strongest grade: medium; only audit 3 names this file)
  - C-1227 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. (full profile: `.claude-audit/pass2/batch-14.md`) [NOT RE-READ]
- `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md` (strongest grade: medium; only audit 2 names this file)
  - C-0895 · audit 2 · medium · `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md:128` · Ref and skill disagree on whether a failed post-move check restores the moved folder Evidence: `**Auto-rollback deferral (§19.3).** v1.1 will add '--auto-rollback-on-verify-fail' ...` [NOT RE-READ]
  - C-0896 · audit 2 · medium · `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md:149` · Promotion ref lists outcome values that the skill's return contract does not allow Evidence: `- 'promotion_action': 'moved' | 'already-promoted' | 'resumed' | 'skipped' | ...` [NOT RE-READ]
- `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` (strongest grade: medium; only audit 2 names this file)
  - C-0897 · audit 2 · medium · `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:664` · Troubleshoot skill gives two different stops for a self-review blocker Evidence: `| 'self-review' flags blocker on adversarial merge | STOP at Wave 5 with 'partial' ...` [NOT RE-READ]
  - C-0959 · audit 2 · low · `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:151` · Wave 0 flag list omits two flags the skill uses Evidence: `1. Parse flags. Required: issue description OR '--scope'. Optional: '--type', ...` [NOT RE-READ]
- `tests/troubleshoot/_procedures.py` (strongest grade: medium; only audit 2 names this file)
  - C-1093 · audit 2 · medium · Most of tests/troubleshoot checks Python models that live in the tests folder, not shipped code [NOT RE-READ]
  - C-1076 · audit 2 · low · `tests/troubleshoot/_procedures.py:369` · The probe sequence in the threshold bracket model is computed and never read Evidence: `seq = [n, n - 2, n - 4, n - 6]` [NOT RE-READ]
  - C-1077 · audit 2 · low · `tests/troubleshoot/_procedures.py:403` · The test copy of the cosmetic-loop counter never resets on a Bash call and does not exempt job-*.md, against the skill text Evidence: `if tool in {"ls", "Write"} or tool.startswith("Bash"):` [NOT RE-READ]
- `tests/troubleshoot/backtest/conftest.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1558 · audit 3 · medium · FLAG: STRUCTURAL ISSUE (two unused fixtures, which is the whole file). Action: delete the file, or switch `test_git_replay_integration.py` and `test_catch_rate_aggregation.py` to use the two helpers. Deleting is the smaller change. Evidence that settles it: a ... [NOT RE-READ]
  - C-1079 · audit 2 · low · `tests/troubleshoot/backtest/conftest.py:21` · Five shared fixtures and markers are defined and never used Evidence: `def replay_scratch_root() -> Iterator[Path]:` [NOT RE-READ]
  - C-0326 · audit 1 · look at · auto-loaded by pytest, but no test uses its two fixtures (`replay_scratch_root`, `catch_rate_output_dir`). [NOT RE-READ]
- `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json` (strongest grade: low; only audit 3 names this file)
  - C-1293 · audit 3 · low · FLAG - MISPLACED - evaluation input inside the distributable skill, against the project rule that evaluation material lives under `.dev/eval-workspaces/<skill>/`. Action: compare with the `.dev` copy, keep one there, delete this one, and edit ... [NOT RE-READ]
- `src/superclaude/skills/sc-reflect-protocol/refs/cost-profile.yaml` (strongest grade: low; only audit 3 names this file)
  - C-1296 · audit 3 · low · FLAG - STALE - false claim about its own upkeep: line 10 and line 23 say a make target "regenerates this file", and `refs/ops-integration.md:69` says the target is idempotent, but the target only echoes a reminder. Action: reword those three lines to "edited ... [NOT RE-READ]
- `src/superclaude/skills/sc-reflect-protocol/refs/input-resolution.md` (strongest grade: low; only audit 2 names this file)
  - C-0954 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/refs/input-resolution.md:7` · Input-resolution ref is out of step with the skill's flag list Evidence: `The skill accepts 20 flags. Semantics:` [NOT RE-READ]
- `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md` (strongest grade: low; only audit 2 names this file)
  - C-0955 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:39` · Reflection rubric names deviation classes that the skill does not define Evidence: `**Measures:** Whether each deviation from spec is classified unambiguously as one of ...` [NOT RE-READ]
  - C-0956 · audit 2 · low · `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:177` · Calibrator selection rule depends on an ordering and a ref file that do not exist Evidence: `The spec specifies "highest-capability calibrator class from the disjoint set" but ...` [NOT RE-READ]
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md` (strongest grade: low; only audit 2 names this file)
  - C-0960 · audit 2 · low · `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md:67` · Handoff ref Phase A omits the impact step the skill requires Evidence: `1. Write '<output-dir>/remediation-source.md' (the 'sc:workflow' source), built from ...` [NOT RE-READ]
- `tests/troubleshoot/backtest/_impl_guard.py` (strongest grade: low; only audit 2 names this file)
  - C-1078 · audit 2 · low · `tests/troubleshoot/backtest/_impl_guard.py:6` · Skip guards and docstrings still describe the troubleshoot hardening references as not landed, and claim the repository has no xfail Evidence: `''importorskip'' (nothing to import) and never ''xfail'' (zero occurrences in this ...` [NOT RE-READ]
- `tests/troubleshoot/backtest/git_replay.py` (strongest grade: low; only audit 2 names this file)
  - C-1080 · audit 2 · low · `tests/troubleshoot/backtest/git_replay.py:235` · Backtest teardown runs git worktree prune on the real shared repository Evidence: `["git", "worktree", "prune"],` [NOT RE-READ]
- `tests/troubleshoot/backtest/test_backtest_e1.py` (strongest grade: low; only audit 2 names this file)
  - C-1081 · audit 2 · low · `tests/troubleshoot/backtest/test_backtest_e1.py:75` · Backtest tests end by asserting fields of an object they built on the line above Evidence: `assert result.verdict == VERDICT_MISS and result.negative_witness is True` [NOT RE-READ]
  - C-1082 · audit 2 · low · `tests/troubleshoot/backtest/test_backtest_e1.py:88` · The 'new gate catches' backtest checks pass on almost any text, for example any file containing the word runtime Evidence: `assert "--file" in text or "runtime" in low or "entrypoint" in low, (` [NOT RE-READ]
  - C-1094 · audit 2 · low · Several tests create files outside pytest's tmp_path [NOT RE-READ]
- `tests/troubleshoot/backtest/test_catch_rate_aggregation.py` (strongest grade: low; only audit 2 names this file)
  - C-1083 · audit 2 · low · `tests/troubleshoot/backtest/test_catch_rate_aggregation.py:107` · Catch-rate collection test compares a value with the same expression that produced it Evidence: `assert rec.verdict == (VERDICT_CATCH if ref_present else VERDICT_MISS)` [NOT RE-READ]
- `tests/troubleshoot/e2e-backtest-scenarios.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1579 · audit 3 · low · FLAG: STALE. Claims checked: (1) FALSE: "the NFR-1 replay suite that executes them is deferred to milestone M5" and "not pytest-collected" (lines 4-5, 8): the six replay test files above exist and are collected. (2) FALSE: "The 13 unit + 5 integration tests ... [NOT RE-READ]
  - C-0327 · audit 1 · look at · manual scenarios, replay suite deferred (line 6); no references outside .dev; unchecked whether superseded. [NOT RE-READ]
- `src/superclaude/skills/sc-adversarial-protocol/refs/agent-specs.md` (strongest grade: look at; only audit 1 names this file)
  - C-0259 · audit 1 · look at · shipped, pinned by `test_cli_install.py:178`, but its own SKILL.md never names or loads it. [NOT RE-READ]
- `tests/troubleshoot/fixtures/procedures/verdict-source/conclusion-only.log` (strongest grade: look at; only audit 1 names this file)
  - C-0331 · audit 1 · look at · tracked in git but also matched by .gitignore [NOT RE-READ]
- `tests/troubleshoot/fixtures/procedures/verdict-source/marker.log` (strongest grade: look at; only audit 1 names this file)
  - C-0332 · audit 1 · look at · tracked in git but also matched by .gitignore [NOT RE-READ]
- `tests/troubleshoot/fixtures/procedures/verdict-source/no-marker.log` (strongest grade: look at; only audit 1 names this file)
  - C-0333 · audit 1 · look at · tracked in git but also matched by .gitignore [NOT RE-READ]
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST` (strongest grade: look at; only audit 1 names this file)
  - C-0334 · audit 1 · look at · tracked in git but also matched by .gitignore [NOT RE-READ]
- `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` (strongest grade: note; only audit 3 names this file)
  - C-1338 · audit 3 · note · `refs/remediation-handoff.md` · **FLAG** `refs/remediation-handoff.md` in `sc-reflect-protocol`, `sc-troubleshoot-protocol`, `sc-auggie-review-protocol`: one procedure kept in three hand-edited copies (28% to 40%), already drifted. `superseded_by|review_verdict` gives 3 hits in reflect and ... [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
