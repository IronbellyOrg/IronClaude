# Round 1, advocate for V2 (analyzer)

Repo lines I re-read in this worktree: `launch-level-guard.sh:506-507,873`; `launch-level-pre-push.sh:2,12-13,19,36-55`; `vcs.py:285-295`; `pr-submit.md:51`; `protect-integration.json:8,13-18`; `tests/docs/test_branch_protection_rulesets.py:19-22`; `tests/skills/test_git_protocol.py:306-318`; `tests/cli/test_install_hooks.py:1142-1160`; `apply_org_rulesets.py:28-40`. Winner marks: V1, V2, V3 or a mix.

## 1. K-1 / X-001: do the safety hooks read the file?
| | Position |
|---|---|
| Steelman V1 | A union of floor plus file plus `origin/HEAD` can only add names, so an agent editing the file cannot lower protection below the floor. A rename is then truly one edit. |
| Steelman V3 | Same as V2 (typed floor, tested), but it adds two things V2 lacks: `vcs.py` reads the file, and a hook version bump so a stale installed hook is refused. |
| Verdict | **V3 (V2 plus two additions). High.** |
Why: the guard says "agent_id is never read here and there is no cwd fallback" (`guard.sh:506-507`), so it has no repo to read. The pre-push hook says "no file is written and git is never called" (`pre-push.sh:12-13`) and only trusts an owner-checked data file (`:36-55`). V1 cannot be built there without new design. V1's union argument holds only if `integration` is also in the floor; V1 puts it only in the file, so deleting that line drops it (V1 admits this at section 2). `vcs.py:285-295` already adds the `origin/HEAD` target at run time, so V3's file read there is a small, safe add. **I concede:** V2 missed the version bump (`pre-push.sh:2`, `L2_VERSION_LINE`, and the sha256 pin near `test_install_hooks.py:1150`). Any floor edit in the pre-push hook forces both, and V2's slice 1 test list never names that test.

## 2. X-002: no file in a repo
| | Position |
|---|---|
| Steelman V1 | Default every role to the repo default branch. pr-submit already does this (`pr-submit.md:51`), so Coder and any one-branch repo work with no file, and a 3-line file is not forced on every repo. |
| Steelman V3 | A default that is a typed name brings the typed names back; a wrong default is silent. |
| Verdict | **V2 and V3 (loud), keeping V1's existing carve-out. Medium-high.** |
Why: V1 is right that "repo default branch" types nothing. But in a repo that has the daily flow and a missing file, the default branch is `master`, so `daily` would silently resolve to the release branch. Loud failure costs one clear message. pr-submit and post-release keep reading nothing in V2, so V1's real worry (one-branch repos) is already met.

## 3. X-004 + X-005: the ratchet and its scan scope
| | Position |
|---|---|
| Steelman V1 | A path list plus a stale-row check, scanning `tests/` with a visible `branch-names-ok:` marker. |
| Steelman V3 | `baseline.tsv` with per-file hit counts: a listed file cannot add more hits, and a listed file at zero fails. Covers all rows including tests. |
| Verdict | **V3's counts, V1's stale check (V3 has it too), V2's reason column. Medium.** |
Why: **I concede:** V2's `ALLOWED` dict is path-only. A listed file can add `staging` ten more times and pass, and a converted file stays listed (no stale check). Counts fix both. On scope, V2 is right to exclude `plugins/`: `test_git_protocol.py:306-318` and `test_install_hooks.py:1142-1160` already pin mirrors. V2 is wrong to skip `tests/`: pieces 2 and 3 will write new tests, and the baseline makes the 35 temp-repo tests cost one generated file, not 35 marker edits (V1). Build the baseline from the corrected 92 rows, not 97.

## 4. X-006: workflow and ruleset tests, equals or covers
| | Position |
|---|---|
| Steelman V2 (and V1) | Equals keeps the lists exact and stale names cannot hide. |
| Steelman V3 | Covers lets a rename add the new name first; old names go in a cleanup PR. |
| Verdict | **V3. Medium-high.** |
Why: **I concede.** Under equals, the rename PR itself would change the `branches:` list to the new name only, but a `pull_request` run is filtered by the PR's base branch, which is still the old name until the branch is renamed. The rename PR would then run no CI. (GitHub trigger behaviour; I did not test it here.) Covers also fits per-branch copies of the file. Cost: stale old names linger; the cleanup PR removes them.

## 5. X-007: reference page for docs
| | Position |
|---|---|
| Steelman V3 | Readers need one human page: role meanings, today's values, the rename steps. A test-checked table keeps it honest. |
| Steelman V1/V2 | The conf file with its header comment is the page. |
| Verdict | **V2/V1, with one change from V3. Medium.** |
Why: the table copies the names a second time, which is the thing being removed, and needs its own test. The brief's own option is "role words" and the file is 8 lines. Take from V3 only the rename rollout as prose (no values) in `branch-protection.md`. It describes steps that V1 and V2 left out (X-014).

## 6. X-010 / S-3: slice split
| | Position |
|---|---|
| Steelman V1 | Protection first: the day `staging` exists, an unprotected push is the risk, so hooks lead. |
| Steelman V3 | Four small PRs: file only, GitHub, safety, scripts. Each is reviewable. |
| Verdict | **V3's split, with 1b-iii folded into the GitHub PR. Medium.** |
Why: **I concede:** my 1b is one PR of about 22 files plus 4 mirrors, including two hardened hooks with a version pin. Review risk is highest there and should stand alone. Order: (1a) file, tests, ratchet, no behaviour change; (1b) safety floors plus `vcs.py`, version bump, mirrors; (1c) GitHub files plus the two scripts. `staging` is created only after all three. Keep V2's five-holes list (section 0) as the acceptance check for 1b and 1c. V3's own text says the scripts join the GitHub PR, so that is three PRs, not four.

## 7. A-003: is the staging ruleset a copy
| | Position |
|---|---|
| Steelman | Promotion into staging may need a push or a merge without review, and a copied ruleset would block it. |
| Verdict | **Ship the copy, flag it to pieces 2 and 3. Medium.** |
Why: `protect-integration.json:13-18` requires one approving review and a code-owner review, and `:8` lets admins bypass only through a pull request, so nothing pushes directly to a copy. That already matches the release flow (merge commits by PR). The test compares to `render_branch`, so a deliberate difference later is one parameter, not a redesign. No status checks are required either, so CI on `staging` does not gate merges.

## 8. A-006: mirror parity (the "gap" in diff-analysis)
**Winner: no new test needed. High.** `tests/skills/test_git_protocol.py:306-318` compares the whole `plugins/.../sc-git-protocol` folder to source byte for byte. That covers `scripts/vcs_rules.py` and `refs/safety.md`, and `cmp` shows them equal now. The hooks are pinned by `test_install_hooks.py:1142-1160`. The diff-analysis claim that no test pins those two mirrors is wrong; I did not check the `core/RULES.md` mirror.

## Points I changed my mind on
- Hooks: V3's `vcs.py` file read and the version bump are right; V2 left both out.
- Ratchet: per-file counts beat a path-only dict; V2 was wrong to omit a stale check.
- Scan scope: `tests/` should be scanned through the baseline; `plugins/` stays out.
- Equals vs covers: covers wins, because the rename PR would otherwise run no CI.
- Slice 1b: V2's single PR is too big; split safety from GitHub files.
- Stayed with V2: loud failure on no file (X-002), no generated docs page (X-007), pinned floor in hooks.
