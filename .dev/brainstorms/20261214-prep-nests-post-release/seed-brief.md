---
topic: "release-prep nests post-release, no tag needed @.dev/issues/1374/issue-summary.md"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-14T23:08:00Z
---

# Seed Brief: release-prep-nests-post-release

Dialogue note: no person was available to answer questions in this run (the owner's order says do not stop to ask). The Socratic questions (clarify, then validate batches of the architecture bank) were answered from issue 1374, its summary and the owner's verbatim words. Each answer is an assumption the owner may flip.

## Problem Statement

`/sc:post-release` runs only after the release tag exists and `master` is merged back, so the documentation, user docs, technical docs and install and deploy scripts of release X land on `integration` after the tag and ship with release X+1. The tagged release carries stale docs. The owner wants `/sc:release-prep` to nest `/sc:post-release` so those updates reach `integration` before the release pull request (a merge commit from `integration` to `master`) is merged, and wants post-release to stop requiring an existing tag. The change must be minimal and surgical.

## Known Context

- Post-release anchors its scan to the tag: Wave 0 looks the tag up and stops without one, Wave 1 scans the tagged commit, the additive baseline is the last post-released tag, and the install proof anchors on the tag (issue summary, accuracy check).
- Size: there is NO size limit on skill files, commands or scripts (owner's coordinator correction, 5:50 PM Central; the 127, 100 and 80 line figures in the first brief were only the line counts of another skill used as a shape example). Today the post-release skill is 350 lines, its command 85, the prep skill 61.
- Prep stages exactly five paths, forbids running post-release, and is a thin command around a read-only script `scripts/release_prep.py` with eight checks; its `_dirty` check refuses any other tracked change.
- `docs/testing/release/e2e-install.sh` already does an install proof for a commit or a tag and can use a local archive for an unpublished commit; `/sc:release-testing` owns it.
- `/sc:release` (issue 1269) has no command file yet; the release page (`docs/developer-guide/release-procedure.md`) has prep in Step 2 and the post-release run in Step 6.
- Other sc skills are named only through shared skill parameters with defaults, never fixed names.
- A real prep run for 6.4.0 will happen soon with the current prep: nothing may block it and no skill is edited in this run.

## Constraints

- Minimal and surgical: release-prep nests post-release; state what is cut. This is judged on what the change needs (the smallest change that makes prep nest post-release), never on line counts.
- Prep stays a thin command around a read-only script. No size limits apply (struck by the owner's coordinator correction).
- Nesting rule: parameters with default values, no fixed skill names, no description of another skill's internals.
- Reuse existing skills and scripts for each role; do not duplicate `e2e-install.sh`.
- Every pull request opens directly against `integration` through `/sc:pr-submit --monitor 3`; `CLAUDE.md` is not edited (a patch goes in the task package).
- Nothing is built in this run: issue, claim, brainstorm and design only.

## Success Criteria

- The design says what is removed or changed in prep (skill, script and its check legs, command, release page steps) and which prep steps overlap the docs sync.
- It names the anchor that replaces the tag, and says what each of the three workstreams (A user docs, B technical docs, C install and deploy scripts) can and cannot prove before a tag exists.
- It decides whether `/sc:post-release` stays standalone and what, if anything, still runs after the tag.
- It decides how the docs changes land (same prep pull request, or a second commit or pull request before the release pull request) and what changes in release page Steps 2 and 6, in `/sc:release`, in `/sc:release-testing` and in post-release's own tests and docs.
- Every open question is answered with a recommendation the owner may flip.

## Open Questions

- Which anchor replaces the tag: the prep branch head, the `integration` tip after the version bump, or the merge commit candidate?
- Do the docs land in the same prep pull request or in a second one before the release pull request?
- Does post-release stay a standalone command, and does an after-tag step remain (install proof on the real tagged commit, report)?
- Who owns the install proof before the tag: `/sc:release-testing`'s `e2e-install.sh` or workstream C?
- Which text in the post-release skill must change for the tag-free anchor, and does anything need to move into `refs/` for a reason other than line count?
- Which eight prep checks stay, and does the `_dirty` check need a bounded rule for the nested docs edits?
- What does `/sc:release` (issue 1269) need to change in its handoff, and what does `/sc:release-testing` do differently?

## Enrichment Context

Full verified facts (with `path:line`) are in `enrichment/codebase-context.md` (codebase source, quality tier primary: a read-only agent read the files; no research, `--research none`). The facts that most shape the options:

- Prep (`SKILL.md` 61 lines, script 722 lines) edits and stages exactly five paths and its Will Not Do list bans "any release testing, release or post-release command" and "a file outside the five paths". The script's `_dirty` check (`scripts/release_prep.py:306-318`) calls every other tracked change dirty, so docs written by a nested sync would make the next `propose` refuse. Tests pin the five paths, the 80-line cap, the only-slash-command-in-Waves rule (`tests/skills/test_release_prep_protocol.py:90-95`) and eight legs in fixed order (`tests/release_prep/test_check.py:90-91`).
- Post-release (`SKILL.md` 350 lines; no size limit applies. Two existing tests do assert at most 80 lines for the prep skill and 70 for the prep command; with the size rule struck, the design relaxes or removes those two assertions) uses the tag in Wave 0 (lookup and STOPs, lines 69-72), Wave 1 (ancestry and the integrity warnings, line 89), the additive baseline (line 74, `<prev_tag>..<this_tag>`), the install build "for the tag" (`refs/workstream-playbook.md:93-95`) and the manifest and report fields. Its refs (`workstream-playbook.md` 108, `additive-diff.md` 62, `fan-out-pattern.md` 39) already repeat much of what the skill states, so lines can move out. Tests pin the tag-only STOP wording (`tests/skills/test_post_release_base_branch.py:123-137`) and the exact list of installed files (`tests/unit/test_cli_install.py:217-222`).
- An untagged post-release run already happened once and was later removed from the skill: `docs/testing/master-51f0c9a1/` (manifest `"tag": null`, anchored to a commit, named branch plus short sha).
- `docs/testing/release/e2e-install.sh` already proves a fresh install, an upgrade and update.sh for any commit (an unpushed one takes a `git archive` path) with no tag; `/sc:release-testing` runs it on the staging head after the prep merge and before the tag. Its readiness check refuses a candidate whose `[Unreleased]` holds entries, whose tag exists or whose three version places disagree.
- The release page keeps prep in Step 2 items 1 to 6 and post-release in Step 6; Step 6 is also stale (it says "line 74" where the warning is line 72, and it still lists guides). Issue 1269 (`/sc:release`, no command file yet) also edits Step 6 and the same page test; its result block ends with `next: /sc:post-release vX.Y.Z`.
- No IronClaude skill takes another skill's name through a parameter with a default today; the nearest are the `--handoff none|design` flag of `/sc:brainstorm` and the shared role values passed to release-testing scripts. The earlier release-packaging design (`.dev/designs/20261211-release-packaging/`) kept test, release and post-release as separate commands, reasoned about nesting release-testing, not a docs sync inside prep.
