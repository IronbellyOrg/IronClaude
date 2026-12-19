# Update rule on the release tag ruleset (issue 702, 2026-11-25)

Repo: IronbellyOrg/IronClaude only. Owner approval (chat, 2026-11-25): "Add an update rule to the tag ruleset".

## Rule name and parameters
- Rule type: `update`. Verified on a throwaway ruleset (`zz-update-rule-probe`, id 28093051, target `tag`, pattern `refs/tags/zz-probe-*`, enforcement `disabled`, created and deleted at once; the rulesets list afterwards shows only the three real ones).
- GitHub accepted `{ "type": "update" }` for a tag ruleset and filled in `parameters: {"update_allows_fetch_and_merge": false}` (that parameter is for branch rulesets and has no effect on tags).
- No creation rule was added, so `git push origin vX.Y.Z` still works.

## Pull request (not merged)
- https://github.com/IronbellyOrg/IronClaude/pull/844 (base `integration`, head `ironbelly/702-tag-update-rule`, commit 206abea1c). Body says Refs #702.
- Changed: `.github/rulesets/protect-release-tags.json` (rules now `deletion`, `non_fast_forward`, `update`), `tests/docs/test_branch_protection_rulesets.py` (tag file must hold exactly those three), and the wording in `docs/developer-guide/branch-protection.md`, `CONTRIBUTING.md`, `docs/developer-guide/release-procedure.md`.
- Checks: `uv run pytest tests/docs` 16 passed, `make lint` passed, format check passed. `/sc:pr-submit --monitor 3`: Augment clean and Codex clean on the first review (no findings, zero fix rounds), all 6 CI checks pass, PR mergeable and not draft.

## Live ruleset change (only ruleset 28081842)
`gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/28081842 --input .github/rulesets/protect-release-tags.json`, then read back:
```json
{"id":28081842,"name":"protect-release-tags","target":"tag","enforcement":"active",
 "include":["refs/tags/v*"],"bypass_actors":[],
 "rules":[{"type":"deletion"},{"type":"non_fast_forward"},{"type":"update","parameters":{"update_allows_fetch_and_merge":false}}]}
```
- Enforcement active, three rules listed, `bypass_actors` empty. `protect-integration` (28081844) and `protect-master` (28081845) were not touched: same rules as before, `updated_at` still 2026-11-25T14:08Z.
- Not tested by me: no tag was created, moved or deleted. The retest below is the owner's.
- Rollback: `gh api -X PUT repos/IronbellyOrg/IronClaude/rulesets/28081842 -f enforcement=disabled`, or restore the old rules with the JSON from commit ecc2e0bb5 / PR 831.

## Retest commands for the owner
Run in a scratch clone under /tmp. Use a name that matches `v*` (the ruleset only covers those) and is clearly throwaway.
```bash
cd "$(mktemp -d /tmp/tag-retest.XXXXXX)" && git clone -q https://github.com/IronbellyOrg/IronClaude.git . && git fetch -q origin integration
T=v0.0.0-zz-update-test
# 1. Create the throwaway tag one commit behind integration (creation must be allowed)
git tag $T origin/integration~1
git push origin refs/tags/$T                       # expect: accepted ([new tag])
# 2. Forward move to the descendant commit: must now be REFUSED
git push --force origin origin/integration:refs/tags/$T   # expect: "push declined due to repository rule violations"
git ls-remote origin refs/tags/$T                  # expect: still integration~1, i.e. $(git rev-parse origin/integration~1)
# 3. Optional: backward move and delete are also refused (already true before the update rule)
```
Cleanup (break glass, because the ruleset also blocks deleting the throwaway tag; do it right away so release tags are unprotected for seconds only; no other `v*` tag is touched):
```bash
R=IronbellyOrg/IronClaude
gh api -X PUT repos/$R/rulesets/28081842 -f enforcement=disabled
git push origin --delete refs/tags/$T
gh api -X PUT repos/$R/rulesets/28081842 -f enforcement=active
gh api repos/$R/rulesets/28081842 --jq '[.enforcement,(.rules|map(.type)|join(","))]|@tsv'   # expect: active  deletion,non_fast_forward,update
git ls-remote origin refs/tags/$T                  # expect: empty
```
Then comment on issue 702 who, when and why (the break-glass record the guide asks for).

## Open
- PR 844 is not merged (owner's call). Until it merges, the JSON on `integration` still lacks `update` while the live ruleset has it; the pinned test on `integration` would then not match the live state only in the file, not in behaviour.
- If step 2 of the retest is accepted instead of refused, stop and report: the live readback above shows the rule is present, so that would mean `update` does not cover this forward move on tags.
