# Round 1: advocate for V1 (opus:architect)

Per point: the strongest rival case, then a verdict. Repo lines I re-read on 10 Dec 2026 (HEAD 8ba750f63): `launch-level-guard.sh:504-507,873`, `launch-level-pre-push.sh:8-20,36-55`, `vcs_rules.py:34-36`, `tests/cli/test_install_hooks.py:1151-1152`, `tests/skills/test_git_protocol.py:145-160,305-318`, `scripts/apply_org_rulesets.py:69-77`, the two `.github/rulesets/protect-*.json`, `release-procedure.md:24`, `branch-protection.md:9-17`, `commands/pr-submit.md:51`, `reflect/config.py:44,259`. Hook paths are under `src/superclaude/hooks/scripts/`.

## K-1 / X-001: do the safety hooks read the file?
- Steelman V2: the guard has no repo ("agent_id is never read here and there is no cwd fallback", guard.sh:506-507). The pre-push hook says "git is never called" (pre-push.sh:12-13) and trusts only an owner-checked data file (:36-55). A list read from a worktree file is one the governed agent can lower.
- Steelman V3: keep a typed, append-only floor of every name the repo ever used, tag the lines, test that the file is covered, and bump the hook version so a stale install is refused. A rename costs one forced append; a floor only over-protects.
- **Winner: V3 (V2 nearly the same). Confidence: high.** I concede. My "floor of main, master and the origin/HEAD target, plus the file" cannot be built in the two hooks: pre-push cannot call git, so its floor shrinks to main and master, and `integration` would then rest on an agent-editable file. Today it is a typed ref (pre-push.sh:19, guard.sh:873), so mine is weaker. V3 also found what I missed: `test_install_hooks.py:1151-1152` pins the hook's version line and sha256, so any hook edit must bump both. Cut V3's `vcs.py` file read: `PROTECTED_BRANCHES` (vcs_rules.py:36) plus the origin/HEAD add already cover the daily branch, and a floor with `staging` covers the new one. Smaller is V2 there.

## X-002: no file in a repo
- Steelman V3: a default is a typed name coming back; `reflect/config.py:44` already says the wrong base "would compute the WRONG base". Loud failure is also the least code: the reader has no fallback branch.
- Steelman V2: pr-submit and post-release already work with no file because they read the repo default (`pr-submit.md:51`) and need no role. Keep that, fail loudly for everything else.
- **Winner: V2 and V3 (loud, no default). Confidence: high.** My "every role is the default branch" is extra logic and gives a wrong answer for `release` in a two-branch repo with no file. K-2 stands (a default of "repo default" types no name), but it is not needed once pr-submit and post-release read nothing. Consequence I accept: Coder needs a 3-line file (X-013; V2 and V3 are right). Take V3's call-time rule too: `reflect/config.py:259` uses the constant as a default argument, so a read at import time would break every import.

## X-004 + X-005: ratchet and scan scope
- Steelman V3: a path list lets a listed file gain new typed names unseen; per-file hit counts fail on any increase and on zero hits (stale row).
- Steelman V2: tests that assert this repo's real names fail by themselves on a rename, so scanning `tests/` buys nothing, and the many temp-repo tests would need markers or entries. `plugins/` is held equal to `src/` by byte tests (see A-006).
- **Winner: combination. Confidence: medium.** Keep my pending file with the stale-row check, add V3's hit count per row (an increase fails, zero hits fails), and take V2's scope: no `tests/`, no `plugins/`. That drops my `branch-names-ok:` markers and my slice 5 (23 test files). A ratchet that tracks only paths is the hole V3 found. V2's free-text reasons add nothing a test enforces.

## X-006: workflow and ruleset test, equals or covers
- Steelman V3: a rename cannot be atomic across GitHub and the PR, so old and new names must be able to coexist; covers avoids a two-phase order.
- Steelman V2: the brief says the test fails when they "disagree"; a stale `protect-integration.json` or a leftover trigger is a disagreement.
- **Winner: V1/V2 (equals) for workflows and ruleset files; V3 (covers) for the hook floors only. Confidence: medium.** The check runs inside one commit, and the rename PR edits file, triggers and ruleset together, so atomicity is not needed for it. Only the floors must never shrink (V3 is right there, see K-1). Not settled: V3's point that CI on a not-yet-renamed remote branch needs both names for a while.

## X-007: reference page for docs
- Steelman V3: the brief asks for "one generated reference page"; a reader of docs wants role to name without opening a conf file. `branch-protection.md:9-13` already has a table of rulesets and `refs/heads/...` that slice 1 must edit anyway.
- **Winner: V3. Confidence: medium.** I cut a page the brief asked for. Smallest form: no new page, no generator; one test clause that every role value appears in that existing table. "The conf file is the page" is weak for people who read on GitHub.

## X-010 / S-3: slice split
- Steelman V3: the file alone first (no behaviour change) so pieces 2 and 3 can cite it at once; GitHub-read and safety are separate reviews; safety must land before the first promotion.
- Steelman V2: the brief calls slice 1 one slice of about 20 files, and each PR needs one approving review that the owner cannot give his own PR (`branch-protection.md:16`), so four PRs cost four reviews.
- **Winner: V3's shape with 1b-iii folded into 1b-i. Confidence: medium.** Three PRs, one issue: 1a file, reader, lint (no behaviour change); 1b GitHub-read plus `apply_org_rulesets.py` and `complexity_facts.py`; 1c safety floors, version bump and mirrors. My 1a put protection and the file together; that is worse now that hooks do not read the file. Slices 2 to 4 stay separate issues.

## A-003: staging ruleset is a copy of the others
- Risk (unstated by all three): if staging is force-reset or recreated each cycle, `deletion`, `non_fast_forward` and `pull_request` would block it.
- **Winner: V1/V2/V3 (copy), with the assumption named for pieces 2 and 3. Confidence: medium.** `render_branch` is literally "protect-master.json with the name and the ref changed" (apply_org_rulesets.py:69-77), the two live files differ only in those two lines (I ran `diff`), and `release-procedure.md:24` has every promotion as a PR merged as a merge commit. A force-reset staging would break it; that is for piece 3 to rule out.

## A-006: mirror parity
- Steelman (diff-analysis): no test pins the `vcs_rules.py` and `safety.md` mirrors, so a hand edit could drift.
- **Winner: the premise is wrong, so V1/V2/V3 stand. Confidence: high.** `test_git_protocol.py:305-318` checks the whole `plugins/.../sc-git-protocol` folder byte for byte, and the two hook mirrors are pinned in `test_install_hooks.py`. I did not check the `core/RULES.md` mirror; V2 says that row is generic wording to drop. `test_git_protocol.py:145-160` also ties the `safety.md` list to `PROTECTED_BRANCHES` exactly, so that pair changes together.

## Points I changed my mind on
1. Hooks do not read the file; they keep a typed floor plus a test (K-1).
2. No default when the file is missing; loud failure, and Coder gets a small file (X-002, X-013).
3. Hit counts per row in the ratchet; no scan of `tests/` or `plugins/`; my markers and slice 5 go (X-004, X-005).
4. A role table in `branch-protection.md`, test-checked (X-007).
5. Slice 1 splits into three PRs, file first (S-3).
6. Any hook edit must bump the version line and re-pin the sha (V3's U-2).
Held: equals for workflows and rulesets (X-006); the rename drill test, adapted to the reader and the floor test.
