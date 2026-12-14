---
topic: "Tasklist that fails its second review after a regeneration gets a surgical fix, not another regeneration @.dev/issues/1319/issue-summary.md"
domain: code
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-13T04:50:00+00:00
---

# Seed Brief: regen-surgical-fix

Full dialogue (20 questions, deep): `.dev/brainstorms/20261213-regen-surgical-fix/socratic-dialogue.md`. Source of truth for the requirements: `.dev/issues/1319/issue-summary.md` (REQ-1319001 to REQ-1319010) and the issue body. The owner decisions of 2026-12-12 are settled; this brainstorm explores how to build them and does not reopen them.

## Problem Statement

`/sc:workflow` Wave 4R decides, from finding counts, whether a failed plan review gets `none`, `surgical` or `regenerate` (`remediate.py:71-112`, `refs/remediation.md` sections 1 to 6). Four things must change: (1) a regeneration may only be the result of the FIRST review, and every later review routes to a surgical pass whatever the counts (this retires the cap of three regenerations for more than six blockers); (2) a plan with zero blockers and at least one Medium finding gets one Medium-only surgical pass on a copy, then exactly one final review, outside the cap of 2 fix cycles / 3 reviews; (3) a first review with zero blockers and ten or more Medium findings regenerates; (4) the shared wording "a Medium finding never triggers a fix pass" changes for the workflow plan review only, while `/sc:implement` keeps its own rule.

## Known Context

