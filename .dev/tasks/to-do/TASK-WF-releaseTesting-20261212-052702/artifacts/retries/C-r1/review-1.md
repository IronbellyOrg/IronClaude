# c-r1 review (independent)

Diff: /tmp/rt-diffs/c-r1.diff, 7 files, worktree release-testing-skill, branch clayphi/issue-1267-steps. Read-only: nothing in the worktree was edited, staged or committed.

## Verdict: PASS

No blocking finding. All eight fixes fix their finding, every fixed line I could run ran as written and printed what the Expected text says, no hard rule is broken, and the three test files, ruff check and ruff format --check pass. One Medium and six Notes below, none blocking.

## What I ran

- `uv run pytest tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_coverage.py tests/pr_submit/test_static_grep.py -q` (env -i, throwaway HOME, no cache provider): 89 passed. `ruff check` and `ruff format --check` on the test file: clean.
- A 59-line table against the real `_GH_API_USER` (imported from the test module).
- G07 `estimate collect` entry, G01 Step 1 new Do block, the G17 Step 23 jq block, the D08 Step 12 help check, all in my own mktemp directory with `env -i` and a throwaway HOME (offline, no `claude`).
- Greps over the 15 agent entries; hard-rule greps over every added line (66 lines).

## Per fix

**F1 (baselines regex): correct.** 59 rows, 57 right. All lines of your list behave as specified. Accepted: `gh api user`, `user -q .login </dev/null`, `--jq .login user`, `--jq=.login user`, `--jq user user`, `-X GET user`, `--method=GET user`, `--paginate user`, `--paginate -X GET user`, `-i user`, `--include --silent --slurp --verbose user`, `--allow-escape-sequences user`, `user --jq .login`, `"user"`, `'user'`, `user | cat`, `(gh api user)`, `x=$(gh api user)`, `user; echo hi`, `user > f`, `-f a=b`, `-F a=b -f c=d`, `--hostname`, `--cache 1h`, `-t`, `--template`, `--input -`, `-p`, `--preview`, `-q .login user`, `-i -q .x user`. Rejected: `--jq user orgs/o/members`, `--jq=user orgs/o/members`, `-X user`, `-q user`, `--jq user` (no endpoint), `--foo user`, `--unknown=1 user`, `-XGET user`, `-qjq user`, `user/emails`, `.user`, `users/x`, `users`, `userx`, `user2`, `user?x=1`, `--jq .a user/emails`, `graphql -f q=user user`, `orgs/o/members --jq .user`, `repos/o/r/issues`. The flag list equals the FLAGS block of `gh api --help` on this host. Two mismatches, both in the safe direction (a safe line is reported as unscoped, never the reverse): see Note 1. The A6 test and `docs/testing/release/a6-baseline.md` still agree (the baseline file is untouched, the test passes, so the set of unscoped lines in src did not change; the doc text "is a `gh api user` call" is still true).

**F2 (G07 collect): correct, with one Medium and two wording Notes.** Ran the entry with `env -i HOME=<tmp>` in a non-git work folder using the repo code (the installed `superclaude` on this host has no `estimate`, so I used `uv run --project`): last line `collected 0 new, 0 unchanged, 0 kept, 1 skipped`, earlier lines `skipped .: not inside a git checkout` and `orca unavailable: ...` (orca says it cannot read `<HOME>/.config/orca/orca-runtime.json`, so the throwaway HOME is what makes it unavailable), both `find` counts `0`. `$T/est` is not created when nothing is copied, so the added `2>/dev/null` on the first `find` is needed (without it `find` errors). The text matches `src/superclaude/cli/estimate/collect.py`: Orca list via `orca worktree list --json`, `git rev-parse` / `git remote get-url`, read-only `--method GET` calls, shadow copy never overwritten. See the Medium and Notes 2 and 3.

**F3 (G01 Step 1): correct.** The new-user block cannot use `superclaude install` offline (it downloads codegraph), so I ran the first two install phases (`install_core_files`, `install_commands`) into a throwaway HOME and then the block as written: 15 core file names (alphabetical, ending `WORKER-CONTRACT.md`, with the five ISSUE files), `15`, `39`, `Core: 15 available, 15 installed`, `Commands: 39 available, 39 installed`, `7`. That is exactly what the Expected text describes, and 39 equals the 40 files in `src/superclaude/commands/` minus README.md. The entry holds no hard-coded command count. `install_user_setup.py` writes no top-level `.md` into `~/.claude`, so a full install should print the same names (not run: it needs network).

**F4 (G04 Step 5): correct.** Fresh /tmp/d06: both counts 0 (stderr hidden), listing empty, equal. Reused /tmp/d06 after G02 with an empty `to-do`: 0 and 0. A leftover package: n and n, and the listing shows the old one only. A package built by mistake raises the count and shows a new `TASK-WF-*`. The Expected text says so, including that the folder may exist and be empty. See Note 5.

