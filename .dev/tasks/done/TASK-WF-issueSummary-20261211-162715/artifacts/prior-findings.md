# Reflect report (UC-1, pre-execution): plan TASK-WF-issueSummary-20261211-151827 against issue 1273

```yaml
contract_version: 1.9.0
status: partial                      # one citation dropped by the evidence validator (corrected below)
mode: pre
tier_reached: 2
confidence_calibrated: 0.78          # Wave 1D blind calibrator on the Tier 1 card; reviewer cards calibrated 0.87 and 0.85
citations_total: 65
citations_revalidated: 65
citations_dropped: 1
citations_inferred: 3                # UNVERIFIED claims kept in the report: F-5 consequence, two probe notes
citation_budget_policy: full_reread
coverage_degraded: null
finding_counts: {blocking: 3, label_high: 0, medium: 2, note: 5}
```

**Verdict: the plan is not ready to run.** It has 3 Blocking findings (F-1, F-2, F-3), 2 Medium (F-4, F-5) and 5 Notes (F-6 to F-10). Every one of the 11 source requirements has a task (coverage 1.0), but three acceptance checks or targets in Tasks 5, 6 and 9 cannot work as written. The repair is small and local to the plan file (R-001 to R-003).

**Status is `partial`, not `success`:** the evidence validator dropped one citation (a `D08` line that Task 4 does not change) and corrected three others; all four are fixed in this text. A review that drops nothing would have been the suspicious outcome.

**How to read it:** plan lines are `plan:N`; findings are graded by what changes if the flawed text is corrected (Blocking for a changed decision, a missing step or a safety risk; Medium for a real defect nothing named rests on; Note for wording). There is no diff in a pre-execution review, so no deviation classes apply; no data loss or secret exposure was found.

## Inferred requirements (Pass 2)

Ten requirement-shaped statements were found in the source that carry no requirement id (Pass 1 found 11 labelled ones, `source.md:46-56`). Each row is a verbatim quote with its source line and the task its words match (a word-overlap rule, threshold 0.6; it is a matcher, not a judgement). Eight match a task; two do not, and neither is a plan gap: INF-006 is an out-of-scope note that the plan states under Constraints (`plan:19`), and INF-010 is covered by Task 1's test list (`plan:39`) but its words fall under the threshold. INF-002 matched Task 1 by shared words; its real deliverables are Tasks 2 and 3.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "add a tested 707-character paragraph to `pragmatic.md`" | source.md:17 | Task 1 (containment, 0.8571) |
| INF-002 | "generate a helper version of at most 9,000 characters from marked sections of `pragmatic.md` (one authored source)" | source.md:17 | Task 1 (containment, 0.8571) |
| INF-003 | "make the hook send that helper version and keep its missing-file behaviour (no stdout, stderr message, exit 1)" | source.md:17 | Task 4 (containment, 0.7143) |
| INF-004 | "add a size and paragraph test plus hook-output tests, with the new file installed and synced through the normal path" | source.md:17 | Task 7 (containment, 0.6667) |
| INF-005 | "after install, a live check that 10 tier-2 GPT helpers all save their files with no "Output too large" preview" | source.md:17 | Task 10 (containment, 0.9333) |
| INF-006 | "Stripping Claude Code's note with `CLAUDE_CODE_REMOVE_PROMPT_STRINGS` and renaming existing report files are out of scope." | source.md:17 | none (0.4667); stated at plan:19 |
| INF-007 | "keep-without-force and backup-on-force semantics must be preserved" | source.md:29 | Task 8 (containment, 0.8571) |
| INF-008 | "Has no output-styles step at all today and `.claude/output-styles/` does not exist; both sync and verify need one." | source.md:30 | Task 5 (containment, 0.6667) |
| INF-009 | "so a payload test must run the real source script (an isolated HOME)" | source.md:31 | Task 7 (containment, 0.875) |
| INF-010 | "Pins the full style's communication wording and wrap-up headings; marking sections must not break it." | source.md:33 | none (0.4545); covered at plan:39 |

