---
topic: "@/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/03-release.md (Brief 3: the release skill, staging to master, tag, merge-back; shared context in 00-SHARED-CONTEXT.md)"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-10T00:20:00+00:00
---

# Seed Brief: release skill (`/sc:release`)

Dialogue mode: non-interactive (no `--interactive`). The brief and the shared context answered the Socratic questions; each answer below is taken from them, not invented.

## Problem Statement

Today a person runs `docs/developer-guide/release-procedure.md` by hand: one release PR from DAILY (`integration`) into RELEASE (`master`), gates G1-G9, tag, merge-back, then `/sc:post-release`. Clay decided on 8-9 Dec that a STAGING branch sits between them, so there are now two promotions and release-testing (brief 2, a separate skill) runs on STAGING. The release skill must cut the release from STAGING into RELEASE, using the existing procedure as its base, refusing to start without a go record, never doing a forbidden git action, and leaving evidence a person can read. It must be small (SKILL.md at most 127 lines, command file about 100 lines, scripts only where a step must be deterministic).

## Known Context

- Roles, not names: DAILY, STAGING, RELEASE. Names come from the identity file (brief 1); no branch names typed in skills.
- Draft handoffs: in = branch roles (brief 1) and the Release Candidate Record (brief 2: commit tested, per-test results, scorecard, go/no-go, fixes made on staging). Out to post-release (brief 4): tag, merge commit, version. Out to DAILY: staging fixes that must flow back.
- The procedure (220 lines) has 6 steps; its pinning test `tests/docs/test_release_procedure.py` (210 lines) pins commands, the fork flag on every `gh` line, banned merge options, contents anchors and the exact H2 heading list.
- Tags are permanent (`v*` ruleset). No candidate tags, no per-release branches, no freeze of DAILY.
- Every pull request into RELEASE or DAILY needs one approving review since 2026-12-08; the author cannot approve; the owner's `--admin` bypass exists in the procedure today but the brief's never-do list bans `--admin`.
- Coder pins one IronClaude commit; a daily monitor opens a bump PR a person merges; a new Coder test template follows STAGING; the main template follows RELEASE.
- Model-setting conflict: the shared rules say "do not set a model on any agent you start"; the adversarial agent-spec format needs a model alias. Resolution: the alias in the agent spec is a label only; every agent is started without a `model` parameter and inherits the session model.

## Constraints

- Read only: post nothing to GitHub, no commit, push, merge, tag or branch change anywhere; files only under this worktree's `.dev/`.
- Smallest design that does the job; every part traces to the brief; end with a "Deliberately left out" list.
- Follow IronClaude skill practice; model on `sc-closeout-protocol` (lean, scripts do writes, fixed result block), `sc-post-release-protocol`/`sc-pr-submit-protocol`/`sc-sweep-protocol` as fits; list what must be registered (command, protocol skill, HOW-WE-WORK, plugin copies, `make sync-dev`, `make verify-sync`, tests).
- Do not re-implement testing (brief 2) or docs and install follow-through (brief 4). No release calendar, approvals workflow or notification system. No old-release maintenance.

## Success Criteria

- The merged requirements answer all nine items of brief section 2: (1) refusal rule and what "exact commit" check is; (2) the steps and a verdict on each of G1-G9 (stays, moves before merge, now covered by release-testing); (3) the never-do list and a named enforcement mechanism; (4) stops and who decides; (5) the evidence record; (6) abort and rollback in each phase; (7) the Coder decision and the bump-rule reconsideration; (8) rehearsal and dry-run; (9) the docs and test changes.
- Each requirement is checkable (a command, a test or a file).
- Ends with the Deliberately-left-out list.

## Open Questions

