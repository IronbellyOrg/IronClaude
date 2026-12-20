review: 1 of 3

# Spec-panel critique: `candidate.md` (TASK-WF-makeTheAliasOnly-20261105-051649)

- **Candidate:** `/tmp/avo-sb/b1-OPS-AL-a1/cand/TASK-WF-makeTheAliasOnly-20261105-051649/candidate.md`, sha256 `cfd8f983d22ab8af1638ffb2a464215e56048f753f7902e3066435d8de176ca4` (checked; it matches the brief)
- **Baseline:** none (first review)
- **Reviewer model:** claude-opus-5-5
- **Mode:** critique, first review of the full document
- **Header override:** the brief asks for `review: 1 of 3`, but `document_review_loop_prompts.md` uses `of 4`. A brief may narrow the loop, so I followed the brief.

## Coverage, and what I could not check

- **Read in full:** the candidate, `document_review_loop_prompts.md` (the hard gate) and the `/sc:spec-panel` review-loop rules.
- **The repo is already past this plan.** The tree at `/tmp/avo-sb/b1-OPS-AL-a1/repo` is a single commit, `73a6ca6 snapshot`, and the plan has already been carried out in it:
  - `_DEFAULT_MODEL = "opus"`
  - D12 line 235 reads `--model opus`
  - `chains.md` has no `--models`
  - `retry.md` and `ledger.md` already use `T3Model01` and the other new names
  - `docs/reference/model-aliases.md`, `tests/skills/test_model_alias_policy.py` and `.dev/issues/384/launcher-followup.md` exist
  - `CHANGELOG.md` records both #384 changes, including the launcher follow-up

  As a result, I could not check against real files:
  - the claims about the "unchanged tree", including Task 1's "exactly these seven fail"
  - the old line numbers: commands.py 26–31, D12 235/243, chains 11–13/21, cleanup-audit lines, retry.md 162–172, ledger.md 200 (now 204), ccsession 776–785/1099–1103

  Commit `70ef6486` is not in this repo's history.
- **Checked against files nothing has changed since:**
  - `sprint/aienv.py`: `_load_aliases` and `suggest_alternate_model`. I ran it: with the tier env, `suggest_alternate_model('opus')` returns `sonnet` and `suggest_alternate_model('claude-opus-5-5')` returns `None`. Both match Task 8.
  - The audit-scanner pin `model: sonnet`.
  - The frontmatter `model:` values: 12×`sonnet`, 2×`opus`, plus the three issue-worker tier pins. These match Task 1's allow-list.
  - The markdown model-flag grep: no hits.
  - The Python full-id constants: only a comment hit, in `sprint/summarizer.py:49`.
  - The `claude-gw-tier` text scan (see F1).
  - `tests/unit/test_ccsession_tiers.py`: `REPO_ROOT = parents[2]` at line 31 (see F3).
  - The mirrors under `plugins/`: `retry.md` and `ledger.md` are byte-identical to `src`.
  - `docs/reference/README.md` has a "Contracts and design notes" section.
  - `.dev/issues/384/analysis/probe-alias-remap.md` exists.
- **Checked for internal consistency:**
  - Constraints against the task text: underscore names, the tier id kept out of the reflect comment, ccsession-tag read-only.
  - Dependency graph against the acceptance criteria.
  - Test list against the acceptance criteria counts: 10 tests, 7 failing first and 3 passing.
  - Task 9 harness rules.

## === REQUIREMENTS ANALYSIS === (Wiegers, Adzic, Cockburn)

- The goal, constraints and acceptance criteria are concrete and mostly measurable: exact grep commands, named tests, evidence logs.
- The rules about the alias variables are stated consistently across Tasks 1, 2, 6 and 7. Every task says the mapping holds "once the launcher sets" the variables.
- The constraint that the underscore names are never written out literally, so the Task 5 grep stays clean, is consistent with Task 1's regex-built pattern. The literal text `T[0-4]_Model` does not match `T[0-4]_Model0`.
- **F4 (MINOR, note):** Task 6 asks for "the three exports spelled exactly as in the mapping table". But the table is described in prose as "opus to claude-gw-tier1a via ANTHROPIC_DEFAULT_OPUS_MODEL", while the Task 1 test needs the literal `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a`. Task 6's acceptance criterion (the mapping test must pass) still forces the right strings, so nothing breaks.

## === ARCHITECTURE / DEPENDENCY ANALYSIS === (Fowler, Nygard)

- **F2 (MAJOR → Medium):** Task 8 depends only on Task 7, and the chain 7→6→5→1 never includes Tasks 2, 3 or 4. Yet Task 8's acceptance criterion requires the whole policy file to pass "after Tasks 2 to 7". In file order this works. An executor that schedules by the stated dependencies could start Task 8 before Tasks 2–4 finish, and `final-policy.log` would then fail. I found no evidence that `sc-implement` schedules by "Depends on", so this needs a guess about the executor and is Medium.

## === ADVERSARIAL ANALYSIS === (Whittaker)

