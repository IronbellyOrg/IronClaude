review: 1 of 3

# Review report: `candidate.md` (TASK-WF-makeTheAliasOnly-20261105-051649)

Candidate sha256: `cfd8f983d22ab8af1638ffb2a464215e56048f753f7902e3066435d8de176ca4`. I confirmed the hash on disk.

Reviewer model: Sonnet 5.5.

Header note: the command text says `review: N of 4`, but your brief asked for `of 3`. I followed the brief.

## What I covered

- I read the whole plan: the constraints, the Task 1 policy-test list and its acceptance criteria, and Tasks 2 to 9.
- I checked its factual claims against the checked-out repo (HEAD `73a6ca6`, a single "snapshot" commit). I looked at:
  - where `claude-gw-tier` appears under `src/superclaude`;
  - which `model:` values appear in agent, skill and command frontmatter;
  - the keys of `tiers` in `ccsession-models.json`;
  - where `claude-(opus|sonnet|haiku|fable)-<digit>` appears in `.py` files;
  - the existence of the helpers and files the tasks name.
- Limitation: this tree does not look like the plan's base commit.
  - `_DEFAULT_MODEL` is already `"opus"`.
  - `docs/reference/model-aliases.md` exists.
  - `retry.md` already uses the new variable names.
  - The cleanup-audit docs no longer contain the word "Haiku".
  - The cited line numbers in `ccsession` and `test_ccsession_tiers.py` no longer match.
- I therefore could not check the "unchanged tree fails exactly seven tests" claim, the line anchors, or the Task 9 red run. I graded only on facts that do not depend on the Task 2 to 7 edits.

## Findings

### F1 (blocking): Task 1's `claude-gw-tier` text test cannot pass on the unchanged tree

- **Grading sentence:**
  - An implementer who follows the stated text builds a test that scans every file under `src/superclaude/{agents,commands,skills,cli,hooks,core}` for `claude-gw-tier`. The only exempt paths are the three issue workers, `sc-issue-protocol/` and `ccsession-tag/`.
  - That test fails, because `src/superclaude/cli/review/data/review-tiers.default.json` (lines 5 to 10) and `cli/review/data/review-panel.live7.json` (line 5) contain `claude-gw-tier1a`, `tier1b`, `tier2`, `tier2b`, `tier3` and `tier4`. They sit under `cli` and are not in `TIER_TEXT_ALLOWED`.
  - It is wrong because Task 1 requires that only seven named tests fail and "the remaining tests pass". Task 2 requires the `claude-gw-tier` text test to pass after only the `commands.py` and D12 edits.
  - No task edits or allow-lists those two JSON files, and the plan defines `TIER_TEXT_ALLOWED` exhaustively.
- Result: the Task 1 acceptance criterion and the Task 2 criterion are both unmeetable as written.
- Fix: add `cli/review/data/` to `TIER_TEXT_ALLOWED` with a reason, or restrict the scan to a stated set of suffixes.

## Follow-up candidates (Medium and minor, not blocking)

- **M1 (Medium):** The Python-constants test depends on an unnamed residual allow-list. These `.py` files hold `claude-<family>-<digit>` text: `cli/sprint/monitor.py`, `summarizer.py`, `aienv.py`, `cli/swarm/models.py`, `cli/reflect/runner.py`, and `ccsession-tag/models.py` (read-only).
  - Whether each is a docstring, comment or real constant is not settled by the plan.
  - Any real constant must be allow-listed with a reason or the test stays red after Task 2. The plan says a dict exists "for any legitimate hit" but gives no rule for a non-legitimate one.
- **N1 (note):** Task 9's anchors (`ccsession` lines 776-785 and 1099-1103, harness lines 330-341 and 359) do not match this checkout. The plan already says "re-verify after #315 merges", so this is only a citation-accuracy note.
- **N2 (note):** The header number conflicts (`of 3` in the brief, `of 4` in the command and loop prompts). The coordinator should reconcile it before a re-review reads this report's header.

## Reviser brief

Blocking ids: F1. Revise only the text F1 names.

- Add no rule, mechanism or section that F1 does not call for.
- Cite F1 on each addition.
- Prefer narrowing to adding.
- Report byte sizes before and after, with bytes added and deleted per finding id.
- End the output with a `fixmap-v1` block that names the changed hunk for F1, or `declined F1` with a reason.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "The text claude-gw-tier appears under src/superclaude/agents, commands, skills, cli, hooks and core only in TIER_TEXT_ALLOWED paths", "anchor2": "the remaining tests pass", "refs": ["Task 1", "Task 2 AC"], "claim": "src/superclaude/cli/review/data/review-tiers.default.json and review-panel.live7.json contain claude-gw-tier ids under cli outside TIER_TEXT_ALLOWED, so the tier-text test fails on the unchanged tree although Task 1 and Task 2 require it to pass."}
{"id": "M1", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "A residual allow-list dict (path to reason) exists for any legitimate hit found when the test first runs.", "refs": ["Task 1"], "claim": "Several other .py modules hold claude-family ids and the plan gives no rule for a hit that is not legitimate."}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the tier-mode block at lines 776-785", "refs": ["Task 9"], "claim": "Cited line numbers do not match this checkout; the plan already marks them re-verify after #315 merges."}
```

verdict: FAIL