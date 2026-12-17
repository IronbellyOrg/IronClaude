# Ledger WE4 (v6.4.0, tag f06c16c61): new sysop guides E15, E16, E17

Status: DONE (writer WE4, 2026-12-15). Only the three assigned files were written; no git add/commit/stash/push; no `make`.

## Files changed (all new)
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/sysop/E15-release-prep.md : /sc:release-prep and scripts/release_prep.py propose|check. Part A 8 steps run, Part B 6 steps UNVERIFIED.
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/sysop/E16-release-testing.md : /sc:release-testing, promote.sh, file-tests.sh, record.sh, the 31-row catalogue. Part A 6 steps run (step 5 partly FROM CODE), Part B 8 steps UNVERIFIED.
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/sysop/E17-release.md : /sc:release and release.sh state|open|before|merge|tag, the 8 stop codes, the one go, hand merge. Part A 5 steps run, Part B 7 steps UNVERIFIED.

## Method and evidence
- Sources read live at the tag (tree == tag): commands release-prep/release-testing/release, three SKILL.md, refs/promote.md, refs/run.md, the three scripts (headers and arg parsers), release.sh (whole flow), scripts/release_prep.py (whole), WORKER-CONTRACT.md:14-26, catalogue rows G06:234-256, G01:176-192.
- Every run used `env -i HOME=/tmp/pr-640/work/WE4/home PATH=...` in a throwaway clone (/tmp/pr-640/work/WE4/clone; origin set to the fork URL only after the local-path cases) or an empty `git init` repo. Real ~/.claude never touched. gh in the throwaway HOME is not logged in. Only network use: `git fetch` / `ls-remote` on the public fork into the throwaway clone. The real worktree's tag count was unchanged (9 before and after).
- Not run, by rule: any step that opens a PR, merges, tags, pushes, files issues or posts comments; no Claude session, Orca or logged-in gh.
- Raw outputs: /tmp/pr-640/work/WE4/e15-a.txt, e15-b.txt, e15-c.raw (gh-missing traceback), e15-d.txt (check legs), e16-a.txt (argument and refusal table), e17-a.txt, e17-b.txt. After writing, the guide commands were re-run as written (E15 setup and steps 3-5, 8; E16 steps 1, 3, 6; E17 steps 1-5): output matched.
- Measured facts used: 31 catalogue rows, safety rows C1 U1 U2 U3 A1-A6; scripts mode 100755; fork heads (ls-remote) = integration, master only (no staging); fork tags v5.0.0 v6.0.0 v6.1.0 v6.4.0; `release.sh state 6.4.0` = TAGGED tag_commit=f06c16c6 (tag not in origin/integration); `release.sh state 6.5.0` unauthenticated = `CHECK state fail why=gh_failed`.

## Scan rows applied (S5 section d, E15, E16, E17 specs)
- E15 spec steps 1-3 (roles, --help, usage errors): applied and extended (propose/check help, usage rows, refusal tokens no_role/origin/bad_version/gh_failed, nine-leg output on the tag tree, no-gh traceback). Steps 4-7 (live): applied as UNVERIFIED Part B. Exit codes and stops (E-NO-SCRIPT, E-NO-ORIGIN, E-GH-AUTH, E-CHECK) confirmed from release_prep.py:14-19 and SKILL.md:21-41.
- E16 spec steps 1-5 (usage lines, `--commit zz`, skill folder, 31 rows): applied and extended (full argument table, no_origin and gh_failed refusals, six refusals in order, safety rows, executable bits). Steps 6-9 (live): UNVERIFIED Part B with the line vocabulary from SKILL.md and script headers.
- E17 spec steps 1-3 (usage line exit 2, leading v, file checks): applied and extended (12 usage forms, origin gate, state against the live fork). Steps 4-9 (live): UNVERIFIED Part B (usage stops, --check, stop codes with every why token from release.sh, the go phrase, never list).

