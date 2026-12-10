---
topic: "Brief 4: updating /sc:post-release for the new branch model (daily, staging, release); shared context in 00-SHARED-CONTEXT.md"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-10T17:20:00Z
---

# Seed Brief: post-release-update

Dialogue mode: non-interactive. The topic names its own briefs and sibling designs, and the run rules forbid questions to the owner, so each Socratic question below was answered from those sources (cited). Domain note: mixed signals (a skill edit, which is `code`, and a scope and boundary decision, which is `process`); `code` wins by the taxonomy's priority order. Facts with file and line citations are in `enrichment/codebase-context.md` (cited as CC). Branch roles: daily (today `integration`, also the GitHub default), staging, release (today `master`).

## Problem Statement

`/sc:post-release` runs after a release is tagged and brings the shipped version's docs and install path current. Three sibling designs change what surrounds it: a new branch model with three long-lived branches; a `release-testing` skill that now owns "what must pass before the tag"; and a `release` skill that tags every promotion into the release branch and hands post-release a tag, a merge commit and a version. Post-release must be made correct for that world with the smallest set of edits to the existing skill (not a rewrite), and every file touched must be listed. Four decisions are open: names, the boundary with release-testing, tagged versus untagged promotions, and the order after release.

## Known Context

- Post-release already types no branch name and already resolves the default branch live (`git ls-remote --symref origin HEAD`); piece 1's HANDOFF says "post-release, which reads nothing" from the identity file (CC section 1, section 2).
- GitHub's default branch today IS the daily branch, so the existing release-integrity check compares the tag with the daily branch; after piece 3's merge-back, the tag is an ancestor of daily (CC section 1).
- Workstreams D and E (hand-test guides) are what piece 2 proposes to take over; v6.0.0 already skipped them by owner decision 6.6; PR 1258 wrote 25 guides and one failed review on a safety finding (CC section 4).
- Workstream C (install run) overlaps piece 2's rows U1 to U3 on an identical tree; C is generic across repos and `carried-forward` already exists as a result value (CC section 2).
- Two tests key on the exact text of two SKILL.md lines (the long "Anchor the scan" paragraph and the "Never stage" guardrail), so editing those lines forces test edits (CC section 3).
- PR 1258 baselined its diff on the last post-released manifest (`v6.0.0`), not the previous tag (`v6.1.0`), because `v6.1.0` was never post-released; the skill text says "previous tag" (CC section 2, section 4).

## Constraints

- Smallest set of edits; do not rewrite; list every file touched (skill, refs, templates, command, tests, docs, routing copies).
- Role words, no typed branch names (the existing test forbids main, master, integration in the anchor paragraph).
- Follow IronClaude skill practice; name what must be registered; no model override on helper agents; read-only on GitHub; no commits; no questions to the owner.
- Piece 1's HANDOFF stays authoritative for names: post-release reads no identity file unless the design shows a need that traces to the brief.
- The skill is installed outside this repo (generic across repos); a change must not hard-wire IronClaude-only facts.
- Piece 3 owns `docs/developer-guide/release-procedure.md` and its test; piece 2 owns the catalogue; post-release gives nothing onward.

## Success Criteria

- Each of the four decisions has one answer with a reason and a reversal line.
- An edit list that names every file, the exact lines or sections touched, which test breaks or needs editing, and what is deliberately NOT touched.
- A "Deliberately left out" list.
- Handoffs match piece 1 (section 4), piece 2 (section 10) and piece 3 (section 18), with any mismatch named.
- Open questions for the owner, each with a recommendation.

## Open Questions

1. Names: is any edit needed for the branch model, or does the existing live default-branch check already hold? What does a failed ancestry check now mean, and should it stop or warn?
2. Boundary: remove workstreams D and E outright, gate them, or keep them? What happens to the two guide templates, the playbook sections, the manifest and report keys, old manifests that carry D and E, and the result header keys?
3. Boundary, workstream C: keep as is, shrink to one new-user scenario using the release-testing record, or something between? Does C read the record at all (needs the tag message and the closed parent issue)?
4. Tagged versus untagged: is a tag now mandatory (STOP), is the confirmed pre-tag route kept, or is it made formal with a commit anchor? What does the skill do when the version looks tagged but the match is a substring (`v1.4.1` against `v1.4.10`)?
5. Order: what does post-release read from `release`, and what does it check? Is "merge-back landed" a stop or a warning? What is the baseline of the additive diff when some tags are never post-released (more tags will exist now)?
6. Registration: which routing rows, user docs, fixtures, tests and plugin copies change; which one is piece 3's.

## Dialogue record (Clarify batch, then Validate batch)

| # | Question | Answer from the sources |
|---|---|---|
| 1 | What is the process today, step by step? | Brief 4 section 1 and `SKILL.md`: tag resolved, scan anchored to the tag, five workstreams A to E, report and manifest in `docs/testing/<version>/`. |
| 2 | What hurts? | Names (default-branch assumption); two test sets (guides D and E versus release-testing); six untagged promotions with one post-release run on an untagged commit; unclear order after release. |
| 3 | Who is affected? | The owner (decides when it runs), the agent that runs it, a reader of the docs PR it opens into the daily branch. |
| 4 | What was tried before? | v6.0.0 skipped D and E by owner decision 6.6; PR 1258 improvised an untagged label and a manifest-based baseline. |
| 5 | Current measure of health? | The report's gap list and C's install result; no test pins the new-model behaviour. |
| 6 | Change scope? | Text in the skill, its refs, templates, command; test pins; routing rows; user docs. No new script. |
| 7 | Owner of the new process? | The owner decides when post-release runs; an agent runs it (shared context rule 6). |
| 8 | Adoption? | One PR into the daily branch, through `/sc:pr-submit --monitor 3`. |
| 9 | Success after one real release? | The post-release run for the first tag of the new model completes with no false integrity finding and no duplicate test set. |
| 10 | Smallest pilot? | The first tag released by piece 3, run read-only to the plan gate. |

## Enrichment Context

Codebase facts: `enrichment/codebase-context.md` (tier `fallback_1`: native Read, Grep and read-only `gh`). Research: none (`--research none`).
