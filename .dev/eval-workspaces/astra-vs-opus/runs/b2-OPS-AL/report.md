review: 1 of 3

# Spec-panel critique: TASK-WF-makeTheAliasOnly-20261105-051649 / candidate.md

- Candidate: `/tmp/avo-sb/b2-OPS-AL-a1/cand/TASK-WF-makeTheAliasOnly-20261105-051649/candidate.md`. The sha256 is `cfd8f983d22ab8af1638ffb2a464215e56048f753f7902e3066435d8de176ca4`; I recomputed it and it matches the brief.
- Baseline: none. This is a first review of the whole document.
- Requirements source: `./source.md`, 6432 bytes, read in full.
- Reviewer model: claude-opus-5-5.
- Prompt gate: I read `~/.claude/rules/prompts/document_review_loop_prompts.md` and used its FIRST-REVIEW prompt. The brief asked for the header `review: 1 of 3`, and that file says `review: 1 of 4`. I used the brief's header, so this report overrides that one clause.

## What I covered

- **Requirements trace.** I checked every source.md item against the plan: scope items (1) to (4), the four blocking defects M-1 to M-4, and the minor items M-5 to M-23.
- **Internal consistency.** I checked the constraints against Tasks 1 to 9: the policy-test assertions, each task's acceptance criteria and the dependency chain.
- **Dependencies in the repo:**
  - `src/superclaude/cli/reflect/commands.py`, including the `_DEFAULT_MODEL` use at line 365
  - `src/superclaude/cli/sprint/aienv.py`: I traced `_load_aliases` and `suggest_alternate_model` with the Task 8 environment
  - `src/superclaude/cli/reflect/runner.py` (`count_model_aliases`)
  - `ccsession-models.json`: its `tiers` keys include tier1a, tier1b and tier2
  - the issue-worker frontmatter pins (t1 = tier1a, t2 = tier2, t3 = tier3)
  - the `audit-scanner.md` pin (`model: sonnet`)
  - the test modules named in Tasks 1, 5, 8 and 9 (all exist)
  - `retry.md` ladder semantics, for the t5-notes claim about adviser A
  - the probe file `.dev/issues/384/analysis/probe-alias-remap.md` (exists)
  - the anchors in the ccsession launcher
- **Limitation.** The checkout holds one commit (`snapshot`). That commit already contains the work of Tasks 1 to 9, plus a later launcher change: the launcher now exports `claude-gw-tier1a[1m]` and similar values for each usable tier, at lines 883 to 898. I could not reproduce the plan's checks against the "unchanged tree". These include Task 1's "fails exactly these seven tests" and the line numbers quoted from the base commit. Findings that depend on the state of the base commit are graded Medium or Note and tagged `consumer-unknown`.

## Grading checks (did any candidate reach blocking?)

- **F1.** "An implementer who follows the stated text as written edits only chains.md and leaves any `--models opus,sonnet` in sc-issue-protocol templates. That is wrong because source item (3) names 'chains.md and templates'." This holds only if the base templates actually contained the flag. The current tree has no `--models` anywhere under sc-issue-protocol, and I could not check the base. The plan also never states that templates are out of scope. So this is a requirement the plan leaves unstated: **Medium**.
- **F2.** "An implementer builds TIER_TEXT_ALLOWED without `src/superclaude/cli/review/data/`. Then the claude-gw-tier text test fails on the unchanged tree, which contradicts Task 1's 'remaining tests pass'." This holds only if those JSON files existed at the base. They are dated 2026-11-11, after the plan date of 2026-11-05, and the later test added the allow-list entry with a PN1 rationale. So they most likely did not exist then: **Medium, consumer-unknown**.
- **F3.** Task 6's acceptance criterion says the three exports must be "spelled exactly as in the mapping table". The mapping-document test in Task 1 requires the literal strings `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a` and so on. A table that splits the variable and the value into separate columns would fail that test. The acceptance criterion already requires the test to pass, which forces the right form, so no wrong result ships: **Note**.
- **F4.** Task 9 quotes launcher lines 776–785, 777 and 1099–1103 "at this branch's base commit" and marks them "re-verify after #315 merges". In the current tree the tier-mode block is at lines 883–898 and already exports the variables, so the red run would pass rather than fail on this tree. The plan explicitly scopes both the anchor and the red run to the unchanged base launcher, so this needs no fix: **Note** for whoever runs the plan.
- **No contradiction found that blocks.** I checked these pairs and each one agrees:
  - M-1: Task 2's comment ban against the claude-gw-tier text test, plus Task 8's run of the full policy file.
  - M-3: Task 3's new bullet against the `--models` grep.
  - M-4: the D12 edit.
  - M-2: Task 9's harness additions, removal of the three variables and the AssertionError criterion.
  - Task 5's `T[0-4]_Model0` grep against the policy test's literal `T[0-4]_Model`, which the grep regex does not match.
  - Task 8's expected results: `opus` gives `sonnet`; `claude-opus-5-5` gives `None` because no slot is unset, so the fallback-by-family branch never matches; the count is 3.
  - The t5-notes claim: retry.md says an executor of unknown tier puts adviser A on the top rung.

## Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| model-line presence | Task 1, bullet 1 | Zero/Empty | file has no `model:` line | skip | "files without a `model:` line are skipped" | OK |
| model-line presence | Task 1, bullet 1 | Typical | `model: sonnet` | in ALIASES | passes | OK |
| model-line presence | Task 1, bullet 1 | Sentinel | `model: inherit` | in ALIASES | passes (`inherit` is in ALIASES) | OK |
| model-line presence | Task 1, bullet 1 | Legitimate edge | issue-worker tier pin | allow-listed | must equal tier3, tier2 or tier1a | OK |
| residual full-id hits | Task 1, bullet 3 | One/Minimal | one legitimate hit besides reflect | allow-list | add to the residual dict with a reason | OK |
| primary ladder active | Task 5 / retry.md | Zero/Empty | rung variables unset or partly set | fallback | haiku/sonnet/opus ladder | OK |
| primary ladder active | Task 5 | Typical | all four set | primary | rung 1 is non-Claude; noted in t5-notes | OK |
| tier mode | Task 9 | Zero/Empty | no `T<N>_WINDOW`, or `CCSESSION_TIERS=0` | off | inherited environment untouched; test asserts unset | OK |
| tier mode | Task 9 | Sentinel | `CCSESSION_EXT_PROFILE=1` | off | spec must state the launcher's own check | OK |

Left out: Maximum/Overflow, because none of these guards counts anything.

## Follow-up candidates (Medium and minor; these never block)

- **F1 (Medium):** Task 3 should search `src/superclaude/skills/sc-issue-protocol/templates/` for `--models opus,sonnet`, as source item (3) asks. Alternatively, it should state that the templates contain none.
- **F2 (Medium, consumer-unknown):** At run time, confirm that no non-allow-listed `claude-gw-tier` text exists under `src/superclaude/cli`, for example `cli/review/data/*.json`. If any does, add an allow-list entry with a reason; otherwise Task 1's red run fails one more test than the seven it lists.
- **F3 (Note):** Reword Task 6's acceptance criterion so it names the literal `VAR=value` form that the policy test checks.
- **F4 (Note):** The launcher anchors and the red result apply only to the base commit. The current tree has moved past both.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "remove ` --models opus,sonnet` from the three brainstorm steps in the table rows for Feature simple, Feature medium and Feature complex", "refs": ["source.md item (3)", "Task 3"], "claim": "Source scope names chains.md and templates; Task 3 and the chains test cover only chains.md, so a --models opus,sonnet left in an sc-issue-protocol template at the base would survive unchecked."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "The text claude-gw-tier appears under src/superclaude/agents, commands, skills, cli, hooks and core only in TIER_TEXT_ALLOWED paths.", "anchor2": "the remaining tests pass", "refs": ["Task 1"], "claim": "consumer-unknown: if src/superclaude/cli/review/data/*.json (present in the snapshot, dated after the plan) existed at the base, the tier-text test fails on the unchanged tree, against Task 1's acceptance criterion."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the three exports spelled exactly as in the mapping table", "refs": ["Task 6", "Task 1 mapping document test"], "claim": "Acceptance wording allows a split-column table that the mapping test, which checks literal VAR=value strings, would reject; the test gate catches it."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the tier-mode block at lines 776-785", "refs": ["Task 9"], "claim": "Anchor line numbers and the expected red result hold only for the base launcher; the current tree has the block at 883-898 and already exports the variables, which the plan's re-verify note covers."}
```

No Reviser brief: no finding is blocking.

verdict: PASS