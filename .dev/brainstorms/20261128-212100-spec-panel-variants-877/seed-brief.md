---
topic: "Re-review and iterate on the five installed-only spec-panel variants @.dev/issues/877/issue-summary.md"
domain: code
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-11-28T21:21:00Z
---

# Seed Brief: spec-panel-variants-877

## Problem Statement

Five variants of the `/sc:spec-panel` command (armb, diffgate, ledger, ponytail, stoprule) were built in the 346 review-loop experiments and are installed on one machine only. The repository keeps archived copies under `.dev/`, but nothing under `src/`, `tests/`, `docs/` or `plugins/`, so they are not distributable and nobody has written down what to do with them. Open issues #733, #734 and #731 depend on the stoprule variant's script-computed verdict, and #549 needs to know which variant contracts to port. The job is a written decision per variant (align with today's `spec-panel`, retire, or iterate with a stated test that beats it), presented to the owner (Clay) before anything is copied or any command is changed.

## Known Context

- The issue's premise "no copy in this repository" is wrong. Archives exist at `.dev/experiments/346-validation/phase5/final-bundle/builds/{diffgate,ledger,ponytail,stoprule}/source/`, the armb control at `.../measurements/diffgate/reviews/instruments/commands/sc/spec-panel-armb.md`, and a mirror under `.dev/research/346-review-loop-experiments/exp346/` (hashes equal for four builds).
- Four of five need more than a command file: skills `sc-diffgate`, `sc-fix-audit`, `sc-review-ledger`, `sc-spec-panel-stoprule-protocol` with scripts of 1,740, 1,131, 2,668 and 2,050 lines, plus the `finding-grader` agent, rubric, canaries, tests and fixtures. armb needs nothing else (one-line difference from the PR 427 text).
- Today's `src/superclaude/commands/spec-panel.md` (488 lines) has `## Review-loop prompts (hard gate)` and `## Unattended mode`; the variants are built on the 472-line PR 427 text and have neither.
- Measured value is weak: the phase-5 final report says "Convergence not proven; no validated winner"; six control measurement files are absent; the research (axis 6.10, row Q-38) leaves keep-versus-archive as UNDECIDABLE-BY-EVIDENCE and says only contracts and invariants, not scripts, transfer.
- The Recipe Ledger hold-out result in `.dev/eval-workspaces/tasklist-review-panel/` is the named yardstick, but issue #890 says its figures are overstated; findings must cite only figures #890 does not touch.
- The variants and the issue's archive folder are not on this machine; claims about the installed files cannot be verified here.

## Constraints

- Owner instruction (Clay, 28 Nov 2026): present findings for his review; copy no variant into the repository and change no command before he approves.
- Decided order: stoprule first (record "keep and commit": source command, protocol skill, `stoprule.py`, rubric, canaries, grader, because #733 and #734 have no other computed verdict source), then ledger, then diffgate, ponytail and armb without waiting for the #549 plan.
- #734 adds an `## Unattended mode` to the stoprule command; retiring stoprule would void #734, and #733's unattended `/sc:implement` gate reads a stoprule report (verdict PASS, sentinel `review=N/3`, confirmed 0, matching plan hash, `stoprule.py check` exit 0).
- #520: spec-panel is a named caller of the shared review panel; a kept variant must not become a second review loop outside the shared finding model.
- #878 adds a front-matter check on command files; whichever of #877 and #878 merges second runs it over the other's command files.
- Repository rules: edit only under `src/superclaude/` then `make sync-dev` and `make verify-sync`; never stage `.claude/`; no hardcoded `src/superclaude/` paths in installed primitives; the stoprule rubric is frozen (copy byte-identical).
- Any "iterate" decision needs a stated test that beats today's `spec-panel` that does not use #890-affected figures.

## Success Criteria

- One written decision per variant: align, retire, or iterate (with the test stated), with what the variant does, how it compares with today's `spec-panel`, and what to keep, merge or drop.
- Stoprule decided first and recorded as "keep and commit" with its file list and reason; ledger second.
- Each decision cites only evidence that is verifiable in the repo and not touched by #890.
- Which variant contracts the #549 plan should port, and which it must not (retired ones).
- A findings document ready for Clay to approve or amend before any file is promoted.

## Open Questions

- Does a promoted stoprule command need today's `## Review-loop prompts (hard gate)` merged in, and who owns that merge relative to #734's `## Unattended mode`?
- Can ledger's sealed-ledger and owner-counting-rule contracts be folded into today's `spec-panel` without a second review loop (#520), or does ledger stay a variant?
- For diffgate, ponytail and armb, is "retire (already archived under `.dev/`)" enough, or does fail-closed parsing and model provenance (the two contracts with incident evidence) justify folding into the core?
- What stated test would show an iterated variant beats today's `spec-panel` without the #890-affected figures?
- Who gets a readable copy of the installed files, given the issue's archive folder is not reachable (the repo archives cover the commands, not the installed state)?

## Enrichment Context

Full artifacts: `enrichment/codebase-context.md` (quality_tier primary) and `enrichment/research-deep.md` (quality_tier primary).

**Codebase.** The repo already has a shared review stack in `src/superclaude/cli/review/` (`panel.py`, `ledger.py` with schema `review-ledger/1`, `findings_v2.py`, `fixcheck.py`, `merge_cmd.py`, `verify_cmd.py`) next to the archived variant ledger (`review_ledger.py`, schema 1, profile `spec-panel`, `CAP_REVIEWS = 3`). Two ledgers with different shapes is the "second review loop outside the shared finding model" risk of #520. `src/` has no variant skill, no `finding-grader` agent and no `spec-panel-*` command; the only `stoprule` trace outside `.dev/` is a synthetic test fixture. The stoprule archive says it has no `## Unattended mode` and is built on the 472-line Arm B text. The diffgate design says the variant installs next to `/sc:spec-panel` and replaces nothing, and names the installer rule (`_has_corresponding_command`) that decided the skill name `sc-diffgate`.

**External research (code-review and reasoning evidence; spec-review evidence is thin).** Strong: self-review without an external signal does not reliably help; multi-agent debate is not better than voting or a single pass at equal budget; LLM judges carry position and verbosity bias, which argues for a computed verdict. Moderate: a verifier pass cuts false positives but costs real findings (one vendor measurement: 83 true findings fell to 52); the one document-feedback study favors a single pass over two debate tools. Anecdotal or no evidence found: sealed ledgers, counting rules, frozen rubrics, "no new confirmed blocking findings" as a stop rule, changed-hunk re-review of prose specs. Fixed caps of 3 to 4 rounds with diminishing returns are the common practice (Self-Refine used at most 4). This supports caps and computed verdicts as design judgment, not as measured wins.
