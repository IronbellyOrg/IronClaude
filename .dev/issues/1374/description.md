# Description given to /sc:issue --create

Feature request: make `/sc:release-prep` nest `/sc:post-release`, so the release's documentation is updated before the release is merged, and drop post-release's need for an existing release tag.

## The problem

`/sc:post-release vX.Y.Z` runs only after the release tag exists and `master` has been merged back. It anchors its scan to the tag. It writes the user docs, the technical docs and the install and deploy scripts (proven by a real end-to-end run), plus a report and manifest in `docs/testing/vX.Y.Z/`, on a branch off `integration` with a docs pull request into `integration` (release page `docs/developer-guide/release-procedure.md` Step 6; `src/superclaude/skills/sc-post-release-protocol/SKILL.md` Wave 0 and Wave 1).

So the docs of release X land on `integration` after the tag and ship with release X+1. The tagged release carries stale docs. Only the changelog and the release notes are written before the merge, by `/sc:release-prep` (`scripts/release_prep.py`, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, merged in pull request 1353). Post-release itself was merged in pull request 1351.

## The owner's words (verbatim)

"does sc:post-release target integration or master? it is named post release but doesnt it update documentation files around the release? if so wouldnt that be done as part of the release before merged to master?" Then: "so this should really be nested as part of the release-prep skill. But i think we would remove the pre-req that it needs a tag. I think we should use sc:issue to file an issue for this, assign me, claim it, then we should brainstorm for this and design, though we want it to be minimal and surgical, its essentially only to have release-prep nest and use post-release to do these updates we need, if that makes sense? we essentially need to see what needs to be removed from release-prep for this to work and determine if anything else should be done or done differently, but it seems to me that release-prep should use post-release"

## What is wanted

1. Release-prep nests post-release for the docs update, so the docs land in the development branch before the release pull request is merged and the tagged release carries current docs.
2. Post-release no longer needs an existing tag. Pick an anchor instead (for example the prep branch head, or the development tip after the version bump) and say what each workstream (user docs, technical docs, install and deploy scripts with the real end-to-end run) can and cannot prove before a tag exists.
3. Find what must be removed or changed in release-prep (the skill, `scripts/release_prep.py` and its `check` legs, the command, the release page prep steps) and which prep steps overlap the docs sync. Decide what else should be done differently.
4. Decide whether `/sc:post-release` stays a standalone command and what, if anything, is still done after the tag.
5. Decide how the docs changes land (the same prep pull request, or a second commit or pull request before the release pull request), and what changes in the release page Steps 2 and 6, in `/sc:release` (issue 1269), in `/sc:release-testing` (issue 1267; its `e2e-install.sh` already does an install proof, so do not duplicate it) and in post-release's own tests and docs.

## Constraints

- Minimal and surgical: release-prep nests and uses post-release. Prep stays a thin command around a read-only script. State what is cut.
- Size limits stay: the post-release skill file at most 127 lines, its command about 100, the prep skill at most 80 lines.
- Nesting rule: skills name other skills only through shared skill parameters with default values, never fixed names, and never describe another skill's internals.
- Reuse existing sc skills and scripts for each role.
- This issue's first run produces the issue, the claim, a brainstorm and a design only. Nothing is built. A real prep run for 6.4.0 happens soon with the current prep and must not be blocked.

## Related Issues and pull requests

- IronbellyOrg/IronClaude#1321 (release-prep, closed)
- IronbellyOrg/IronClaude#1270 (post-release update, closed)
- IronbellyOrg/IronClaude#1269 (`/sc:release`, open)
- IronbellyOrg/IronClaude#1267 (release-testing, open)
- IronbellyOrg/IronClaude#429
