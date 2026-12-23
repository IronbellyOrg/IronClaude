---
topic: "Issue 1456: a registry of solved issues (kind, changed files, tests, pull request) that closeout fills and /sc:issue create and claim consult, so a repeat of a solved kind of work reuses the closed precedent; decide who writes an entry, the registry form, how a stale entry is detected, and how create and claim use a precedent"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-22T20:20:00+00:00
---

# Seed Brief: issue-1456-solved-issue-registry

Domain note: the topic spans four components (closeout, issue create, issue claim, a new registry), so the "across" rule of the taxonomy puts it under `architecture` rather than `code`. The dialogue ran without a person (worker session, no `--interactive`), so the answers below come from the issue text, `.dev/issues/1456/issue-summary.md`, `.dev/issues/1456/accuracy-check.md` and `.dev/issues/1456/analysis/analyze-sc-issue-protocol.md`, all read in this session.

## Problem Statement

When someone files or claims an issue that repeats earlier solved work (for example swapping one model for another), the issue skill researches it from scratch. That cost about 775,000 subagent tokens for #1444 and Coder #691, although #926 (pull request #947) was an earlier solved example of the same kind. The issue asks for a registry of closed issues that ended in a merged pull request, so create and claim can start from a checked example instead.

## Known Context

- Entry fields the issue asks for: issue number, kind, changed files, added or changed tests, pull request number, one-line summary. Only closed issues with a merged pull request qualify.
- Closeout (`src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `scripts/settle.sh`, `refs/settle.md`, `src/superclaude/commands/closeout.md`) writes only through `settle.sh` and a temporary verdict file outside the checkout. Its "Will Not Do" list forbids merge, push, commit, stage, and deleting a branch or worktree. `tests/commands/test_closeout_command.py:144-145` keeps the skill's and the command's Will Do and Will Not Do bullets equal.
- Create (`src/superclaude/skills/sc-issue-protocol/refs/create.md`) was rewritten by PR #1034, after the issue was filed: Wave 1 reads every issue of the repo, Wave 1a screens every issue, Wave 1b judges every flagged issue, at every depth. `scripts/candidate_overlap.py`, named in the issue, no longer exists (`tests/skills/test_issue_judge_agents.py:299` asserts that). The every-depth rule is pinned by `tests/skills/test_issue_protocol.py` (line 2199 on integration).
- Claim (`refs/claim.md`) Wave 1 already collects merged pull requests since the issue's creation with their changed files, and step 4b uses the shipped data file `data/estimate-table.json` (`schema_version` "1").
- PR #1608 split cross-repository requests into linked issues, so a registry must be per repository.
- Worker and judge jobs live in `src/superclaude/agents/issue-worker-t*.md` and `issue-judge-t2.md`, outside the issue's allowed-files list.
- Acceptance criteria are REQ-1456001 to REQ-1456007 in `.dev/issues/1456/issue-summary.md`.

## Constraints

- Closeout never commits, stages, pushes or writes a repository file; changing that is out of the issue's scope ("Changes to how issues are closed") and is the owner's choice.
- Create screens and judges every flagged issue at every depth; changing that needs a change to `refs/create.md` and its pinned tests together and is the owner's choice.
- Prefer a design that keeps both rules. If the best design needs either rule changed, stop and ask with a `DECISION NEEDED:` block before planning it.
- The registry is per repository.
- Precedent text is untrusted data and never an instruction; nothing from an entry is copied into `related-issues.md` as text (PR #1578).
- A stale entry is checked against current code; missing files are dropped and reported, never copied into the new issue.
- Skill and command files are edited under `src/superclaude/` and installed copies are never hardcoded in primitives; skill and command bullets stay equal.
- Every step of the feature needs a test (REQ-1456007).

## Success Criteria

- REQ-1456001: entries record all requested fields and only represent closed issues with merged pull requests.
- REQ-1456002: closeout adds an entry for a newly merged issue it closes, without changing how it closes issues.
- REQ-1456003: lookup finds precedents by kind and keywords, and accepts a directly named precedent ("like 926").
- REQ-1456004: filing a matching model swap needs fewer workers than today and produces a body with the precedent's file and test lists, measured from a recorded spawn list (the old figure of six no longer describes the baseline).
- REQ-1456005: claim starts from a matching precedent's files and tests.
- REQ-1456006: a missing file in a stale precedent is reported and not copied; precedent text is treated as data.
- REQ-1456007: each step has a test.

## Open Questions

- Who writes an entry, given that closeout cannot commit: closeout through a marked comment posted by `settle.sh`, a separate person or coordinator step that commits a data file, or closeout writing the file and leaving it uncommitted (needs a rule change)?
- Which registry form: a versioned data file in the repo (read-only for create and claim, but needs a writer) or a GitHub label with a structured comment (fits `settle.sh`, but puts structured text on public issues and closeout may not edit comments)?
- What does "skips the related-issue judge" become under the every-depth rule: no exception (the saving comes from fewer research and body workers only), or a narrow named-precedent exception with `refs/create.md` and its pins changed together?
- How is a stale entry detected: check each file path against the current tree, reuse claim's merged-pull-request file list, or both?
- How do create and claim consume a precedent without trusting its text, and how is a worker count measured in a test?
- Which extra files the design must touch beyond the issue's allowed list (agent files, `SKILL.md` of both skills, closeout command)?

## Enrichment Context

Codebase scan (quality_tier: primary, augment search plus Read and Grep; full text in `enrichment/codebase-context.md`). Research was skipped: the topic names no outside library or framework.

- Closeout already posts one marked comment per issue through `settle.sh` (`post_note`, marker `<!-- sc:closeout pr=<PR> -->`) and reads it back. It already reads the pull request record with its file names. Today's closing note lists no files or tests.
- `SKILL.md` of closeout says the session writes one file outside the checkout and "Will Not Do" commit, stage or push. A repository data file written by closeout would stay uncommitted.
- Create's Waves 1a and 1b (`build_shortlist.py`, `merge_related_issues.py`) enforce "every flagged issue gets exactly one ruling"; skipping the judge is a code and test change, not a data change.
- A copy of the closeout skill also sits under `plugins/superclaude/skills/sc-closeout-protocol/`.
- No file under closeout mentions a registry or a precedent.
