# Design facts for the packaging brainstorm (read 11 Dec 2026)

Source: the four closed designs named by the brief, read in `/home/coder/workspaces/worktrees/IronClaude/` as
`release-testing-skill` (RT), `release-skill` (RL), `release-post-release-update` (PR4). The identity-file design
file (`release-identity-file/.dev/designs/20261210-identity-file/design.md`) is NOT on disk (UNVERIFIED); its
HANDOFF rule is read from RT section 11 and RL section 5. Designs are the closed plan, not proof of built code.
Role words: development (today `integration`), staging, release (today `master`).

## Phases today
- F1 PREP: `docs/developer-guide/release-procedure.md` Steps 1 to 6 by hand, no skill (RL `prep-facts.md`). Steps: choose version (semver table of
  `changelog_maintenance.md`), bump `pyproject.toml` and `src/superclaude/__init__.py`, cut `CHANGELOG.md`, write `docs/releases/vX.Y.Z.md` from a
  351-line template, `scripts/gen_retired_install_data.py --tag ...` then `--check`, open the prep PR with `/sc:pr-submit --monitor 3`. Only the
  generator script exists; nothing else is automated. A real prep PR (6.1.0, PR 657) also touched CLAUDE.md, upgrading.md and a golden json (drift, unpinned).
- F2 TEST: `/sc:release-testing [--commit X]` (issue 1267). RT 0 to 3: 11 files + command, SKILL.md <= 110, command <= 95, 10 script subcommands
  in 3 scripts (~650 lines). Waves 0 Intake, 1 Promote (development to staging via a pull request), 2 File and run (up to 49 row issues), 3 Fix loop
  (<= 2 cycles), 4 Record. State = the open parent issue (holds the commit X); "every step reads first"; resume = run the same command (RT 2).
  Time (RT D5.9, a guess, nothing measured): ~7 h agent work + ~7 h interactive live-session work, up to ~15 h. Live rows run in an interactive
  session, never `claude -p` (RT D5.8, question 13). Owner stops: promotion PR needs approval or the owner's bypass (`WAITING needs_approval`),
  every fix PR likewise, assignee question (D4.6), go/no-go asked in chat before `record.sh post`. Never-as-worker (RT 12 item 4).
  `check` line 4 of `promote.sh` refuses `version_not_ready` unless the three version places agree, `[Unreleased]` is empty, tag absent: that is
  the existing "prep must be merged" gate.
- F3 RELEASE: `/sc:release X.Y.Z [--check]` (issue 1269). RL 1 to 3: 3 files (SKILL.md <= 115, `release.sh` 5 subcommands ~250-310 lines, result
  template), command <= 95. State = `state` prints NO_PR, PR_OPEN, MERGED, TAGGED, DONE from git and GitHub, never a file (RL 7). Reads the
  record only by `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check --staging <s> --repo <R> --head <sha>` (RL 5). Owner stops:
  hand merge of the release PR (normal path, stop REVIEW), the typed go `go release X.Y.Z at <sha8>` (lives in chat, re-asked after a restart),
  hand merge of the merge-back PR (RL 8). Never-as-worker. Prints `next: /sc:post-release vX.Y.Z` (RL 2 wave 6). RL cut 13: "Release-prep inside the
  skill ... Prep is an ordinary PR".
- F4 POST-RELEASE: edit of the existing skill `sc-post-release-protocol` (354 lines), no new command, no new file (PR4 0, issue 1270). Input is the
  tag `vX.Y.Z`; RL 18 HANDOFF block; post-release reads nothing from the identity file and does not call `record.sh check` (PR4 7 rows 1, 9).
- F5 Order the owner gave on 11 Dec: prep, release-testing, release, post-release. Prep ends with `next: /sc:release-testing`; release-testing's
  `check` confirms prep merged (RL `prep-facts.md`, "Order the owner gave").
- F6 Identity file now exists on `origin/integration`: `.github/branch-roles.conf`, read with `git config -f .github/branch-roles.conf --get roles.<role>`
  (read 11 Dec with `git show`). No `staging` branch existed on origin on 11 Dec (`git ls-remote --heads origin staging` printed nothing).
- F7 None of the commands exists yet: `src/superclaude/skills/` on `origin/integration` has no release or release-testing skill (`git ls-tree`, 11 Dec).

## Rules in force
- F8 Size ceilings (shared context 3.1): SKILL.md <= `sc-closeout-protocol` 127 lines, command ~100 lines, scripts only where a step must be
  deterministic; `sc-issue-protocol` (242 lines, 38 files) is the ceiling for the biggest. Measured 11 Dec: closeout SKILL 127, command 99; issue SKILL
  242, command 135; cli-eval SKILL 233, command 110; pr-submit SKILL 377, command 126; post-release SKILL 354, command 85.
- F9 Every PR goes through `/sc:pr-submit --monitor 3`; heads that must not change add `--frozen-head` (issue 1276, unbuilt, RT 19). The prep PR is a normal
  (not frozen) pr-submit PR (prep-facts). Agents never use `--admin` or approve; there is no second approver (RL 8).
- F10 `WORKER-CONTRACT.md` never-as-worker list: `/sc:closeout`, `/sc:issue`, ... ; those commands get no `--unattended` mode. The nested propagation
  rule is written only for `--unattended` runs; a command calling another through the Skill tool in a person-run session is not checked by the guard
  (WORKER-CONTRACT.md, "Nested propagation rule" and the brief guard text, read 11 Dec).
- F11 Registering one new command and skill (RT 12, RL 14): command file, protocol skill, 2 rows of `HOW-WE-WORK.md` plus plugin byte copy, never-as-worker
  list (`WORKER-CONTRACT.md:24`, its developer-guide mirror, `tests/skills/test_worker_contract.py` tuple), `_POST_REFRESH_ADDITIONS`, `_OTHER_COMMANDS`,
  `docs/user-guide/commands.md`, `CHANGELOG.md`, write-verb audit rows, new tests, `make sync-dev` + `make verify-sync`. About 8 file kinds per command.

## Couplings a repackaging would touch
- C1 RL 5 and RL 14 type the installed path `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh` and the test of it.
- C2 RT HANDOFF block (RT 9 end) names `release` as caller and says prep runs on development BEFORE testing (item 5).
- C3 RT 12 and RL 14 each add a routing row, a worker-contract entry, a commands.md section and a CHANGELOG entry; PR4 7.1 lists the merge conflicts
  among them (adjacent HOW-WE-WORK rows, CHANGELOG top).
- C4 GitHub issues 1267 (release-testing), 1269 (release), 1270 (post-release) are open feature issues, one per phase; 1268 is the identity file; 1276 is
  `--frozen-head` (read with `gh issue view`, 11 Dec). No issue for prep was looked up (UNVERIFIED that none exists).
