# Reviewer 1 card (analyzer, sonnet)

Saved by the orchestrator from the reviewer's returned message (complete).

**Verdict: FAIL**

Two findings are Blocking: a wrong count in Task 1's acceptance check, and Task 4 telling the editor to write a picker ID that the plan's own constraint forbids. Medium findings and notes follow. Nothing was run. I read the files and used Grep and Read only.

## Findings

### F1: Blocking (Decision), Task 1's acceptance check quotes the wrong count (12 where the live count is 14)
**Evidence:**
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:34` says `grep -h "^model:" ... | sort | uniq -c` "shows 12 lines with `claude-gw-tier1b` plus the three issue-worker and three issue-judge pins".
- The live agent files give 14 `claude-gw-tier1b` lines. That is the 12 moved agents (`src/superclaude/agents/audit-analyzer.md:5`, `audit-comparator.md:5`, `audit-consolidator.md:5`, `audit-scanner.md:5`, `audit-validator.md:5`, `confidence-calibrator.md:6`, `eval-docs-loader.md:6`, `eval-run-reporter.md:6`, `evidence-validator.md:6`, `reflect-reviewer.md:6`, `reuse-auditor.md:6`, `workflow-reviser.md:6`). It also includes `issue-worker-t1.md:6` and `issue-judge-t1.md:6`.
- The other counts match: 2 `claude-gw-tier2` (the t2 worker and judge), 2 `claude-gw-tier2b` (the t3 worker and judge), 2 `opus` (`auggie-reviewer.md:6`, `eval-suite-author.md:6`) and 32 `inherit`.
- Read literally, the criterion fails. `uniq -c` prints 14 for tier1b, and the criterion also double-counts the two tier1b issue pins. The paragraph counts would be built from the same wrong total.

**What changes if corrected:** The acceptance sentence must say 14 tier1b lines (12 moved agents plus `issue-worker-t1` and `issue-judge-t1`), 2 tier2, 2 tier2b, 2 opus and 32 inherit. The paragraph must not imply that "12 agents pin tier1b" is the whole tier1b population, because the two issue pins are tier1b as well.
**Affected action:** Task 1's acceptance check and the `./artifacts/t1-model-lines.txt` comparison.
**Confidence:** 0.95

### F2: Blocking (Decision), Task 4 tells the editor to write `claude-gw-tier1b` in the developer guide, which the plan's own Constraints and the spec forbid
**Evidence:**
- Plan line 66 (Task 4) says an agent file may name "a known ccsession tier picker ID such as `claude-gw-tier1b`".
- Plan line 21 (Constraints) says no picker ID, "for example `claude-gw-tier1b`", is written "into the cleanup-audit files or the developer guide".
- The spec says the same at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:20`: "No picker id and no undated native model id is added to the cleanup-audit files, the developer guide or any text outside the allowed paths."
- The target paragraph, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414`, already contains `claude-gw-tier3`, so the rewrite is also the chance to drop that ID.
- Task 4's acceptance criteria (plan lines 69-71) do not check that the paragraph contains no `claude-gw-` string. The test `test_tier_ids_appear_only_in_allowed_paths` scans only `src/superclaude/*` (`tests/skills/test_model_alias_policy.py:110`, `:251-266`), so nothing mechanical catches the violation either.

**What changes if corrected:** Task 4 must drop "such as `claude-gw-tier1b`" and describe the tier picker ID case without writing an ID. It should also say to remove the existing `claude-gw-tier3` example. An acceptance check should require no `claude-gw-` string in the paragraph.
**Affected action:** the Task 4 edit to line 414 of the developer guide.
**Confidence:** 0.9

### F3: Medium, Tasks 1 and 4 describe the rule for ordinary agents more narrowly than the test enforces
**Evidence:**
- `tests/skills/test_model_alias_policy.py:3-6` and `:152-161` (`_model_allowed`) let an ordinary agent name an alias, `inherit`, a known tier ID, or the picker ID of any non-image gateway model in or out of a tier (owner decision of 2026-11-30, issue #915). `:443-455` (`test_agent_may_name_a_gateway_model_in_no_tier`) pins that.
- Plan line 66 says the rule is "a known tier picker id" and "a known ccsession tier picker ID". Task 1 (plan line 30) says "the other agent files say `inherit`".
- The test also has an effort rule: an agent naming `claude-gw-glm-5.4` must set an accepted `effort:` (`:92`, `:224-232`).
- Source item 1 says "state only what it enforces". Source item 4 says "make the sentence true".
- The sentence the plan produces is true but incomplete. It still lets a reader conclude that non-tier gateway IDs are rejected, which the test contradicts.

**What changes if corrected:** The Task 4 wording, and the matching Task 1 wording, should say ordinary agents may name a gateway model's picker ID in or out of a tier, and that the allow-listed pins are exact. The criterion "each matching the test file as it is on disk" would then be satisfiable.
**Confidence:** 0.6

### F4: Medium, the coverage matrix excludes the spec's "Commit locally" requirement, and the plan has no commit step
**Evidence:**
- `source.md:24` (Constraints) says "Commit locally on `clayphi/issue-916-docs`. Do not push."
- The spec's "Outside the plan" section (`source.md:26-28`) covers only the rebase, re-running the gates, and the pull request.
- The coverage matrix row INF-013 (`.dev/reflect/pre-docsScope-20261201095932/artifacts/coverage-matrix.md:23`) marks the commit "excluded-by-spec", citing `source.md:24, 26-28`. The section it cites does not exclude the commit.
- The plan (lines 19-81) has no commit task and no staging step. The repo rule that `.dev/tasks/` is always staged has no step either.

**What changes if corrected:** Either add a final commit and staging step, or mark INF-013's commit half as unmapped. The matrix's `unmapped_requirements: []` and `coverage_pct_union: 1.0` would then change.
**Confidence:** 0.6

### F5: Medium, Task 5 states as fact a caller behaviour that the inventory it reads marks UNVERIFIED
**Evidence:**
- Plan line 77 has the note state that a per-call model beats the agent file's `model:` line, "so these two paths do not use `claude-gw-tier1b`".
- `.dev/issues/916/caller-override-inventory-tiers.md:17` says of the calibrator: "The literal Agent-call argument is not written in these files: UNVERIFIED."
- The live passages are the §11.3 selection rule (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:1219-1233`, rule at `:1227`) and the §7.1 rotation (`:631-642`). Neither shows an Agent call passing a `model` argument.
- The inventory also records that `/sc:workflow`'s re-review starts `reflect-reviewer` with no model (`:24`), so tier1b does apply on that path.
- The PR-quotable note would carry an unverified claim without qualification.

**What changes if corrected:** The note should carry the UNVERIFIED qualifier for the literal Agent-call argument. It should also say the `/sc:workflow` path is unaffected.
**Confidence:** 0.55

### F6: Note, cited line numbers and the other plan claims
Task 3's eight line numbers, the Task 1 and Task 4 target paragraphs, the Task 2 test, and the §7.1 and §11.3 line citations all match the live files. The one off item is the brief's remark about line 494 of the developer guide. The plan itself says line 485 (`...Agents.md:485`), an alias note for adversarial agent specs, and that is a different subject, so leaving it alone is right.
**Confidence:** 0.9

## What I checked and found sound

- **Task 3 and the red run in Task 2.**
  - Grep over `src/superclaude/skills/sc-cleanup-audit-protocol` and the `cleanup-audit.md` command finds `Sonnet` on exactly the eight named lines: `SKILL.md:68`, `:95`, `:114`; `templates/final-report.md:77`, `:78`, `:79`; `commands/cleanup-audit.md:46`, `:56`.
  - Task 2's red run would list exactly the three files named, in the order the test builds them (`test_model_alias_policy.py:349-353`), and no other `.md` file in that tree has the word.
  - Task 3's "git diff shows only the lines named" holds, since the replacement edits those lines in place.
  - Task 2 then Task 3 (red then green) is workable.
- **Other copies.** `plugins/superclaude/` has no `Sonnet` hit. No plugin copy carries the tiers paragraph or the developer-guide paragraph. A grep for those two paragraphs found no copy outside `.dev/`, `src/`, `docs/` and the gitignored mirror. The plan's claim that the only other copies are `.claude/` and `.venv/` holds.
- **Tests that read the edited text.** No test under `tests/skills` matches "picker ID" or "name an alias" other than the policy test's docstring and a comment in `test_issue_judge_agents.py`. No test pins the paragraph text.
- **Dependencies.** The caller-override inventory file is present on this branch (`.dev/issues/916/caller-override-inventory-tiers.md`).
- **Not verified.** The `make sync-dev` and `make verify-sync` recipes beyond their names, and the other tests in the policy file passing in the red run. A `rg` spawn error stopped two later greps, so I did not re-read the Makefile recipes.

## Correctness gaps
None raised.

reviewer_model_self_report: claude-gw-tier1b