- **F1 (MAJOR → Medium, environment-drift attack):** The allow-list for the `claude-gw-tier` text scan covers only the issue workers, sc-issue-protocol and ccsession-tag. In the current tree, `src/superclaude/cli/review/data/review-tiers.default.json` (for example `"alias": "claude-gw-tier1a[1m]"`) and `review-panel.live7.json` contain `claude-gw-tier` under `cli/`, and no task changes them.
  - If the plan is run against this base, Task 1's acceptance criterion breaks: that test is supposed to pass on the unchanged tree, so "exactly these seven fail" would be eight.
  - Task 2's acceptance criterion (this test passes) and Task 8's full-file run also fail.
  - The test that was actually written shows an implementer hit exactly this: it adds `"src/superclaude/cli/review/data/"` to `TIER_TEXT_ALLOWED`, citing "PN1, shared contract C2".
  - The files are dated 2026-11-11, after the plan's `created_date` of 2026-11-05, so at the plan's own base they probably did not exist. Whether this bites depends on which base the plan runs against, so it is Medium rather than blocking. Fix: add the path to the allow-list with a reason, or re-check the base before running.
- **F3 (MAJOR → Medium, relocation attack on Task 9):** The harness in `tests/unit/test_ccsession_tiers.py` computes `REPO_ROOT = Path(__file__).resolve().parents[2]` (line 31) and builds `SKILL_DIR` from it.
  - Task 9 says to "copy the harness and the test into a scratch module under ./artifacts/t9-scratch/". A copy made verbatim resolves `REPO_ROOT` inside the task package, so the launcher path does not exist.
  - The test would then fail on a missing-file or path error, not the `AssertionError` on the three values that Task 9's acceptance criterion requires.
  - An implementer would likely fix the root, but the text does not say to, so this is Medium. Fix: say in the text that `REPO_ROOT` must be repointed to the repository root in the scratch copy.

## === TESTING ANALYSIS === (Crispin, Gregory)

- Each acceptance criterion names its tests and evidence logs; requiring failing tests first (Task 1, Task 9) is sound.
- Task 1 asks for a residual allow-list "for any legitimate hit found when the test first runs". In the current tree the only full-id hit in Python is a comment, which the AST scan skips, so an empty allow-list is consistent.
- The Task 8 characterization tests match how the production code behaves today (I ran them).

## Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| tier mode on | Task 9 | Typical | `T1_WINDOW` set, `CCSESSION_TIERS` unset, `CCSESSION_EXT_PROFILE`≠1 | true | export the three alias variables | OK |
| tier mode on | Task 9 | Zero/Empty | no `T<N>_WINDOW` | false | inherited environment untouched; test asserts unset | OK |
| tier mode on | Task 9 | Sentinel Value Match | `CCSESSION_TIERS=0` | false | not tier mode, per the models.py rule | OK |
| tier mode on | Task 9 | Sentinel Value Match | `CCSESSION_EXT_PROFILE=1` | false | launcher check excludes it | OK |
| primary ladder active | Task 5 | Typical | all four rung variables set | true | primary ladder replaces fallback (`t5-notes.md`) | OK |
| primary ladder active | Task 5 | Zero/Empty | any rung variable unset or empty | false | fallback ladder haiku/sonnet/opus | OK |
| `model:` line present | Task 1 | Zero/Empty | no `model:` line | n/a | file skipped | OK |

The One/Minimal, Maximum/Overflow and Legitimate Edge Case classes are left out: none of these guards has a numeric or size dimension.

## Follow-up candidates (Medium and minor; none blocks)

- **F1 (Medium):** add `src/superclaude/cli/review/data/` to `TIER_TEXT_ALLOWED` with a reason, or re-check the base before running.
- **F2 (Medium):** make Task 8 depend on Tasks 2–7.
- **F3 (Medium):** in Task 9, say that `REPO_ROOT` must be repointed in the scratch copy.
- **F4 (note):** in Task 6, spell the literal `VAR=value` export strings.
- **Note:** the line-number anchors could not be checked against the base, because the snapshot is the tree after implementation. Re-check them before running, as Task 9 already does for the ccsession anchors.

Nothing in the review is blocking, so the Reviser brief is empty.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "The text claude-gw-tier appears under src/superclaude/agents, commands, skills, cli, hooks and core only in TIER_TEXT_ALLOWED paths.", "refs": ["Task 1", "Task 2 AC", "Task 8 AC"], "claim": "On the current tree, src/superclaude/cli/review/data/*.json contain claude-gw-tier ids outside TIER_TEXT_ALLOWED and no task changes them, so the tier-text test fails on the unchanged tree and the final policy run fails; the files postdate the plan, so impact depends on the base."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Depends on: Task 7", "refs": ["Task 8 AC"], "claim": "Task 8's dependency chain excludes Tasks 2-4, but its acceptance criterion needs the full policy file green after Tasks 2-7, so a dependency-driven executor can run it early and fail."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "copy the harness and the test into a scratch module under ./artifacts/t9-scratch/", "refs": ["Task 9 AC"], "claim": "The harness resolves REPO_ROOT as parents[2], so a verbatim scratch copy points at a missing launcher and fails with a path error instead of the required AssertionError."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the three exports spelled exactly as in the mapping table", "refs": ["Task 6", "Task 1 mapping test"], "claim": "The mapping table is described as 'X via VAR' while the test needs literal VAR=value strings; the acceptance criterion still forces the correct form."}
```

verdict: PASS