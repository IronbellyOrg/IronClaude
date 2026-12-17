# RV-D review of docs/testing/v6.4.0/user/D01..D16 (reviewer RV-D, tag v6.4.0 = f06c16c61)

Reviewer did not write the work. Repo read-only (git status stayed at 42 entries before and after; `git status --short | wc -l` = 42 both times). Every command ran with `env -i HOME=/tmp/pr-640/work/RVD/home` or a /tmp throwaway; the real ~/.claude was never read or written by a run (only read-only file reads of src/). No step needing Claude, GitHub, Orca or a paid model was run. Tree == tag (HEAD f06c16c61, `git diff --quiet v6.4.0 HEAD`).

VERDICT: FAIL (one BLOCKING finding, F1; eight further findings are MEDIUM or NOTE)

## What I checked (so "no finding" is bounded)

1. Plain-host steps run as written against the tag (guide text, with `~/.claude/...` paths replaced by the same file under `src/superclaude/` because the installed copy on this host is 6.1.0). 100+ individual commands, every guide covered:
   D01 steps 3, 4, 5, 13, 14 (+ the Step 6/7/10/18/25 counts against the tree); D02 steps 2-14 (Tier B with the real `claude` in a throwaway HOME); D03 steps 4-10 (codegraph 1.6.2); D04 steps 1, 2, 4, 4a (on the source files) and 6-9; D05 steps 1, 2, 3a, 3b; D06 steps 1-7; D07 steps 2, 3, 4, 5, 6, 8; D08 steps 3, 5, 6, 7, 11, 12, 12a, 12b; D09 steps 1-10; D10 steps 1, 2, 4, 6, 8; D11 steps 1, 2; D12 steps 1-9 (+ `ic --help`); D13 steps 5, 6, 7; D14 steps 1-10; D15 steps 1-8 + both edge rows; D16 steps 1-8 + the `-I` trap.
   Result: everything matched except F1.
