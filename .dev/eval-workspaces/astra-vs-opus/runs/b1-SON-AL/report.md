review: 1 of 4

# Spec-panel critique: TASK-WF-makeTheAliasOnly-20261105-051649 (candidate.md)

- Candidate sha256: `cfd8f983d22ab8af1638ffb2a464215e56048f753f7902e3066435d8de176ca4`. I computed it and it matches the brief.
- Baseline: none (first review).
- Reviewer model: claude-sonnet-5-5.
- Header override: the brief asked for `review: 1 of 3`. The command's loop contract fixes the header as `review: N of 4`, and a prior report without that header halts a re-review. I therefore wrote `of 4`. This is the only brief clause I overrode.

## What I covered

- **Plan read in full:** all nine tasks, the constraints and the acceptance criteria. I checked them for internal contradictions, unpassable acceptance criteria and wrong outcomes.
- **Checked against the supplied checkout:** commit `73a6ca6`, a single snapshot dated 2026-12-20.
  - The checkout is later than the candidate's base. It already has `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and launcher exports.
  - I used it only as evidence for facts that do not depend on the base. I could not run the "unchanged tree" red-state claims.
  - Where a claim depends on the base commit, I say so.
- **Files and facts checked:**
  - agent `model:` values
  - the issue-worker pins and the order `tests/skills/test_issue_worker_agents.py` uses
  - which files under `src/superclaude/{agents,commands,skills,cli,hooks,core}` contain `claude-gw-tier`
  - Python string constants matching the full-id pattern
  - the underscore-name grep
  - the `Haiku` strings in cleanup-audit
  - `--models` in sc-issue-protocol
  - `suggest_alternate_model` and `_load_aliases` behaviour in `src/superclaude/cli/sprint/aienv.py`
  - the design-record rationale for the `--models opus,sonnet` pin in `docs/designs/sc-issue-command.md`
- **Not verifiable:**
  - The ccsession and `test_ccsession_tiers.py` line numbers in Task 9 do not match this checkout (tier-mode check at line 883, harness `json.dump` at lines 399-411). The checkout is later than the base and the candidate already says "re-verify after #315 merges", so I did not grade it.
  - The quoted line numbers in `retry.md`, `chains.md`, the D12 page and `test_workflow_archive.py`.

## Findings

### F1 (blocking): the tier-text allow-list makes the test fail on the unchanged tree

- **Grading sentence:** An implementer who follows the stated text as written builds a `claude-gw-tier` text test that scans `src/superclaude/{agents,commands,skills,cli,hooks,core}` with an allow-list of only the three worker files, `sc-issue-protocol/` and `ccsession-tag/`. That test fails on the unchanged tree. Files under `src/superclaude/cli/review/data/` contain the text: `review-tiers.default.json` has `"alias": "claude-gw-tier1a[1m]"`, and `review-panel.live7.json` mentions `claude-gw-tier2b`. No later task edits them or allows them.
- **Acceptance criteria that cannot pass:**
  - Task 1 says the failing set is exactly seven tests and "the remaining tests pass".
  - Task 2 says "the claude-gw-tier text test pass[es]".
  - Task 8's final "full policy file green" check cannot pass either.
- **Evidence:** I found the text in the cli data files in this checkout. The implemented test's `TIER_TEXT_ALLOWED` adds `src/superclaude/cli/review/data/` with a comment citing the review panel contract. The candidate gives a residual allow-list only for the Python-constants test, not for this one.
- **Caveat:** whether those data files exist at the candidate's base is not directly verifiable.
- **Consumer:** the Task 1, 2 and 8 acceptance checks.

## Reviser brief

Blocking finding ids: F1 only.