**F5 (-m1 to -m2): correct.** `grep -n -e "-m1 -E '^(model|tools):'"` over G07, G10, G11: no match. `-m2` count: G07 7, G10 3, G11 5 = 15, one per agent named in each entry. G08 and G12 are untouched (their `-m1` lines remain; git status shows no change there). The other `-m1` uses in the folder (G02, G03, G04, G05) are a different command (`^model:` alone) and not in scope. For all 15 agents in `~/.claude/agents/`, `-m2` prints exactly two lines, `tools:` and `model:`. The tool lists match what each Expected text names (for example issue-estimator `Read, Grep, Glob, Write`, eval-suite-author with `model: opus` as its text says).

**F6 (G17 Step 24, python): correct and runnable.** In E02 the only bare `python3` in Steps 3 to 7 is line 103 (`python3 - <<'EOF'`, stdlib only: copy, json). The other (line 285) is in Step 9, which is not reused. The hook blocks bare python (it blocked my own `.venv/bin/python` call). `uv run --offline --no-project python - <<'EOF'` with a stdlib-only heredoc ran fine.

**F7 (G17 Step 8, D08 Step 12): correct.** I ran the Step 23 jq block with `e01` changed to `d08` and written to a file in my mktemp, applied D08's `sed` line, and ran the real `ccsession --help` / `--models-status` / `--tier 9` with D08's `d8` environment. Output matches the new Expected text line by line: seven tiers in order tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4, each `Tier <n>, 400000 token window: ...`; `tier1a` lists `claude-opus-5-5, d08-t1a-m2`; `tier2b` lists `d08-t2b-m1` to `d08-t2b-m4`; only `tier2` has `*`; `Tier mode: ... tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4`; `--tier 9` gives `ccsession: tier9 is not defined` and `exit=2`. The model data has exactly those seven tiers with slot counts 2,2,3,6,4,2,4. The sed target `T1aModel01` exists. See Note 4.

**F8 (G17 Step 8, Orca restore): correct.** D08 Step 17 item 1 and its Cleanup already say to write down and restore the value, with the same menu path (Settings > Agents > Claude > Command); the new text agrees, puts the restore before removing /tmp/d08 or stopping the shim (same order as the D08 Cleanup), and asks for the restored value in the Result and the pasted evidence. Nothing is acted on outside /tmp/d08 except that user setting, which the person restores.

## Hard rules on the 66 added lines

No non-ASCII byte (checked with LC_ALL=C), so no em or en dash; no branch name (integration, master, main, staging); no `src/superclaude` path; no headless command; the one changed heading (G01 Step 1) is 118 characters, has no marker and needs none (Tier A); every touched entry still has Do, Expected result and Result in that order; the longest first Expected line in G07 is 263 characters (limit 300).

## Findings

None blocking.

- **Medium (F2, touched line, defect predates the fix).** In the G07 estimate entry `(cd ... | tail -1); echo "collect exit=${PIPESTATUS[0]}"` reports the exit of the subshell, which is the exit of `tail`, so it always prints `collect exit=0` even if `collect` fails (checked: `(false | tail -1); echo ${PIPESTATUS[0]}` prints 0). The Expected text relies on `collect exit=0`. A real crash would be caught only by the last-line check. Suggest `set -o pipefail` inside the subshell, or capture the output to a variable first.
- **Note 1 (F1, fail-safe).** `\S+` for a flag value means a quoted value that contains a space is not skipped: `gh api -H 'Accept: application/json' user` and `gh api --jq '.a b' user` are reported as unscoped (the old regex accepted them). It fails loudly, never silently, and no line in src is affected today (the A6 test passes). Change it only if such a line is ever added to src.
- **Note 2 (F2 wording).** "makes read-only GitHub GET calls only when credentials are present": the code tries the calls whenever a record is found for an owner it accepts, and `gh` itself refuses without credentials. The effect (no GitHub read here) is the same, and in this entry no checkout with records is found anyway.
- **Note 3 (F2 wording).** The entry says an `orca unavailable` line appears "before the result", but `| tail -1` hides it, so the runner never sees it.
- **Note 4 (F7 wording).** The text says to name slots `d08-t$n-m$k`, but the Step 23 block has no `$k` (it uses `\(.key + 1)`). Clear enough in context; I got the expected output by replacing `e01` with `d08`.
- **Note 5 (F4).** The reused D06 Step 5 Do block still contains `ls .dev/tasks/to-do 2>&1` (D06 line 154). The new text does not say to skip it; harmless because the Expected text allows a missing or empty folder.
- **Note 6 (README).** `docs/testing/release/README.md` says a reuse entry "holds only that line and a new Expected result". G01, G04 and G17 now hold their own Do prose or blocks next to the reuse line. No test enforces it (the coverage test passes), and the README was not updated.

## Not checked

The full `superclaude install` (needs network), the live Orca settings screen, a real G02 then G04 run on a shared /tmp/d06, and `--tier 1A` launch output with a stand-in claude.

## Side effects of this review

Besides this report I left throwaway files outside the worktree: /tmp/rt-c-r1.v3JJ3ouB (my mktemp dir, holds the throwaway HOMEs and scripts), /tmp/rt-diffs/.c-r1-T, /tmp/rt-agents.txt and /tmp/rt-added.txt. Nothing under the worktree changed (`git status` is as at the start).