## Scan rows declined / corrected (with evidence)
- "eight vs nine legs": CONFIRMED (release-prep.md:14 says eight; release_prep.py:3-4,824-834 nine). Kept as a gap, not "fixed".
- Spec says `propose` runs `git fetch origin` as the one write: the call is `git fetch origin --tags --quiet` (release_prep.py:249), which also writes local tags; guide steps 5-8 use a throwaway clone for that reason.
- Spec's "sandbox fork" idea: right for E15 and E16 (origin-generic), WRONG for E17 because release.sh hardcodes IronbellyOrg/IronClaude (release.sh:22-24, origin_ok :105-135; verified: another GitHub owner stops `fetch_url_not_fork`). E17 says so and names the real fork as the only live target (read-only forms).
- Spec did not note that `merge`/`tag` without --go/--title print `CHECK origin pass` before the usage line: added from the run.
- Plan seed "record.sh:248 copies old cap sentence ('2 fix cycles') while rule says 3": CONFIRMED against src/superclaude/output-styles/pragmatic.md:320 ("at most 3 fix cycles (4 reviews)"); in E16 gap 1.

## New gaps found (workstream, gap, evidence, remedy)
1. E (product doc), release-prep.md:14 says "eight named legs"; script and `check --help` say nine (release_prep.py:4,824-834; output prints nine CHECK lines). Remedy: change "eight" to "nine" in src/superclaude/commands/release-prep.md.
2. E (product defect), scripts/release_prep.py ends with a `FileNotFoundError: ... 'gh'` traceback, exit 1, when gh is not installed (`_run` has no handler: release_prep.py:128-133; reproduced with PATH holding only uv, git, bash, python3, tail). Header promises one last line (:15). Remedy: catch OSError in `_run` and return a gh_failed refusal.
3. E (doc), release_prep.py header says the only write is `git fetch origin`; the call is `git fetch origin --tags --quiet` (:249), which also writes local tags into the repo it runs in. Remedy: say so, or drop `--tags` (`_tags` already uses ls-remote).
4. E (doc), release.sh header (:8-9) says a bad flag prints the usage line only; `merge` without --go and `tag` without --go/--title print `CHECK origin pass` first, exit 2 (:590,657; E17 step 3). Remedy: reword the header or check required flags in parse_args.
5. E (design), release.sh and SKILL.md:11 hardcode IronbellyOrg/IronClaude, so /sc:release cannot be rehearsed on another repository, while promote.sh, file-tests.sh and record.sh (origin-generic) would accept a repository release.sh refuses. Remedy: owner decision.
6. E (project rule), release.sh `open` makes its checkout with `git worktree add -B` under ${TMPDIR:-/tmp}/ironclaude-release-<kind>-<X.Y.Z> (release.sh:501,533); CLAUDE.md lists four internal-checkout exceptions and this is not among them. Remedy: add it to the list or use Orca (owner decision). Low.
7. E (environment, not a defect), at 2026-12-15 the fork has no `staging` branch (ls-remote heads: integration, master), so `/sc:release-testing` stops at `promote.sh check` with `no_staging`; `/sc:release-prep` against the fork is expected to refuse `not_merged_back` (v6.4.0 on master is not in integration; `release.sh state 6.4.0` = TAGGED). Expected until the 6.4.0 merge-back and the staging branch exist. Same as release-integrity finding 1.
8. E (UNVERIFIED), full runs need repository settings a plain fork may lack (issue type Task, label enhancement, project fields set by issue_prepare.py). Not run.
9. Live steps unrun (no Claude session, GitHub write rights, Orca): E15 steps 9-14, E16 steps 7-14, E17 steps 6-12; each is marked `UNVERIFIED (not run: needs <x>)` in the guide.

## Tests run
- No test in tests/ names docs/testing/v6.4.0, docs/testing/master-51f0c9a1 or sysop/E*.md (grep of tests/: no files). No pytest run for these files; no test edited.
- Guide commands re-run as written: all matched the recorded output.

## Notes for the orchestrator
- No `.claude/`, `src/`, test or other guide file touched. Cross-references: E15 cites E16 step 5 and E17 step 5; E16 cites E17 steps 7 and 11; E17 cites E16 step 12.
- Em/en dash check on the three files: none.