- `route()` has no notion of which review it is judging. It takes `regenerated_already`, `regenerations` (the counter of regenerations in a row, read from the superseded package's contract), `forced` and `owner_order`. `ROUTES = (none, surgical, regenerate)`; `escalate` is a fourth printed value. More than six blockers regenerate until `REGEN_CAP = 3`.
- Today a surgical re-review that still shows four or more blockers routes to `regenerate`; the new rule must make that `surgical` (or escalate at the fix-cycle cap).
- The reviser (`agents/workflow-reviser.md`) repairs blocking findings only and its plugin mirror is pinned byte for byte (`tests/agents/test_workflow_reviser_readonly.py:52-55`). The Medium pass needs a Medium-only brief without widening the tool allowlist (`Read, Edit, Grep, Glob`).
- Standing rule O8 (`core/WORKER-CONTRACT.md:325`) states the cap of three regenerations and is pinned at `tests/skills/test_worker_contract.py:4593-4599`.
- The canonical S2 bullet of `output-styles/pragmatic.md:319` is copied verbatim into 11 files and pinned by `tests/skills/test_review_severity_rule.py` (`test_c_s1_s3_copied_verbatim`); `tests/skills/test_implement_severity_static.py:509` asserts "never starts a fix pass" inside that S2. Line 323 (the Medium bullet) is a separate sentence, outside S1 to S5.
- Public wording to reconcile (gap G1): `commands/workflow.md:54,102`, `docs/user-guide/commands.md:829`; design doc `docs/designs/surgical-remediation.md:45`; rule doc `docs/developer-guide/review-severity-rule.md:25`.
- Open issue 905 overlaps (opt-in Medium repair); not resolved here.

## Constraints

- Owner decisions are final (issue, "Decisions", 2026-12-12). The Medium pass runs at most once and sits outside the 2-cycle / 3-review cap; a new blocker in the final review goes back through the blocker process within the existing caps; further Medium findings there are reported, not fixed.
- The Medium pass never starts while a blocker is open and never replaces the re-review of the blocker fixes. The blocker process is otherwise unchanged.
- `/sc:implement` severity model and its tests stay unchanged. Surgical repair stays on a copy; the reviser never edits in place and has no Bash.
- `remediate.py` stays standard library only; contract edits stay text edits; any new contract key is additive; `mark` stays the one writer of verdict keys.
- Edit `src/`, never `.claude/` or the installed `~/.claude`; plugin mirrors follow by `make sync-dev` / `make verify-sync`. Never stage `.claude/` or `.dev/issues/`.
- Shared-wording copies: each is changed to match or explicitly left alone with a reason (REQ-1319010); read each before editing.

## Success Criteria

- REQ-1319001 to REQ-1319010 each hold and are named in a test or a stated reason.
- New tests fail on current code and pass on the change: seven blockers after a regeneration route to `surgical`; ten Medium findings after a regeneration route to the Medium pass; zero blockers with three Medium route to the Medium pass; zero and zero route to `none`; a first review with zero blockers and ten Medium regenerates; a Medium pass already used routes to `none`.
- `uv run pytest tests/skills tests/agents -q`, `make lint` and `make verify-sync` pass; combined diff shows the implement severity tests untouched.

## Open Questions

- OQ-A (placement): `code` or `architecture` for persona selection; the work spans script, protocol, agent, contract rule and about 15 wording copies.
- OQ-1 (first review): how `route()` learns it is judging the first review: a `--review-number` input, a boolean, or derivation from `regenerated_already`, `regenerations` and the fix-cycle count. What happens for `--revise <package-dir> --review <REPORT.md>` and for a package whose contract already carries `regenerations` of 3.
- OQ-2 (Medium route): a new route value (`medium`) versus `surgical` plus a scope flag; effect on `ROUTES`, `--forced`, `place` (`remediation_route`), `mark`, `gate`.
- OQ-3 (state): where "Medium pass already used" lives (a CLI flag the coordinator passes, or a contract key written by `mark`/`place`), and how the fix-cycle counter carries across the Medium pass so a blocker in the final review stays inside the existing caps.
- OQ-4 (`REGEN_CAP`, `regenerations`, `owner_order`): remove, keep as a first-review-only guard, or keep for compatibility; what a forced `regenerate` or an `--owner-order` means at a later review.
- OQ-5 (reviser): one agent with a pass-specific brief versus a second agent; how the brief and the agent text keep "blockers and Medium never in the same brief" without widening permissions.
- OQ-6 (wording): reword the canonical S2 and its 11 verbatim copies keeping the substring "never starts a fix pass" (for example an explicit workflow exception clause) versus another structure; which of the listed copies serve a different review loop and stay unchanged with a reason; whether `test_review_severity_rule.py` and its fixtures need edits though the issue's allowed list does not name them.
- OQ-7 (single source): how to keep the script, the ref table, SKILL.md Wave 4R, rule O8 and the docs agreeing, and which pin proves it.
- OQ-8 (follow-up): issue 905 overlap and the gap-G1 public docs are in or out of this change.

## Enrichment Context

Full artifacts: `.dev/brainstorms/20261213-regen-surgical-fix/enrichment/codebase-context.md` (tier primary: augment search plus direct reads) and `.dev/brainstorms/20261213-regen-surgical-fix/enrichment/research-deep.md` (tier primary: Tavily).

- Codebase: `route()` has no review index and `place` hard-codes `remediation_route: surgical`; `mark --route` accepts only `regenerate`; `ROUTES` excludes `escalate`. The canonical S2 bullet is verbatim in 11 files and pinned by `test_review_severity_rule.py` and by a substring check in `test_implement_severity_static.py:509`. CORRECTED in Wave 3 (two variant authors caught it; verified in `src/superclaude/hooks/scripts/pragmatic-subagent.js:7`): the SubagentStart hook injects `~/.claude/output-styles/pragmatic-helper.md`, not `pragmatic.md`, so the reviser does not read S2 at run time through that hook (whether `pragmatic-helper.md` carries any severity wording is checked in the debate). `docs/developer-guide/review-severity-rule.md` section 8 is the written recipe for changing S1-S5.
- Research: targeted correction preserves earlier correct content better than regeneration (arXiv 2507.05598); self-correction without an external signal regresses (ICLR 2024, Huang et al.), so the Medium pass runs once and its final review must be fresh and read-only; the closest published policy (metaswarm issue 54) iterates with a fresh review while major findings were fixed, records minors as follow-ups and keeps a hard cap. Nothing studied regenerate-once-then-surgical or a Medium cleanup pass; the thresholds stay the owner's.
- Degraded: the code search index lagged the working tree (older `route()` signature); working-tree reads win. No `/sc:analyze` call (not required: the augment tier earned `primary`).
