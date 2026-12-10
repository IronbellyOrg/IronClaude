# Round 1, advocate V3 (haiku:backend)

Repo lines I re-read in this worktree (HEAD 8ba750f63): `hooks/scripts/launch-level-guard.sh:506-507,873`, `launch-level-pre-push.sh:1-20,36-55`, `tests/cli/test_install_hooks.py:1138-1163`, `tests/skills/test_git_protocol.py:303-318`, `commands/pr-submit.md:51`, `scripts/apply_org_rulesets.py:35-42,85-93`, `.github/workflows/test.yml:5,7`, `.github/rulesets/protect-integration.json`, `vcs_rules.py:36`, `tests/docs/test_branch_protection_rulesets.py:19-22`.

## 1. K-1 / X-001: do the safety hooks read the file?
- Steelman V1: the brief says shell hooks read it at run time; reading the file and unioning it with a fixed floor and the `origin/HEAD` target can only add protection, and it makes a rename truly one edit.
- Steelman V2: a pinned literal list plus a test, because the pre-push hook is hardened and an agent can edit a file in its own worktree.
- **Winner: V3 (V2 as a near tie). Confidence: high.** The guard has no repo to read: "agent_id is never read here and there is no cwd fallback" (`guard.sh:506-507`). The pre-push hook says "no file is written and git is never called" (`pre-push.sh:12-13`) and trusts only an owner-checked, mode-checked data file (`:36-55`). V1's design needs a new payload field and a new git call in two hardened scripts. The byte-pin test also forces a version bump and sha256 re-pin on any hook edit (`test_install_hooks.py:1155-1156`), which V3 alone planned for (U-2).
- Concede to V2: V3's extra `vcs.py` file read is not needed. The floor already holds every name and a test forces appends, so the read buys nothing in slice 1. Drop it, and drop the `vcs.py` half of test T3.

## 2. X-002: no file in a repo
- Steelman V1: a default of "the repo default branch" types no name (`pr-submit.md:51` already does it), so Coder works with no file and nothing is re-typed.
- Steelman V2: loud failure for every consumer that needs a role; pr-submit and post-release read nothing, so they never hit the gap.
- **Winner: V2 plus V3 (same rule). Confidence: medium.** Loud stop for any step that needs `daily` or `staging`; steps that need no role keep the repo default branch. V1 cannot answer `staging` in a repo with none either; it also stops.
- Concede: V3's "a default brings the typed names back" was wrong for the default branch (K-2). It is true only for a typed default.

## 3. X-004 + X-005: the ratchet and its scan scope
- Steelman V1: a path list with a stale-row check is the simplest thing a reviewer can read, and a `branch-names-ok:` marker keeps temp-repo tests honest.
- Steelman V2: a path-to-reason dict explains each exception; leaving out `tests/` and `plugins/` avoids about 35 meaningless entries.
- **Winner: V3 mechanism, V2 scope. Confidence: medium.** Per-file hit counts catch the case a path list misses: a listed file quietly gaining a new `staging` literal. The zero-hit stale check is shared with V1. But V3's 97 rows are too many. Mirrors are pinned byte for byte (`test_install_hooks.py:1138-1163`; `test_git_protocol.py:303-318` covers `vcs_rules.py` and `safety.md`), so scan `src/` only and skip `plugins/`. Skip `tests/` as V2 does. That is about 50 rows.
- Add V2's reason column (one word) to each baseline row.

## 4. X-006: equals or covers for workflows and rulesets
- Steelman V1/V2: the test compares committed files, and committed files change together in one PR, so "equals the set of role values" is reachable. Equals also catches an old name left behind, which "covers" never will.
- Steelman V3: old and new names may coexist during a rename, so no two-phase order.
- **Winner: V1/V2 (equals). Confidence: medium.** My "cannot be atomic" argument is about live GitHub settings, which no test reads. The committed `test.yml:5,7` and the rulesets move in one PR with the file. Equals gives the sharper "rename is one edit and the test lists the rest." Keep covers only for the hook floors, which must never shrink (`vcs_rules.py:36`, `guard.sh:873`).

## 5. X-007: reference page for docs
- Steelman V3: a role table in `branch-protection.md`, checked by a test, gives a human a place that says what each role means today.
- Steelman V1/V2: the six-line file with its header comment is the page; a table is a second copy plus a test.
- **Winner: V1/V2. Confidence: medium-high.** The brief asks for role words and one reference page, not a second copy of the names. Docs say "the daily branch" and link to the file.
- Concede: drop V3's table test and the table.

## 6. X-010 / S-3: slice split
- Steelman V1: protection first, in one issue with the GitHub-read files, because an unprotected `staging` is the real risk.
- Steelman V2: one slice 1 in two commits, about 25 files; fewer issues and less coordination.
- **Winner: V3 shape, V1 issue count. Confidence: medium.** 1a (file, tests, baseline, no behaviour change) lands alone, so briefs 2 and 3 can cite the file early and V1's first PR is not mixed with hook edits. 1b-i (GitHub: ruleset, three triggers) and 1b-ii (hooks plus mirrors plus the version bump and sha re-pin) review differently. Fold 1b-iii into 1b-i, as V3 already allowed. File one issue, three PRs. `staging` is created only after all three merge.
- Concede: V3's labels (1b-i, 1b-ii, 1b-iii) over-split; say three PRs.

## 7. A-003: is a copy of the daily ruleset right for staging?
- Steelman challenge: if promotion into staging is a direct push or a fast-forward, `non_fast_forward` plus `pull_request` (1 approval, code-owner review, `protect-integration.json`) blocks it, and a bot author may not satisfy the code-owner rule.
- Steelman for the copy: all three variants copy it; the two existing rulesets differ only in name and ref; `render_branch` builds one from a name (`apply_org_rulesets.py:69-77`).
- **Winner: copy. Confidence: medium.** CLAUDE.md says releases are PR merges, so PR rules fit. This is a question for pieces 2 and 3 and goes in the open questions. Note the byte-equal ruleset test freezes staging to the daily shape; if piece 3 wants different rules, that test is edited then.

## 8. A-006: are the plugin mirrors pinned?
- Steelman diff-analysis: no test pins the `vcs_rules.py` or `safety.md` mirrors, so editing `src/` can leave a stale copy.
- **Winner: the diff-analysis gap is wrong. Confidence: high.** `test_plugin_skill_folder_is_byte_identical` compares the whole `sc-git-protocol` folder, `refs/safety.md` and `scripts/vcs_rules.py` included (`test_git_protocol.py:303-318`; `cmp` also says both are identical now). The two hooks are pinned at `test_install_hooks.py:1138-1163`. No new mirror test is needed. Only the `core/RULES.md` mirror is unchecked, and V2 says it is a generic row to drop.

## Points I changed my mind on
1. Hooks: drop the `vcs.py` file read; the floor is enough in slice 1.
2. No file: V3's claim that a default re-types names was wrong for the repo default branch.
3. Workflow and ruleset tests: use "equals", not "covers" (floors keep covers).
4. Docs: no role table in `branch-protection.md`; the file is the page.
5. Ratchet: keep counts, but scan `src/` only (no `plugins/`, no `tests/`).
6. Slices: one issue, three PRs, not four labelled slices.
