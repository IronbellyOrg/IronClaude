# Findings for issue 784 (C3): Return contract printed last

Checked on master f2894fc44 (branch ironbelly/Analyze716, clean), 2026-11-24. Method: `/sc:analyze src/superclaude/skills --focus architecture --depth quick` (report: `.dev/issuecleanup/a716/1/analyze/analyze-report.md`), plus reads of issues 784, 716 (body and comments), the open-issue list and the plan files under `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy

Real for a coordinator skill that does not exist yet; the shape to copy is already on master.

- Not built: no coordinator skill and no return contract for it (searched `src/`, `tests/`). The plan has no coordinator return contract either; the 655 analysis row S04-F11 says "none found" and only FR-26 (`spec/SPEC.md:228`, "one JSON contract" for the verbs, NOT BUILT) is near it.
- Existing pattern, both tested: the claim skill prints its contract last, "also after a STOP", as a YAML block with `status: success | stopped | failed` plus claim fields (`src/superclaude/skills/sc-issue-protocol/SKILL.md:105-150`; tests `tests/skills/test_issue_protocol.py:646` and `:664`). The closeout skill prints one result block last, from wave 0, with `status: complete | partial | stopped`, an `escalations` list and the stop code (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:69`, `refs/result.md`, test `tests/skills/test_closeout_protocol.py:3301`, `test_result_template_holds_every_field_and_parses`).
- Existing completion words for the same job: `superclaude issue-pipeline complete --outcome succeeded|failed|blocked|partial` (`src/superclaude/cli/issue_pipeline/complete.py:51`; `src/superclaude/core/WORKER-CONTRACT.md:302`).
- Fields the issue wants (issue, PR, outcome, round, escalations, Run id) depend on items not built: round on C18 (#799, hand-back rounds), Run id on C5 (#786), escalations on C12 and C13. A first version can print them as `null` until those land, as the claim contract does.
- Open design question: the coordinator is a standing session that "never stops watching" (`WORKER-CONTRACT.md` WC-16 at line 288), so "when an issue's workflow ends" has to mean one issue's end, not the session's end. The issue does not say when the block prints for a session that keeps running.

## Value

- What it gives: a machine-readable end state per issue that the person, the sweep and tests can read without scraping prose; it also gives C19 (settle each worker) and C18 (hand-back) a place to report.
- What depends on it: nothing blocks on it directly; #771 (closeout hand-back) and #770 (results come back to the coordinator) would read it if it exists. The umbrella puts it in phase 2, after C19 (`#716` review, item 2 of "How the items relate").
- Without it: the coordinator's finish stays as chat text; `result.md` of a launched agent and the `complete` verb comment remain the only closed-word results.

## Contradictions

- None with a recorded decision found. Checked `DECISIONS.md`, `spec/SPEC.md`, D15 VERDICT.md and `WORKER-CONTRACT.md` for a rule against a skill-level return contract.
- Open conflict the issue itself names: FR-26 fixes one JSON contract for the verbs (`SPEC.md:228`) while the claim and closeout skills print YAML blocks. Which schema C3 uses is not decided anywhere (UNVERIFIED, as the issue says). It must be decided before building, or the coordinator ends with two contract formats.
- Possible overlap with WORKER-CONTRACT's worker `return-contract.yaml` (section 2, WC-4): that file is for a command run as a worker; the coordinator is never a worker. The issue should say its block is not the WC-4 file, to avoid a reader mixing the two.

## Conflicts with other open issues

Checked `gh issue list --state open` (140 open).
- #782 (C1) and #783 (C2): blocked by; the block is printed by a wave of C1 and carries C2's stop code.
- #800 (C19): blocked by / paired. C19 settles each worker; C3 reports what C19 settled. The umbrella lists them in the same cluster.
- #786 (C5, Run id) and #799 (C18, round): C3 prints their values; blocked by them for non-null content.
- #771 (closeout and worktree cleanup in the coordinator's finish): overlap. Its "not done" hand-back result needs the same final report; decide one place.
- #770 (results come back to the coordinator): related, different direction (worker to coordinator).
- #716: parent. No duplicate found.

## Recommended priority

P3. It reports what other unbuilt items settle, sits in the phase 2 cluster, and the schema question is open; nothing is lost while it waits.

## Recommended complexity and size

medium, M. The format and test are a copy, but the schema decision (verbs JSON versus skill YAML), the print-when rule for a standing session and the early-stop path need design.

## Suggested action

keep open with changes: (1) decide and write in the issue whether the block is YAML like the claim and closeout skills or the FR-26 JSON; (2) state when it prints for a standing coordinator (per issue ending, plus after any STOP); (3) reuse the `succeeded|failed|blocked|partial` words of `issue-pipeline complete` for `outcome`; (4) allow `null` for round, Run id and escalations until C18, C5 and C12 exist; (5) keep it behind C1, C2 and C19.