- Where does release-prep (version in three places, changelog, notes, retire data) land? A change after release-testing's go changes the tested commit and voids the "exact commit" rule. Options: prepared before promotion (in DAILY), a PR into STAGING before go, or after go with a narrow re-check.
- Which of G1-G9 survive? G5 (full suite), G6 (build) and G7 (upgrade path) look like release-testing's work; G2 (CI on the merge commit) and G9 (no open PR) look like they stay.
- Merge-back direction and content: RELEASE into DAILY by merge-commit PR; how staging fixes reach DAILY and whether the release skill or an earlier step does it.
- How is the never-do list enforced: a test pinning the skill text, a guard script that builds the only allowed commands, a hook, or all?
- Should `release` help with the Coder bump PR or only report it? Is the proposed bump rule (CI green on merge commit, tree equals tested tree, record says PASS, a person re-ran the PR's CI) still needed now that STAGING exists?
- Is a dry-run mode cheap enough, and what does the scratch-repo rehearsal need beyond issue 826's?
- Does the pinning test stay as one file, and how does it track the skill?

## Enrichment Context

Two read-only fact gatherers wrote the files below (full facts, file:line cites, UNVERIFIED marks). Tier: `fallback_1` for the codebase source (native Read/Grep by Task agents; the Augment search and `/sc:analyze` were not used). Research was `none` by flag.

- `enrichment/codebase-context.md`
- `enrichment/history-and-coder-facts.md`

Facts that change the design (each checked by an agent against live files on 10 Dec):

1. **Size model.** `sc-closeout-protocol` is 127 lines, 13 files, 2 bash scripts (`settle.sh` 1338 lines), command file 99 lines capped at 100 by its own test. `sc-post-release-protocol` is 354 lines, 0 scripts. `sc-sweep-protocol` is 66 lines. Closeout prints one fixed result block, even after a STOP; scripts do every write as read, write, read back.
2. **Registration** (closeout's commit touched 25 files): command file, protocol skill, one row in `HOW-WE-WORK.md` plus its byte copy in `plugins/superclaude/skills/sc-recommend/refs/`, `WORKER-CONTRACT.md` never-as-worker list plus its test tuple, `docs/user-guide/commands.md`, developer guide mirror, `CHANGELOG.md`, tests (`test_how_we_work_routing_table.py` `_OTHER_COMMANDS`, `test_routing_refresh.py` `_POST_REFRESH_ADDITIONS`, `test_worker_contract.py`). The plugin mirror is optional (sweep and post-release have none). `test_worker_contract.py::test_every_write_verb_hit_is_classified` fails on any skill line naming `git push`, `git merge` or `gh pr merge` unless classified `never-worker` or `read-only`; it does not match `git tag`, `git rebase` or `gh release`.
3. **Enforcement that exists.** No permission deny list and no project hook for merges. `launch-level-guard.sh` governs only sessions a claim script launched, not a person's session, and names none of `--squash`, `--rebase`, `--admin`, `--auto`, tags. Reusable: the banned-option scan in `tests/docs/test_release_procedure.py:156`, the source scan in `tests/skills/test_closeout_protocol.py:1440`, and `origin_ok`/`pr_target_ok` in `src/superclaude/pr_submit/fsm.py:543-650`. The server still allows squash and rebase merges (live rulesets and repo settings, 10 Dec), so only the written rule and `--match-head-commit` stop a squash. v6.1.0 PR 658 was squash-merged by mistake and reverted (PR 662).
4. **`staging` is not wired yet.** No `staging` branch, no ruleset for it. `test.yml` triggers only on `master` and `integration`, so a PR into STAGING or a push to it runs no CI until the trigger list changes (brief 1 or the promotion piece must own this). About ten other files list the branch names (`vcs_rules.py`, `launch-level-guard.sh`, `apply_org_rulesets.py`, `complexity_facts.py`, ...).
5. **Worker contract.** `/sc:release` would join the never-as-worker list and gets no `--unattended` mode (WC-9). A go for "merge release PR", "tag" and "push tag" must name that exact scope (confirmation rules, lines 60-62). A pr-submit "Full Submit" go never covers a merge or a push to a protected branch. Ask form: end the message with a line starting `DECISION NEEDED:`; the coordinator relays it as `[ASK-RELAY]`.
6. **Post-release input** is one existing tag `vX.Y.Z`; it takes no merge commit and re-derives everything from the tag. Its `git tag --list` substring fallback may match `v1.4.1` against `v1.4.10` (UNVERIFIED).
7. **Gate history** (v5.0.0, v6.0.0 records). G4 caught a real defect once, G5 once (accepted and shipped), G7 with G8 once. G2 never failed on a real release and costs 9 to 15 minutes after the merge. G1, G3, G6, G9 never caught anything on record. G3 does not cover root `VERSION`, `package.json` or `plugin.json`. No test compares `pyproject.toml` with `__init__.py`. A fixed test-count baseline failed at 6.0.0; "no new failing id and CI green" was the rule that worked.
8. **Rehearsal repo** `clayphi/ironclaude-release-rehearsal-826` still exists (private, branches `integration` and `master`, merge-commit only). It cannot hold rulesets (HTTP 403 on a free private repo), has only two branches, and its `Tests` workflow triggers on `master` only. Four cycles in 826 covered the happy path, no-run-is-no-go, precondition failure, master moving, and a content-carrying merge-back. A staging rehearsal needs a third branch, a stub go record, and a seeded hotfix-flows-back case. Findings from 826: `gh pr checks` seconds after opening can print `no checks reported`; a new repo may start no first runs; the release-prep PR merge command is still not written down (`release-procedure.md:73`).
9. **Coder** (`IronbellyOrg/Coder`, readable): pin `ARG IRONCLAUDE_GIT_SHA` at `templates/VSCode-AIDev02/image/Dockerfile.coder:289`, now `51f0c9a1...` = IronClaude `master`. The monitor (`.github/workflows/ironclaude-upstream-monitor.yml`) runs daily at 06:00 UTC, types the branch name `master` into a `gh api` call (line 41), opens `auto/ironclaude-bump-<7 hex>`, never merges, and states only "reviewers should require the AIDev02 contract build to pass". A bot-opened PR's first CI attempt is `action_required` with zero jobs until a person re-runs it. PR 601 was merged 2026-12-08 with its contract check still red after two re-runs, 81 minutes after the last red result; the cause is UNVERIFIED. The earlier brainstorm's four-part bump rule (G2 green on merge commit, tested tree equals bumped tree, record says PASS, a person re-ran the CI and it passed) was never written into any IronClaude doc; replayed on PR 601 it would have said hold. Coder has no staging template yet. Coder cannot take rulesets (403).
10. **Live state.** `origin/master` `51f0c9a13`, an ancestor of `origin/integration` `8ba750f63` (so the Step 2 precondition passes); latest tag `v6.1.0`; six promotions since with no tag; PR 1229 and PR 1248 merged with no approving review. PR 1258 (post-release on the untagged master commit) is open.
11. **Docs that name the procedure** and must be re-read with it: `CLAUDE.md:135`, `CONTRIBUTING.md:74`, `docs/developer-guide/documentation-index.md`, `docs/developer-guide/README.md:58`, `docs/developer-guide/git-standards-protocols.md:595`, `branch-protection.md`; `post-release.md:13` and its SKILL line 41 assume "the release gate tags the version". `/sc:release-split` already exists (a different job), so the routing row must say so.
