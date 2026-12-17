# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/reflect/pre-ownerDecisionC-20261130204644/reviewer-cards/reviewer-2-card.md
**Rubric**: /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md (five reflection dimensions; the troubleshoot rubric was not used)
**Card tier**: 2 (persona qa)
**Timestamp**: 2026-11-30T21:00:30Z
**Calibrator class**: sonnet slot (claude-gw-tier1b), disjoint from the reviewers; equal to the executor class (three-way partition degraded).
Persisted by the orchestrator on receipt, 2026-11-30T21:02Z.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.85 | About 30 citations re-read and nearly all match. Two are stretched: `tests/issue_pipeline/test_brief.py:252-280` pins section 5 of the contract, and Task 4 adds its bullet near line 316, so it would not break that test; `tests/commands/test_issue_command.py:321-322` shows only a `SKILL.read_text` call, so it does not show the changed skill is consumed. Several consumer-test citations could not be verified (listed at the end). |
| Coverage completeness | 0.90 | Covers all 7 tasks, all 15 INF rows (matches `t1-card.md:15-29`), every Tier 1 gap and risk, and the structural gate. Catches the unlisted "plan only; no code edit" heading (F7). Does not cover the Task 7 `--prompt` constraint (see F2). |
| Deviation-classification clarity | 0.65 | Each finding has one label, one grade and a rationale, no hedging. Three of the five Blocking grades fail the stated rule (F1, F5, F6). F1 is called "Missing" although the behaviour is specified and a test exists. |
| Risk surface coverage | 0.80 | Covers the atomic write, untracked-file and symlink handling, the 949 overlap, already-running workers, shared `finish()` wiring, preflight interaction and omitted regression consumers. Misses that Task 7 cannot reach a pre-prompt state through the only launch form the plan allows; does not consider whether Task 5's subprocess-only style limits any atomicity test. |
| Recommendation actionability | 0.80 | Every recommendation names a task and a success criterion. The F1 fix gives no mechanism for how a subprocess test tells a rename from a copy. The F2 fix ("capture before any prompt") does not say how, because Task 7's acceptance allows only commands that appear in `orca_worktree.py:1826-1829`, and that form always passes `--prompt`. |

## Stage-2 trace

| Step | Value |
|---|---|
| mean of five dimensions | 0.80 (0.85 + 0.90 + 0.65 + 0.80 + 0.80 = 4.00, divided by 5) |
| caps | none (the rubric defines no additional cap for these inputs) |
| **Calibrated C** | **0.80** |
| Self-reported | 0.91 |
| Delta | -0.11. The card is mostly well grounded but over-grades three findings. |

The rubric's threshold guidance says C below 0.85 is an automatic ESCALATE. The card's overall verdict (FAIL) survives the regrading, because F2 and F3 stay Blocking. The self-reported vendor ("OpenAI GPT, exact model identifier unavailable") is unverifiable from the card text; the header says `model_class: haiku` and pins `claude-gw-tier2`, which contradicts the self-report.

## Verdict on each grade

- **F1: downgrade Blocking (Missing) to Medium.** The weakness claim is true: Task 5 (plan:115) checks that no `.tmp` file remains and that a read-only `.claude` refuses the write with the original bytes intact, and a copy-over-destination writer using `mkstemp` would pass both. But `atomic_write_text` at `orca_worktree.py:183-201` uses `mkstemp` and `os.replace`, and Task 1 (plan:36) says to reuse it unchanged, so the behaviour source.md:7 requires (temp file plus atomic rename) is specified in substance, and a test labelled atomic write exists (source.md:11) that tests the failure-leaves-original-intact property, weakly. Nothing named changes if the test is strengthened. A cheap fix: assert that the inode changes on a content-changing rewrite (the plan already reads inodes in its idempotence test).
- **F2: uphold Blocking (Decision).** Task 7 (plan:147) launches with `orca agent launch ... --prompt "Reply with the single word: ready"` and reads the screen after the session is idle, one finished turn. SUMMARY.md:9-10 shows D1 (fresh, nothing typed) reads `❯ Try "refactor ccsession"` and D2 (same session after one turn) reads a bare `❯`; so an unprepared session also reads bare after one turn, and the first read cannot fail for the startup example. source.md:11 names the check as a fresh session compared against D1, so this is a named acceptance check that cannot do its job. The launch form at `orca_worktree.py:1826-1829` always passes `--prompt`; whether `--prompt` can be omitted is unverified.
- **F3: uphold Blocking (Decision), borderline.** Plan:70 uses `git diff --name-only` to claim nothing outside the repository is edited; that command lists only repository paths, so the `~/.claude/settings.json` half is vacuous. It is a named acceptance check that would change if corrected, so the stated rule makes it Blocking. Mitigating: the prohibition is stated at plan:20, no task edits `~/.claude`, and the `ccsession-orca` half is effective. Medium would be defensible under a narrow reading of "named acceptance check".
- **F5: downgrade Blocking (Decision) to Medium.** Plan:91 gives the bullet "in substance" with the hedge "normally shows no grey suggestion", states the coverage limit and keeps "send nothing when unsure"; plan:25 openly marks the outcome unverified. No decision, number or required behaviour changes if the wording is softened; no data or safety boundary is at risk because the veto stays. The planned `RULE_PHRASES` test pins fragments of that sentence, so a rewording is cheap: Medium.
- **F6: downgrade Blocking (Decision) to Medium.** The "continue" rests on a premise the plan itself marks UNVERIFIED (plan:23), which is the real weakness. But it does not change a named decision: source.md:21 allows "a separate function that does not touch the same lines"; plan:23 describes the new code as one function, one call, one `WARNING_ORDER` entry and appended tests and docs, and says whoever lands second rebases and re-runs both test files. The failure mode is a merge conflict, not lost data.
- **F4 (Medium): agree.** The card says outright that no regression is established.
- **F7 (Note): agree.**

## Citations that could not be verified

- `tests/hooks/test_launch_level_pre_push.py:31-43` and `tests/hooks/test_launch_level_guard_worker.py:347-353` (F4).
- `tests/skills/test_issue_worker_agents.py:332-340`, `tests/skills/test_issue_t1_fallback.py:17-35` and `tests/issue_watch/test_marker_contract.py:20,28-39`.
- `tests/issue_pipeline/test_brief.py:105-111` (lines 252-280 were read and found less relevant than the card claims).
- Whether `SKILL` in `tests/commands/test_issue_command.py:322` is the `sc-issue-protocol` skill.
- Whether `orca agent launch` accepts a call without `--prompt`. Neither source.md nor the plan establishes it.
- `tests/skills/test_worker_contract.py` line ranges were not re-checked, since only the plan cites them.