2. Source cites traced at the tag (file:line read, quote compared): more than 100, including fsm.py (14 lines), commands/pr-submit.md (13), run_log/models/reviewers (5), the six pr-submit scripts, review/*.py (12), commands/git.md (12), spec-panel-stoprule.md and SKILL.md (10), sc-git-protocol SKILL.md (6), hooks.json (per-event counts 4,3,1,5,2,2,1,1 = 19, confirmed with jq), pragmatic-subagent.js, worker-stop-guard.sh, doctor.py, main.py, install_core.py, install_retired_data.py:40, HOW-WE-WORK.md (11,17,19,25,223,237-239,290,306-308,326,330-333,357-358), ccsession (function lines), session_keep.py, retention.py, Makefile:150-175, CHANGELOG.md:99-102, vcs_rules.py:36. Mismatches are in F6 and F7 only.
3. Install transcript (D01): 60+ `T:nnn` cites checked against docs/testing/v6.4.0/c-e2e-transcript.txt; all quoted strings sit on the cited lines. RESULT: GREEN at T:3477; 6 min 17 s from the timestamps at T:3 and T:3469; the 91 / 92 / 72 / 110 / 111 / 75 saved-copy figures are on the cited lines; the three UNVERIFIED arithmetic figures (84 / 5 / 4) are marked as such. Also checked from git: v6.1.0 has 10 add_command lines + 6 `@main.command` (16 groups), `install_retired_data.py` at v6.1.0 has 0 `rf-team-lead`, retention MIN_DAYS 90 (v6.1.0) and 365 (v6.0.0), the four byte-identical files.
4. Titles, anchors, Build lines, version strings: all 16 guides say v6.4.0 / f06c16c61 (D01-D04, D05-D08 Build lines carry the full SHA, D09-D16 the short one). No stale 38/39/40 commands, 30 skills, 44/46 agents, 19 groups (the only "19" hits are the 19 hook registrations and a "19" in a D09 proxy step). Counts 41 / 45 / 33 / 20 / 2 verified with `install --list`, `--help`, `ls`. `uv run --offline --no-sync pytest tests/docs -q -p no:cacheprovider` = 145 passed, 1 skipped; D02 does not restate DEFAULT_PARAMETERS values (`search_depth` / `max_results` occur in no guide).
5. Secrets: no key, token or credential in any guide (grep of key/token/BEGIN patterns: clean). D06 and D02 use placeholders only (`${LITELLM_API_KEY}`, `<key from your operator>`).
6. Pushes, merges, PRs: only D06 Tier C (`gh repo create`, `git push`, `gh repo delete`, `/sc:pr-submit`) and D02 step 16/17 touch GitHub or the real Claude config; all are `[EXTERNAL]` / `[CLAUDE-SESSION]`, target a sandbox the guide creates (`pr-submit-sandbox`) with `--repo <OWNER>/pr-submit-sandbox` spelled out, and the repository delete is behind a marker-file test. None opens a PR on the fork or the upstream.

## Findings

### F1 BLOCKING (Decision): D15 Step 4 states a fixed order for the audit items, but the order is random
- File: docs/testing/v6.4.0/user/D15-spec-panel-stoprule.md:166-171 (expected result of `sr audit-prep ... | sed -n '/^ITEMS:/,$p'`), repeated in the prose at :176 ("the two H-items are the unclaimed line ranges").
- Claim: `H1` is `spec lines 6-7 (unclaimed)` and `H2` is `spec lines 1-5 (unclaimed)`.
- Evidence: stoprule.py shuffles the unclaimed windows with a generator seeded from the ledger seal, which includes the random `begin` nonce (`stoprule.py:470` `random.SystemRandom().getrandbits(64)`; `:654` seed = sha256(nonce|review|seal); `:977-991` `rng.shuffle(cands)`, `rng.shuffle(windows)`). I ran begin, seal, audit-prep on the same unchanged 7-line spec eight times: H1 was lines 6-7 in 4 runs and lines 1-5 in the other 4. My first run of the guide's own Step 4 printed `H1 spec lines 1-5` / `H2 spec lines 6-7`, the reverse of the guide.
- Consequence: a tester running a correct build sees the "wrong" order about half the time and, comparing literally, marks Step 4 FAIL (the guide masks the nonce and ledger hash elsewhere, so a literal match is what it invites). Wrong verdict on a correct candidate.
- Fix: in the expected result replace the two fixed H-lines with: "Two items, `H1` and `H2`, one for `spec lines 1-5` and one for `spec lines 6-7`, each `(unclaimed): is there a blocking defect here?`. Which item gets which range is random (it is seeded from the begin nonce, `stoprule.py:654-674,977-991`); judge on the two ranges, in either order." Step 5 and Step 8 already work in either order, so nothing else changes.

### F2 MEDIUM (Missing, form): per-step `UNVERIFIED (not run: needs <x>)` is carried only by the tier header in several guides
- D06-pr-submit.md:320, 345, 388, 416, 443, 470, 514 (Steps 10, 11, 13-17) contain no `UNVERIFIED` at all in the step; the only statements are the Tier C paragraph at :289 and the tier table at :18. Steps 9 (:300) and 12 (:368) carry only a partial "UNVERIFIED here" / "UNVERIFIED: the chat wording".
- D05-plan-implement-troubleshoot.md:303, 338, 373 (Steps 9, 10, 11) and D08-hooks-freshness-pragmatic.md:483, 501, 513 (Steps 15-17) rely on the Tier C header (D08:479-481 "All Tier C results are UNVERIFIED (not run: needs a Claude Code session)").
- D15 Steps 9-13 (:331-383) and D16 Steps 9-17 (:269-354) carry a bare `UNVERIFIED` with the reason only in the tier paragraph (:329, :267).
- Evidence: every one of these expected results does have a source cite behind it and every tier header is honest, so no result is invented; but the rule asks each such step to carry the marker, and a tester who jumps to Step 17 of D06 sees none. Scripted check: /tmp/pr-640/work/RVD/scripts/chk2.py.
- Consequence: an expected result can be read as observed. Not a wrong verdict, hence MEDIUM.
- Fix: add `UNVERIFIED (not run: needs GitHub and a Claude Code session)` (D06 Steps 10-17; Step 9: needs GitHub), `... needs a Claude Code session` (D05 9-11, D08 15-17, D15 9-13, D16 9-17) as the first sentence of each Expected result.

### F3 MEDIUM (Safety): the "STOP" guards print a message and then let the pasted block continue
- D06-pr-submit.md:309-311: `test -e /tmp/d06/repo-created-by-this-guide || echo "STOP: ... do not continue"` is followed on the next lines by `git push -q origin main` and `git push -q -u origin "$B"`. If the repository already existed (the branch the message describes), the block still pushes to whatever `origin` the sandbox folder has.
- Same pattern, `[ ! -e /tmp/dNN ] || echo "STOP: remove /tmp/dNN first"` and the tester pastes the block anyway: D08:136, D09:228, D10:177, D12:199, D13:163, D15:97, D16:85 (D03/D04/D05/D06 step 8 use `|| { echo ...; false; }`, which has the same weakness when a block is pasted whole).
- Consequence: the tests then run into a folder that already holds someone's files, and the closing `rm -rf /tmp/dNN` removes it. Only /tmp paths named by the guide, so not data loss of anything outside the guide's own area; hence MEDIUM.
- Fix: tell the tester to run the guard line on its own first ("if it prints STOP, stop"), or chain the rest with `&&` after the test, or start the block with `set -e` in a subshell. For D06 :309, put `git push` inside the same `&&` chain as the `touch`.

### F4 MEDIUM (Safety): unguarded `cd` directly before commands that change git state or delete
- D16-git-modular-ops.md:138-142 (`cd /tmp/d16/repo` then `git checkout -q -b integration|staging|main|master`, `git checkout --detach`): if the `cd` fails (Step 2 skipped or /tmp/d16 removed), the loop creates four branches in whatever repository the shell is in.
- D09-reflect.md:482-487 (`cd /tmp/d09/repo`, `printf ... >> app.txt && git add app.txt`, later `git reset -q HEAD app.txt && git checkout -q -- app.txt`): the same, and the `git checkout -- app.txt` would discard the tester's own edit of an `app.txt` if the cd failed.
- D13-cleanup-audit-swarm-wizard.md:250-256 (`cd /tmp/d13/repo` then `rm -- .claude-audit/SCOPE.md`, a relative delete).
- Fix: write `cd /tmp/d16/repo || return` (or `|| exit 1` in a script) on each of these lines, or `git -C /tmp/d16/repo ...` and `rm -- /tmp/d13/repo/.claude-audit/SCOPE.md`.

### F5 MEDIUM (Safety): delete commands whose guard is prose, not code
- D09-reflect.md:775, D10-swarm.md:655, D13-cleanup-audit-swarm-wizard.md:482: `rm -rf "$TH"` with "only if `$TH` starts with `/tmp/`" in the sentence, no `${TH:?}` and no case check (`TH=$(mktemp -d)` honours `$TMPDIR`, so the prose condition can be false).
- D01-install-upgrade-doctor.md:523 (`rm "$H/home/.claude/agents/rf-team-lead.md"`, Step 22) and :607 (`rm -f "$T/shims/pipx"`, Step 26): variable unguarded; with `H` unset the first expands to `/home/.claude/agents/rf-team-lead.md`. Step 22 does ask the tester to check the path by eye.
- Evidence of the guarded form elsewhere: D01:555 (`case "$H" in "$T"/*`), D01:655, D02:337, D06:221 (`${P:?}`), D11:482/593-594 (`${TMPHOME:?}`, case checks).
- Fix: `case "$TH" in /tmp/*) rm -rf -- "$TH";; esac` for the three `$TH` lines; `rm -- "${H:?}/home/.claude/agents/rf-team-lead.md"` and `rm -f -- "${T:?}/shims/pipx"` for D01.

### F6 NOTE: D16 line cites into sc-git-protocol/SKILL.md are off by 4 to 5 lines (statements are true)
- D16:129 ("exit codes `SKILL.md:52`"): the exit-code sentence is at SKILL.md:56 (:52 is "The helper is ... Look for it under `~/.claude/`").
- D16:163 and :369 ("`SKILL.md:56`: refuse on detached-head, protected-branch, ..."): that sentence is SKILL.md:61 (step 2 "Preflight"); :56 is the "Every verb prints one JSON object" paragraph.
- D16:215 ("`SKILL.md:58`"): the plan step is SKILL.md:62; :58 is the heading "Per-invocation flow for a write".
- Fix: 52 -> 56, 56 -> 61, 58 -> 62. (D15's SKILL.md cites 11, 19, 55, 56, 57, 59-82, 90 and D16's commands/git.md cites are all correct.)

### F7 NOTE: two small cite drifts
- D07-ccsession.md:5 and :9: "Orca tab functions ... lines 744 to 810" / "`:744-810`": `orca_tab_file` starts at ccsession:736, `orca_tab_prune` at :744, `orca_tab_session` at :775. Use 736-810.
- D14-review-cli.md:7: "`__init__.py:24-38` (the nine leaves are registered one module each)": the loop at `__init__.py:20-38` lists eleven module names, `lint_cmd` and `estimate_cmd` among them, and skips any that is absent; nine are present. The statement "exactly nine commands" is right (Step 1 run).

### F8 NOTE: bare `python3` in a step the project's own hook refuses
- D01-install-upgrade-doctor.md:322-326 (Step 12(c): `sc env ... python3 "$RET" ensure ...`) and D07 preconditions list `python3`. The guides' own D08 Step 3 shows `block-bare-python.sh` refuses bare `python3` when the command is typed through Claude Code's Bash tool. For a human shell this is fine (the e2e script ran it via `sh -c`); if an agent runs the guide it must use `uv run python`. Add one sentence: "run this in your own shell, not through a Claude Code Bash call".

## Not findings (looked at, found fine)
- D03/D04/D05 Step "reads ~/.claude" lines (D03 step 3, D04 steps 2-4/4a/5) are read-only; D04 and D05 state "older install" handling.
- D06 Tier C expected strings (`draft_guard_*` events, `purpose` values `attach|created_draft|final|post_ready`, `terminal_halted` reasons `worktree_invalid`, `pr_head_mismatch`, `foreign_op_in_progress`, `push_range_mismatch`, `plan_gate_refused`) all exist in fsm.py, merge_guard.py, SKILL.md or refs/merge-guard.md.
- D10/D13 `done_sentinel: ''` and the "inline runs write no done.json" doc gap are recorded as observed-as-coded (WD3 G2/G7); behaviour reproduced.
- D01 Step 24's 84 / 5 / 4 are arithmetic on measured numbers and carry UNVERIFIED.

## Untested (not run by me)
Terminal-only steps (D07 Steps 7, 9, 10, 15; D10 Steps 13-15 with tmux; D12 `ic` steps through a pseudo-terminal; D02 terminal edge cases), D01 Steps 2, 6-12, 15-26 (need network / pipx / the codegraph download; checked against the transcript instead), D03 Tier C, D04 Tier C, D05 Tier C, D06 Tier C, D08 Tier C, D09 Steps 11-21, D11 Steps 3-15, D14 Steps 11-12 (only the 8-10 range was re-run), D16 Tier C.