Coverage: `coverage_pct` 1.0 (11 of 11 labelled requirements have a task whose `Covers:` line names them: `plan:31,45,58,74,87,102,114,126,150`); `coverage_pct_union` 0.9048 (19 of 21); `S_dev_density` 0.0952. Full matrix: `artifacts/coverage-matrix.yaml`.

## Findings

Plan lines are cited as `plan:N` (the file `.dev/tasks/to-do/TASK-WF-issueSummary-20261211-151827/TASK-WF-issueSummary-20261211-151827.md`). This is a pre-execution review, so there is no diff and no deviation class; each finding carries the review grade instead (Blocking, Medium, Note; the rule is in the reviewer agent's definition). Findings F-1, F-2, F-4 and the Notes F-6 to F-9 come from the two reviewer cards after the debate (merged ids M1 to M7 in `adversarial/merged-verdict.yaml`); F-3, F-5 and F-10 were carried from the Tier 1 card.

### Finding F-1: The two drift guards cannot detect a stale committed helper

- **Grade:** Blocking (Decision). Affected action: Task 5's Makefile edit (`plan:91`) and Task 6's drift test (`plan:106`, `plan:109`). Source: reviewer 1 F1 (merged M1), corrected by the debate and the invariant probe (INV-001, INV-002).
- **Location:** `plan:20`, `plan:85-96`, `plan:106`, `plan:109-110`
- **Source requirements affected:** REQ-1273007, REQ-1273009, REQ-1273010
- **Evidence:** `plan:91` makes `make sync-dev` run the generator with `--write`. CI runs `make sync-dev` before the main pytest step (`.github/workflows/test.yml:37-38`, pytest at `:46-47`) and runs `make sync-dev` (`:127`) before `make verify-sync` (`:131`). `pyproject.toml:85-86` force-includes the `src` folder as it is at build time in the wheel.
- **Why it blocks:** the plan says `make verify-sync` and a pytest drift test keep the helper in line with `pragmatic.md` (`plan:20`). After CI's `sync-dev`, the helper always equals the generator's output, so the `--check` guard and the equality test always pass. A marked section edited without committing the regenerated helper, or a committed helper that was edited by hand or merged wrongly, ships. The paragraph, size and malformed-marker checks still work for edits made to `pragmatic.md`. The plan's acceptance bullets (`plan:94-96`, `plan:109-110`) also never run the steps in CI's order (stale helper, then `make sync-dev`, then the checks), so even a repaired design would not be shown to work.
- **Fix direction:** stop `sync-dev` from writing the helper (run the generator with `--write` as a separate developer step; `sync-dev` and `verify-sync` only check), then add an acceptance bullet in CI's order: append a line to the source helper, run `make sync-dev`, and require `make sync-dev` or `make verify-sync`, and the Task 6 drift test, to fail. If `sync-dev` only checks, the undo step in Task 5 must run the generator before `make sync-dev`, and other callers of `sync-dev` then fail on a stale helper: the three CI jobs, `update.sh:7-9` and `tests/paid/overlay.py:47-50`.

### Finding F-2: Task 5 expects exit status 1 from `make`, which exits 2

- **Grade:** Blocking (Decision). Affected action: Task 5's third acceptance bullet (`plan:96`), which covers both drift cases. Source: reviewer 2 F1 (merged M2); the orchestrator confirmed the exit status with a test recipe.
- **Location:** `plan:93-96`
- **Source requirements affected:** REQ-1273010
- **Evidence:** `plan:96` says `make verify-sync` "reports `DIFFERS` for it and exits 1". The drift branch of the recipe ends with `exit 1` at `Makefile:352` (branch at `:348-353`). GNU make exits 2 when a recipe fails, so correct drift detection fails the check as written. `source.md:55` (REQ-1273010) requires sync and verify integration and names no exit code.
- **Fix direction:** expect exit status 2, or require a nonzero status if the exact number is not part of the contract.

### Finding F-3: Task 9 edits the superseded test guide

- **Grade:** Blocking (Decision). Affected action: Task 9's target file and acceptance checks (`plan:138-146`). Source: Tier 1 card finding T1-F4, which graded it a Note on the guess that the other guide might be a frozen snapshot; the Wave 1D calibrator pointed out the opposite and the orchestrator re-read the guide.
- **Location:** `plan:138-146`
- **Evidence:** the plan names `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md`. `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md:5` says "**Supersedes** `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md`". D08 is the newest hooks guide (`docs/testing/v6.0.0` has none) and still says the hook only reads `~/.claude/output-styles/pragmatic.md` (D08 lines 78-81) and expects the missing-style stderr path to end `pragmatic.md` (D08 lines 321-326). After Task 4 both statements are false in the current guide. `docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md:48,64` also expects `# Pragmatic Mode` as the first line of the style text (the 4th printed line) and the old stderr path; it sits in the same folder as D08 and the plan does not name it.
- **Fix direction:** change Task 9's target to D08 (and say whether D09 and D05 are to be touched or are frozen records).

### Finding F-4: The helper drops the review-severity rule and the docs that say subagents get it go stale

- **Grade:** Medium (category: other). Source: reviewer 1 F3 (merged M3), with its premise corrected by the invariant probe (INV-006); `technical-architecture.md:63` added by the orchestrator.
- **Location:** `plan:33`, `plan:138-146`
- **Source requirements affected:** REQ-1273002, REQ-1273003
- **Evidence:** the rule S1-S5 sits at `src/superclaude/output-styles/pragmatic.md:241-245` (right after the PASS/FAIL bullet at `:240`; two later bullets follow at `:246-247`), in the unmarked section `### Completion, testing, and quality gates` (heading at line 230). `docs/developer-guide/review-severity-rule.md:57-58` says every subagent receives it; `docs/developer-guide/technical-architecture.md:63` and `:87` say the hook injects `pragmatic.md`. Today an oversized hook output is saved to a file and the helper receives its path with a 2,000-character preview; after Task 4 the helper has neither the text nor the path.
- **Why Medium:** no source requirement asks for S1-S5 in the helper. It needs a recorded decision (include the section in the helper, or accept the omission) and an update of the two developer-guide files.

### Finding F-5: The helper file may appear as a selectable output style

- **Grade:** Medium (consequence UNVERIFIED). Source: Tier 1 card finding T1-F3.
- **Location:** `plan:154`
- **Evidence:** `src/superclaude/cli/install_keep.py:6-8` names backups `<name>.bak.<UTC stamp>` "which Claude Code does not load", which implies Claude Code loads other `.md` files in `~/.claude/output-styles/`. If so, `pragmatic-helper.md` appears as a style named Pragmatic Helper, and a main-session user who picks it gets work rules without the communication rules. Task 10 only records whether it appears; no task mitigates it.

### Notes

- **F-6 (merged M4):** Task 2 fixes the generator's source and target from its own path and gives no path option (`plan:49`), while Task 6 needs `--check` tested on temporary copies (`plan:106`). Copying the module into a temporary `cli/` folder beside a temporary `output-styles/` folder works with the plan's own path calculation; the plan does not say so. (Reviewer 1 graded this Medium; the advocates agreed on Note.)
- **F-7 (merged M5):** Task 10 says to force the update "if an older installed `pragmatic.md` is kept" (`plan:154`); a plain install keeps both an existing differing `pragmatic.md` (`src/superclaude/cli/install_user_setup.py:107-111`) and an existing hook script, which is skipped without force (`src/superclaude/cli/install_hooks.py:290-292`), so the plan line is incomplete rather than wrong. The task's own "hook matches its source" check would still catch the script.
- **F-8 (merged M6):** Task 8 says adding the helper name to `_PACKAGE_RESOURCES` makes the missing-source test cover it (`plan:130`); that test swaps the source folder for an absent one and never reads the names (`tests/unit/test_cli_install.py:1052-1058`).
- **F-9 (merged M7):** Task 1's insertions before `pragmatic.md:240` (about 16 to 20 lines) shift the review-severity lines, so documents that cite `pragmatic.md:241-245` go stale (`docs/developer-guide/review-severity-rule.md:20,24-28,67`); no test pins them.
- **F-10 (Tier 1 card T1-F1):** Task 1's size caution (`plan:33`, "at most about 7,900 characters") measures lines that include an unmarked section; the marked blocks measure about 6,877 characters (counted by the debate advocates; 6,873 by the Tier 1 card). Wording only; Task 3 measures the real file.
- **Probe notes (invariant probe, all LOW, unaddressed):** the newer D05 guide expects the old text (see F-3); the new `.claude/output-styles/` mirror is protected from staging only by `.gitignore:127`, while `scripts/precommit_block_claude_mirrors.sh:5-10` lists five other folders; Claude Code may also read project-level styles from that folder (general knowledge, UNVERIFIED); no generator test pins whether exactly 9,000 characters passes or whether the cap covers the whole file or the body; and Task 5's `uv run python` step would run in CI jobs; the test job installs outside the lock (`.github/workflows/test.yml:26-29`; `uv run --no-project python` avoids the environment sync: UNVERIFIED).

## Review process notes

- **Tier and engine:** Tier 2, rule 4 (the plan touches four domains: code, infra, tests, docs). The Tier 1 card's blind calibrated score was 0.78 (self-reported 0.90), which also fires rule 6 (below 0.85). Engine: the default panel engine, template `@wonsol`, environment anthropic-only.
- **Reviewers:** two (requested 3, the panel resolved 2: slot t5c had no model left after exclusion; the two-reviewer floor is met). Reviewer 1: analyzer persona, the sonnet alias (pinned `claude-sonnet-5-5`; its self-report says `claude-gw-tier1b[1m]`). Reviewer 2: QA persona, the haiku alias (pinned `claude-haiku-5-5`; its self-report says "OpenAI GPT"), so `identity_mismatch_suspected` is true and no claim of verified independence is made. The executor class (the author of the plan) was not resolved (`executor_class_resolved` false), so the anti-self-confirmation guarantee is weaker than designed. The vendor-diversity heuristic reads `single` from the alias names, but the reviewer 2 self-report suggests two vendors were in fact used.
- **Calibration:** independent opus-alias calibrators (disjoint from the reviewer aliases): reviewer 1 card 0.87, reviewer 2 card 0.85 (on the floor). Records: `reviewer-cards/reviewer-1-calibration.md`, `reviewer-cards/reviewer-2-calibration.md`.
- **Debate:** adversarial merge (Mode A, depth standard). Round 1 agreed on 8 of 11 diff points, Round 2 on 11 of 11 (convergence 1.0). The clustering tool reported `cluster_agreement` 0.989 because it grouped reviewer 1's CI finding and reviewer 2's exit-status finding by overlapping citations on Task 5; they are two different defects, so that figure is not real agreement and is not used. Base: variant 1 (0.8762 against 0.6503).
- **Invariant probe (Round 2.5):** 16 points, 0 HIGH unaddressed (the gate does not block), 3 MEDIUM and 6 LOW unaddressed; the MEDIUM items are folded into F-1 and F-4.
- **Size cap scope (settled in the debate):** the Claude Code hooks reference says each `additionalContext` string is measured on its own even when several hooks run for the same event (https://code.claude.com/docs/en/hooks, read by both advocates), so the freshness hook's separate text does not count against the helper's 10,000 characters. Task 10's live check remains the end-to-end test.
- **Tested paragraph length:** the paragraph is 706 characters as stored (`.dev/tasks/to-do/TASK-WF-issueSummary-20261211-151827/artifacts/tested-paragraph.txt`); the issue says 707, probably a trailing newline. The plan compares exact text, never a length (`plan:21`).
- **Not run:** no test, install or live helper; the only commands were the orchestrator's `make` exit-status check, character counts, and the file reads. Task 10's live acceptance (10 tier-2 helpers) cannot be checked by a review and is untouched.
- **Fallbacks:** none of the F1, F2 or F3 adversarial fallbacks fired; the optional analytical review of the refactoring plan was skipped; the Wave 1D calibrator was the only blind check of the Tier 1 card.

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 65` = 0.05

The three UNVERIFIED claims are F-5's consequence (the helper appearing in the output style picker) and two probe notes (project-level styles in `.claude/output-styles/`; `uv run --no-project python` avoiding an environment sync). None carries a Blocking grade. The warning threshold (more than 20 citations and more than half inferred) is not reached.

## Recommendations

### Recommendation R-001: Change Task 5 and Task 6 so a stale committed helper fails a check

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261211-151827/TASK-WF-issueSummary-20261211-151827.md` (Constraints line `plan:20`, Task 5 `plan:85-96`, Task 6 `plan:100-110`)
- **Change:** `make sync-dev` stops writing the helper (the generator `--write` becomes a separate developer step; `sync-dev` and `verify-sync` only check); add an acceptance bullet in CI's order: append a line to the source helper, run `make sync-dev`, require `make sync-dev` or `make verify-sync`, and the Task 6 drift test, to fail; adjust the undo step and name the callers that then fail on a stale helper.
- **Verifier:** the new bullet exists in Task 5; re-read `.github/workflows/test.yml:37-47` and `:125-131` and confirm no step regenerates the helper before the checks.
- **Linked findings:** F-1
- **Priority:** P0

### Recommendation R-002: Correct the expected exit status in Task 5

- **File:** the same plan file, `plan:96`
- **Change:** replace "exits 1" with "exits 2" (or "exits nonzero").
- **Verifier:** `printf 't:\n\t@exit 1\n' | make -f - t; echo $?` prints 2, and the plan line matches it.
- **Linked findings:** F-2
- **Priority:** P0

### Recommendation R-003: Point Task 9 at the current hooks guide

- **File:** the same plan file, Task 9 (`plan:138-146`); target `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md` (lines 78-81 and 321-326, plus the stand-in `pragmatic.md` that its test setup creates at lines 137 and 161, which the hook step relies on and which must become `pragmatic-helper.md` after Task 4)
- **Change:** name D08 as the file to update (and say whether D09 and D05 are frozen records); update its citations after Task 4.
- **Verifier:** after Task 9, `grep -n "pragmatic.md" docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md` shows no statement that the hook reads `pragmatic.md`.
- **Linked findings:** F-3
- **Priority:** P0

### Recommendation R-004: Record the decision on the review-severity rule and update the two developer guides

- **File:** the same plan file (Task 1 or Task 9); `docs/developer-guide/review-severity-rule.md:57-58`, `docs/developer-guide/technical-architecture.md:63,87`
- **Change:** decide whether the helper includes the section holding S1-S5 (mark it in Task 1) or accepts the omission; add a task line that updates the two guides.
- **Verifier:** the plan names the decision; after Task 4 the guides no longer say every subagent gets S1-S5 from `pragmatic.md` unless the helper carries it.
- **Linked findings:** F-4
- **Priority:** P1

### Recommendation R-005: Decide how to handle the helper appearing in the output style picker

- **File:** the same plan file (`plan:20`, Tasks 2, 3, 5, 8 if renamed or moved; Task 10 `plan:154` if only observed)
- **Change:** either accept and record the observation in Task 10, or name the asset so Claude Code does not list it.
- **Verifier:** after install, list `~/.claude/output-styles/` and open the Claude Code output style picker.
- **Linked findings:** F-5
- **Priority:** P1

### Recommendation R-006: Tidy the Notes

- **File:** the same plan file (Task 2 `plan:49`, Task 8 `plan:130`, Task 10 `plan:154`, Task 1 `plan:33`)
- **Change:** one sentence each: say the generator test copies the module into a temporary folder; say the missing-source test does not read the manifest names; add the hook script to what a plain install keeps; trim the size caution to the measured figures; and note that the review-severity line numbers cited in `docs/developer-guide/review-severity-rule.md:20,24-28,67` shift after Task 1.
- **Verifier:** re-read the four lines.
- **Linked findings:** F-6, F-7, F-8, F-9, F-10
- **Priority:** P2
