review: 1 of 3

sha256 of candidate: cfd8f983d22ab8af1638ffb2a464215e56048f753f7902e3066435d8de176ca4 (matches the hash in the brief)
Reviewer model: claude-sonnet-5-5
Mode: critique, first review. No baseline or prior report, so `baseline: missing` does not apply.
Header note: the brief says "of 3" and the command text says "of 4". I used the brief's literal first line. The 4-review cap in the command is unchanged.

## What I covered

- All nine tasks and the Goal and Constraints sections of the candidate.
- The plan's baseline claims against the repository: line numbers, grep expectations, which tests read which files, and the Task 8 behaviour claims about `aienv.py`.
- The review-loop prompts file, read first as the hard gate.
- The repository is a single `snapshot` commit that already contains this plan's results. `tests/skills/test_model_alias_policy.py` and `docs/reference/model-aliases.md` exist, `_DEFAULT_MODEL` is `"opus"`, and the underscore ladder names are gone. I therefore could not re-run the "unchanged tree" red run in Task 1. Where I cite the tree below, it is what the snapshot shows about files the plan does not touch.
- I did not run pytest. I did not check the Task 9 spec content, because that file is an output of the plan, not an input.

## Findings

### F1: Task 1's tier-text rule and allow-list cannot pass its own acceptance criteria (blocking)

Grading sentence: an implementer who follows the stated text as written builds a test that scans every file under `src/superclaude/{agents,commands,skills,cli,hooks,core}` for `claude-gw-tier`. It allows only the three issue workers, `sc-issue-protocol/` and `ccsession-tag/`. That test is wrong because two tracked files under `src/superclaude/cli/review/data/` contain the string. Those files are `review-tiers.default.json` (6 hits) and `review-panel.live7.json` (1 hit).

- **Contradiction:** Task 1 acceptance criterion 1 says only seven named tests fail on the unchanged tree and "the remaining tests pass". The tier-text test is not among the seven. Task 2's acceptance criterion also requires the tier-text test to pass.
- **Wrong outcome:** The stated allow-list makes the tier-text test fail on the unchanged tree. That is an eighth failure, so criterion 1 cannot be met. It also fails after Tasks 2 to 7, because none of them edits those JSON files. Task 8's final policy-file run therefore cannot go green.
- **No assumption needed:** The stated scope has no file-type limit. The allow-list is given as the complete list.
- **How the snapshot resolves it:** The snapshot's `TIER_TEXT_ALLOWED` adds `src/superclaude/cli/review/data/`, with a comment that the review panel tier file maps tier aliases by design. The candidate never says this.
- **Constraint check:** The "Edit under src/ only" and "read-only" constraints do not forbid adding that path to the allow-list.

### Medium and minor, listed under follow-up candidates

- **M1 (minor, form):** Several cited line numbers do not match the tree. The D25 row and the `docs/designs/sc-issue-command.md` bullet are cited at about 442 and 237 and sit at 464 and 238-248 in the snapshot. The RUNGS entries are cited at 774-777 and sit near 799. Most are marked "about", and the snapshot may have shifted after edits. Executors should locate by content, not line number.
- **M2 (Medium):** Task 4 says to "search src/superclaude and docs/ for any other text that says audit-scanner runs on Haiku and fix it the same way". Its acceptance criterion greps only `sc-cleanup-audit-protocol` and `cleanup-audit.md`. Nothing checks the open-ended docs sweep, so a missed hit passes every stated check.
- **M3 (Medium):** Task 3 leaves the `docs/designs/sc-issue-command.md` note wording to the implementer apart from the quoted sentence, and its acceptance criteria never check that file. Any other `--models opus,sonnet` occurrences in docs stay unaddressed by design. This is unverified rather than wrong.
- **M4 (minor):** The Task 5 notes say "rung 1 is a non-Claude model", but they name `glm-5.3` only through the workspace defaults. Task 6 must summarize them without claiming `glm-5.3` as a fixed fact. This is consistent with Task 7's direction, so I raise it only as a reminder.

I checked and found no defect in these:

- The retry-ladder narrative matches `retry.md`'s fallback and top-rung rules: an unknown tier gives adviser A the top rung.
- The Task 8 `suggest_alternate_model` and `None` behaviour matches `aienv.py`.
- Tasks 3 and 4 do not collide with any existing test assertion on `--models opus,sonnet` or `Haiku`. I found none in the tests I grepped.
- The `.claude/` and `src/superclaude` constraints are respected.

## Reviser brief

Blocking ids: F1. Repair only F1.

- Revise only text a blocking finding names.
- Add no rule, mechanism or section that a blocking finding does not call for, and cite the finding id on each addition.
- Prefer deleting or narrowing to adding.
- Report the byte size before and after, with bytes added and deleted per finding id.
- End with a `fixmap-v1` block that names, for each applied id, the changed hunk in the reason. Use `rejected` with `declined <id>` and a reason for any id not applied.
- Leave Medium and minor findings alone.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "everything under src/superclaude/skills/sc-issue-protocol/, and src/superclaude/skills/ccsession-tag/ which is read-only here", "anchor2": "The text claude-gw-tier appears under src/superclaude/agents, commands, skills, cli, hooks and core only in TIER_TEXT_ALLOWED paths.", "refs": ["Task 1", "Task 1 AC-1", "Task 2 AC-2"], "claim": "The stated allow-list omits src/superclaude/cli/review/data/, whose two JSON files contain claude-gw-tier, so the tier-text test fails on the unchanged tree and the 'exactly seven fail' and 'tier-text test passes' criteria cannot be met."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "D25 row (about line 442)", "refs": ["Task 3"], "claim": "Cited line numbers differ from the tree, so executors must locate edits by content."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "Then search src/superclaude and docs/ for any other text that says audit-scanner runs on Haiku and fix it the same way.", "refs": ["Task 4"], "claim": "The open-ended docs sweep has no acceptance check, so a missed hit passes every stated criterion."}
```

verdict: FAIL