- Revise only text F1 names: the `TIER_TEXT_ALLOWED` definition in Task 1 and the matching claim in Task 1's acceptance criteria and Task 2's acceptance criteria.
- Add no rule, mechanism or section that no blocking finding calls for.
- Cite the finding id on each added paragraph or table.
- Prefer deleting or narrowing to adding.
- Report the byte size before and after, and the bytes added and deleted per finding id.
- End with a `fixmap-v1` block. For each applied id, name the changed hunk inside the one-sentence reason. For each id you did not apply, write a `rejected` line whose reason starts with `declined <id>`.
- Leave Medium and minor findings alone, and do not award yourself a PASS.

## Follow-up candidates (Medium and minor; they never fail the review)

- **F2 (Medium, MAJOR, not blocking): interim brainstorm regression.**
  - Task 3 removes `--models opus,sonnet` from the brainstorm rows now.
  - The launcher change that remaps `haiku` lands only after the #315 pull request merges.
  - Until then the workspace defaults file exports real ids, so `haiku` resolves to glm-5.3 on this workspace. The design record says `haiku` is "below T2 (B14)" and gives that as the reason for the pin.
  - The plan's Known-consequences list never mentions this interim exposure. Add a sentence there and in the chains bullet, or sequence the removal after the launcher change.
- **F3 (Medium, not blocking): worker-pin pairing is ambiguous.**
  - Task 1 lists the files as t1, t2, t3, then the pins as "tier3, tier2 and tier1a".
  - Read positionally, t1 would pin `claude-gw-tier3`. The agent files and `tests/skills/test_issue_worker_agents.py` have t1 → `claude-gw-tier1a`, t2 → `claude-gw-tier2`, t3 → `claude-gw-tier3`.
  - A positional reading makes a test that must pass on the unchanged tree fail. Say "t1 → tier1a, t2 → tier2, t3 → tier3".
- **F4 (Medium, not blocking): constraint contradiction.**
  - The constraint "Edit under src/ only" contradicts the plan's own edits to `tests/`, `docs/`, `plugins/` and `.dev/`.
  - The intent is clearly "don't edit the `.claude/` copies", but the literal text is inconsistent. Reword it.
- **F5 (minor): malformed regex quoting.** The md-model-flag regex is written as `--models?[ =]+`?claude-…` with a backtick inside a code span. The implementer has to guess it means an optional backtick.
- **F6 (minor): unverifiable line numbers.** The Task 9 line numbers (ccsession 776-785 and 1099-1103, harness 330-341 and 359) do not match this checkout. They are marked "re-verify", so this is only a note.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "src/superclaude/skills/ccsession-tag/ which is read-only here)", "anchor2": "the remaining tests pass", "refs": ["Task 1", "Task 2", "Task 8"], "claim": "TIER_TEXT_ALLOWED omits src/superclaude/cli/review/data/, whose JSON files contain claude-gw-tier, so the tier-text test fails on the unchanged tree and the acceptance criteria that need it green cannot pass."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "remove ` --models opus,sonnet` from the three brainstorm steps", "refs": ["Task 3", "Task 6"], "claim": "Removing the pin before the launcher remaps haiku lets brainstorm proposals run on glm-5.3 in the interim, which the Known consequences section never states."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "must equal claude-gw-tier3, claude-gw-tier2 and claude-gw-tier1a", "refs": ["Task 1"], "claim": "The pin list order differs from the file order t1, t2, t3, so a positional pairing makes t1 expect tier3 and the must-pass test fail."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "Edit under src/ only; the .claude/ copies are gitignored sync output", "refs": ["Constraints"], "claim": "The constraint literally forbids the tests/, docs/, plugins/ and .dev/ edits that the tasks require."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`--models?[ =]+`?claude-(opus|sonnet|haiku|fable)-\\d`", "refs": ["Task 1"], "claim": "A backtick inside the code span leaves the intended regex ambiguous."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the tier-mode block at lines 776-785", "refs": ["Task 9"], "claim": "Line numbers do not match the supplied checkout; they are marked re-verify, so this is a note only."}
```

verdict: FAIL