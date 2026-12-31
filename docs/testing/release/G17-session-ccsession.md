# Session start and ccsession

covers: skill:ccsession-tag, hook:session-init.sh, hook:codegraph-session-start.sh, hook:pragmatic-subagent.js, hook:ccsession-session-start.sh, hook:ccsession-session-name.sh, cli:model-policy

The `ccsession` launcher and its naming hooks, and the hooks that run when a session starts. This file refreshes `docs/testing/v5.0.0/user/D08-ccsession.md`, `docs/testing/v5.0.0/sysop/E01-ccsession-tier-policy.md` and `docs/testing/v5.0.0/sysop/E02-ccsession-model-data-publishing.md` (history, never edited) by `reuse:` lines, with a new `**Expected result:**` for this release. Behaviour that `tests/` already runs is covered by C1 and is not repeated: `tests/unit/test_ccsession_tag.py` (the launcher, the shim and both naming hooks with fed events), `tests/unit/test_ccsession_tiers.py`, `tests/unit/test_install_ccsession.py`, `tests/unit/test_session_keep.py`, `tests/cli/test_codegraph_session_start_hook.py` and `tests/hooks/test_pragmatic_subagent.py`. So of the hooks of this group only `session-init.sh` has no behaviour test in `tests/` (checked on this tree) and gets a new Tier B run; the other four entries check the installed copy, and `pragmatic-subagent.js` also runs it once (read only).

`H` is the hooks folder of the installed candidate (`~/.claude/hooks`) and `SETTINGS` its `settings.json`: both are only read.

## Steps

### Tier A - free smoke on the installed candidate (read only)

Run this tier in one shell: the entry of `codegraph-session-start.sh` defines the helper `hookcheck`.

#### skill: ccsession-tag

**Do:**

reuse: docs/testing/v5.0.0/user/D08-ccsession.md Steps 1 to 3 (Do blocks)

**Expected result:** the version line, two symlinks into `~/.claude/skills/ccsession-tag/`, the seven help lines below, `ccsession installed` from `doctor`, the counts `1` and `2` and the `--models-status` block.

```text
  ccsession --here --all    List the sessions of every worktree of this repo
  ccsession --ask [<hint>]  List saved sessions as --here does, ask for a session
  ccsession-orca [<claude args>]
  ccsession <topic> --tier <tier>
  ccsession <topic> --model <name>
  ccsession --refresh-models
  ccsession --models-status Show which model data is in use and when it was checked
```

`superclaude --version` prints `SuperClaude, version <version>`; `~/.local/bin/ccsession` and `~/.local/bin/ccsession-orca` are the two symlinks; the two `grep -c` counts are `1` (the `session-start.sh` registration) and `2` (`session-name.sh` for `UserPromptSubmit` and `SessionEnd`). The doctor line reads `ccsession skill, launcher, env and hook present` (a `warning: ~/.local/bin not on PATH` after the name is a note about the shell, not a failure). `--models-status` prints `Model data version: <version> (downloaded|bundled|built-in minimum)`, a `Source URL:` line, `Cache:`, `Last check:`, `Profiles:`, `Tier mode:` and `Access:`; outside a workspace with tier settings `Tier mode:` is `off (no T<N>_WINDOW in the workspace env)` and there is no `Access:` line. Changed since 5.0.0: the tier list of a tier workspace now includes `tier2b`, and the launcher gained `--agents` and `--mark` (`ccsession --help` shows `ccsession --list --agents` and `ccsession --mark <name> <agent|human>`). The skill's own behaviour (launcher, shim, names) is covered by C1 in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py`.

**Result:** (the runner fills this in)

#### hook: codegraph-session-start.sh

**Do:**

```bash
H="${H:-$HOME/.claude/hooks}"; SETTINGS="${SETTINGS:-$HOME/.claude/settings.json}"
# hookcheck <path under ~/.claude> <text that names the hook in settings.json>: installed and executable, parses, number of registrations
hookcheck() {
  [ -x "$HOME/.claude/$1" ]; p=$?
  bash -n "$HOME/.claude/$1"; s=$?
  r=$(jq -r --arg s "$2" '[.. | objects | .command? | strings | select(contains($s))] | length' "$SETTINGS")
  echo "$1 present=$p syntax=$s registered=$r"
}
hookcheck hooks/codegraph-session-start.sh codegraph-session-start.sh
```

**Expected result:** `hooks/codegraph-session-start.sh present=0 syntax=0 registered=1`.

It is a `SessionStart` hook (matcher `startup`) that starts one detached `codegraph init --yes` in a git checkout that has no `.codegraph/codegraph.db`, prints nothing and always exits 0; `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` turns it off. Behaviour with a fed event: covered by C1 in `tests/cli/test_codegraph_session_start_hook.py`.

**Result:** (the runner fills this in)

#### hook: pragmatic-subagent.js

**Do:**

```bash
NODE_DIR=$(dirname "$(command -v node)")
echo "registered=$(jq -r --arg s pragmatic-subagent.js '[.. | objects | .command? | strings | select(contains($s))] | length' "${SETTINGS:-$HOME/.claude/settings.json}")"
env -i HOME="$HOME" PATH="$NODE_DIR:/usr/bin:/bin" node "${H:-$HOME/.claude/hooks}/pragmatic-subagent.js" | jq -r '.hookSpecificOutput.hookEventName, (.hookSpecificOutput.additionalContext | split("\n")[0])'
echo "exit=${PIPESTATUS[0]}"
env -i HOME=/tmp/rt-g17-nohome PATH="$NODE_DIR:/usr/bin:/bin" node "${H:-$HOME/.claude/hooks}/pragmatic-subagent.js"; echo "no style file exit=$?"
```

**Expected result:** `registered=1`, then `SubagentStart`, `PRAGMATIC MODE ACTIVE` and `exit=0`.

The last command prints on stderr `` Failed to load Pragmatic instructions from /tmp/rt-g17-nohome/.claude/output-styles/pragmatic-helper.md: ENOENT: no such file or directory, open '/tmp/rt-g17-nohome/.claude/output-styles/pragmatic-helper.md' ``, nothing on stdout, and `no style file exit=1`. Changed since 5.0.0: the hook reads the short `pragmatic-helper.md` and not `pragmatic.md` (a long style is cut to a 2,000-character preview by Claude Code). The hook only reads the installed style file and writes nothing; `/tmp/rt-g17-nohome` is never created. What Claude Code does with exit code 1 from a `SubagentStart` hook is its own behaviour: UNVERIFIED here. Behaviour with a fed event: covered by C1 in `tests/hooks/test_pragmatic_subagent.py`.

**Result:** (the runner fills this in)

#### hook: ccsession-session-start.sh

**Do:**

```bash
hookcheck skills/ccsession-tag/hooks/session-start.sh ccsession-tag/hooks/session-start.sh
```

**Expected result:** `skills/ccsession-tag/hooks/session-start.sh present=0 syntax=0 registered=1`.

It is the `SessionStart` hook (matcher `startup|resume`) of the ccsession skill: it writes `CLAUDE_SESSION_ID` into the env file and passes the payload to `session-name.sh`, and always exits 0. Behaviour with a fed event: covered by C1 in `tests/unit/test_ccsession_tag.py` (`test_session_start_hook_saves_the_name_under_the_repo` and the hook tests after it).

**Result:** (the runner fills this in)

#### hook: ccsession-session-name.sh

**Do:**

```bash
hookcheck skills/ccsession-tag/hooks/session-name.sh ccsession-tag/hooks/session-name.sh
```

**Expected result:** `skills/ccsession-tag/hooks/session-name.sh present=0 syntax=0 registered=2`.

It is registered for `UserPromptSubmit` and `SessionEnd` (and called by `session-start.sh`): it keeps ccsession's name list in step with the session's name and always exits 0. Behaviour with a fed event: covered by C1 in `tests/unit/test_ccsession_tag.py` (`test_framework_hooks_register_the_rename_hook` and the hook tests).

**Result:** (the runner fills this in)

#### cli: model-policy

**Do:**

```bash
superclaude model-policy decide --help; echo "exit=$?"
superclaude model-policy refresh-evidence --help; echo "exit=$?"
```

**Expected result:** the line `Usage: superclaude model-policy decide [OPTIONS]`, the options `--candidates`, `--out`, `--previous`, `--tiers-page` and `--help`, and `exit=0`; then the line `Usage: superclaude model-policy refresh-evidence [OPTIONS]`, the options `--out`, `--tiers-page` and `--help`, and `exit=0`. Help reads no file and sends nothing. The behaviour of the command is covered by C1 in `tests/cli/model_policy/`.

**Result:** (the runner fills this in)

### Tier B - scripts and hooks run in a throwaway folder

Run this tier in one shell, in the order given.

#### hook: session-init.sh

**Do:**

```bash
H="${H:-$HOME/.claude/hooks}"; SETTINGS="${SETTINGS:-$HOME/.claude/settings.json}"
T=$(mktemp -d /tmp/rt-g17.XXXXXXXX); echo "T=$T"
mkdir -p "$T/home" "$T/plain" "$T/repo" && git -C "$T/repo" init -q
echo "registered=$(jq -r --arg s session-init.sh '[.. | objects | .command? | strings | select(contains($s))] | length' "$SETTINGS")"
# si <folder>: the SessionStart hook run in that folder with a clean environment
si() { (cd "$1" && env -i HOME="$T/home" PATH=/usr/local/bin:/usr/bin:/bin bash "$H/session-init.sh" </dev/null); echo "exit=$?"; }
si "$T/plain" | grep -E 'Git: |SC Agent ready|exit='
si "$T/repo" | grep -E 'Git: |exit='
printf 'x\n' > "$T/repo/a.txt"
si "$T/repo" | grep -E 'Git: |exit='
echo "home entries: $(ls -A "$T/home" | wc -l)"
```

**Expected result:** `registered=1`, then `Git: not a repo`, `SC Agent ready` and `exit=0` for the plain folder, `Git: clean` and `exit=0` for the empty repository, `Git: 1 files` and `exit=0` after one untracked file, and `home entries: 0`.

The hook also prints a `Use /context to confirm token budget.` reminder and the three core services; its only inputs are the working folder and git, so the fed event is an empty stdin. It writes nothing. The runner may remove `$T` by its literal path afterwards.

**Result:** (the runner fills this in)

#### Step 4: throwaway HOME, name lists and launch lines (guide D08, Steps 4 to 7)

**Do:**

reuse: docs/testing/v5.0.0/user/D08-ccsession.md Steps 4 to 7 (Do blocks)

**Expected result:** Step 4 prints `4890:000 4991:000 5092:000`, `github.com-example-d08-repo`, then `my work`, `-dash name`, `wt2 task`, `wt3 task` and `my work-2`; Steps 5 to 7 print what the lists below say.

Nothing listens on the three test ports (`000`). The fifth name gets the `-2` suffix because another saved session has the name `my work`.

- Step 5: `ccsession --here` prints the heading `d08-repo  (worktree: repo)`, the rows `-dash name`, `my work-2` and `my work`, the line `Sessions whose worktree was removed (they continue here):` with `wt3 task` and `(was /tmp/d08/repo-wt3)`, and `1 more session in other worktrees of this repo: ccsession --here --all`. `--here --all` and `--list` print the heading `d08-repo` and all five rows. Changed since 5.0.0: the heading was `repo`, and it now names the repo from its `origin` URL (the `--here` heading adds the worktree).
- Step 6: six launches through a stand-in `claude`: `Starting new session labeled 'brand new'`, `Resuming 'my work' (session aaaaaaaa)`, `Resuming 'wt2 task' (session cccccccc)` with the `WARNING: 'wt2 task' was started in /tmp/d08/repo-wt2` line, `Resuming '-dash name' (session bbbbbbbb)` with `[-p] [hi]` passed through, `Starting untagged session` for a first argument that starts with `-`, and `[--verbose]` replacing the default flags; the list folder then holds `-dash name.txt`, `my work-2.txt`, `my work.txt`, `wt2 task.txt` and `wt3 task.txt`.
- Step 7: `ccsession: invalid label (no tabs, newlines or other control characters)` (`exit=2`), `ccsession: empty label` (`exit=2`), `Removed label 'my work-2' from this workspace.` (`exit=0`), `No label 'my work-2' in this workspace.` (`exit=1`), `Usage: ccsession --rm <topic>` (`exit=2`), then, with the conversation gone, `Session bbbbbbbb for '-dash name' has no saved conversation; starting a new one` and `Starting new session labeled '-dash name'`.

Run the block as the guide gives it, in `/tmp/d08`, and stop the guide's own test shims only by their `/tmp/d08/home/...` path; never `pkill -f local-gateway-alias-proxy.py`. No real Claude Code starts in this tier (the stand-in only prints its arguments).

**Result:** (the runner fills this in)

#### Step 23: tier policy (guide E01, Steps 3 to 8)

**Do:** the fixture of E01 Step 3 is rebuilt from the model data the install carries, because the 5.0.0 loop (`0:2 1a:2 1b:3 2:6 3:6 4:1`) no longer matches it (the data now has `tier2b`, and tiers 3 and 4 have other slot counts): with the old loop every later step stops at `T2bModel01 is not set (needed by tier2b)`. Run Step 3 of the guide with its tier loop replaced by this block, then run Steps 4 to 8 as the guide gives them:

```bash
{
  echo 'export CCSESSION_DEFAULT_TIER=tier2'
  jq -r '.tiers | to_entries[] | (.key | sub("^tier";"")) as $n | "export T\($n)_WINDOW=400000", (.value.models_env | to_entries[] | "export \(.value)=e01-t\($n)-m\(.key + 1)", "export \(.value)_WINDOW=400000")' "$HOME/.claude/skills/ccsession-tag/ccsession-models.json"
} > /tmp/e01/tiers.sh
```

reuse: docs/testing/v5.0.0/sysop/E01-ccsession-tier-policy.md Steps 3 to 8 (Do blocks), with the block above in place of the loop of Step 3

**Expected result:** every `exit=` matches the guide, and the lists name the tiers of the data: `tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4`.

- Step 3: `Tier mode:          on (settings from /tmp/e01/defaults.sh); tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4` and `Access:             owner unknown starts on tier2; tiers: tier2, tier3, tier4 (CCSESSION_TIER_RULES, *)`; the model data version is the shipped one and is never typed here.
- Step 4: `alice` and `Alice` start on `tier1b` with tiers `tier1b, tier2`; `bob` starts on `tier1a` with every tier including `tier2b` and `models listed`; `carol` and the `*` entry give `tier2, tier3, tier4`; `dan` gets `tier1a` (role:auditor first) or `tier3` (role:user-admin only); `erin` is `not listed; default tier, every tier`; `default-tier` prints `tier2`.
- Step 5: the help for `carol` lists `tier2` (six models), `tier3` (`e01-t3-m1, e01-t3-m2`) and `tier4` (`e01-t4-m1` to `e01-t4-m4`); `tier1a is not available to carol` and `e01-t1a-m1 is not in a tier available to carol` (both `exit=2`); `tier-resolve tier3` and `1B` print `PROFILE_MODEL=claude-gw-tier3[1m]` and `claude-gw-tier1b[1m]`, `exit=0`; the last count is `0`.
- Step 6: `CCSESSION_ACCESS` is used only without a rules line (`alice starts on tier3; tiers: tier3, tier4 (CCSESSION_ACCESS)`), and the not-applied note appears for an unknown owner.
- Step 7: the six refusals print the messages of the guide (the `undef` message ends `(defined: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4)`) with `exit=2`; `dup bob` and `undef bob` print `tier2` with `exit=0`; `stray bob` and `comment bob` print the same message with `exit=3`.
- Step 8: the five lines of the guide, with the `tier2b` addition in the two lists that name every tier; `exit=1` and `Tier mode:          off (no T<N>_WINDOW in the workspace env)` for `CCSESSION_TIERS=0`.

Never edit the real `/etc/aidev02/aienv.d/defaults.sh`; every rule lives under `/tmp/e01`.

**Result:** (the runner fills this in)

#### Step 24: model data check on a candidate file (guide E02, Steps 3 to 7)

**Do:**

reuse: docs/testing/v5.0.0/sysop/E02-ccsession-model-data-publishing.md Steps 3 to 7 (Do blocks)

The Step 3 block of the guide starts with a bare `python3 - <<'EOF'`, which the installed block-bare-python hook refuses when it runs through a Bash tool call: run that block with `uv run --no-project python - <<'EOF'` instead (same heredoc body).

**Expected result:** the outputs of the guide, except that the model data version is the one the install ships (read it from `Model data version:` in Step 3, never typed), not `2026-10-28.1`.

- Step 3: the status block with `(bundled)`, `Last check:         never` and `Tier mode:          off (no T<N>_WINDOW in the workspace env)`.
- Step 4: `[ccsession] model list updated to 9999-01-01.1: +profile e02test`, `[ccsession] model data check: downloaded`, `Model data version: 9999-01-01.1 (downloaded)`, `Source URL:         file:///tmp/e02/candidate.json`, `cache holds the candidate`, `0`, and a second check that prints `downloaded` with no `model list updated` line.
- Step 5: after each `== <name>`, one of `rejected: unsupported schema 1`, `rejected: missing or invalid version`, `rejected: profile 'claude' has an invalid model`, `rejected: profile 'claude' has an invalid label`, `rejected: invalid tier 'tier1A'`, `rejected: picker.remove was replaced by picker.show`, `too large`, `failed: JSONDecodeError`, `failed: URLError`, `older than cached`, `failed: ValueError`; the active copy stays `9999-01-01.1 (downloaded)` every time.
- Step 6: `[ccsession] model data check: downloaded` and the shipped version `(bundled)`, because the candidate's `2000-01-01.1` is lower.
- Step 7: with `CCSESSION_MODELS_REFRESH=0`, `ccsession: unknown profile 'e02nosuch'` with a `Valid profiles:` line, `exit=2` and `0`; without it `[ccsession] model list updated to 9999-01-01.1: +profile e02test` comes first and `e02test` is in the valid list; `models.checked`, `models.etag` and `models.json` are in the cache; `--refresh-models` prints `model data check: downloaded` even with the refresh switched off.

Step 8 of the guide (the real URL, a network read of the fork's raw model data) and Step 9 (needs a clone path) are not part of this entry. The publishing steps of the guide (Tier C) are not run: they open a pull request.

**Result:** (the runner fills this in)

### Tier C - live interactive session of the installed candidate

#### Step 14: a named session is saved, renamed and tiered (guide D08, Steps 14 to 16)

**Do:**

reuse: docs/testing/v5.0.0/user/D08-ccsession.md Steps 14 to 16 (Do blocks)

**Expected result:** the session starts as `[ccsession] Starting new session labeled 'd08 first'`, the list shows `d08 first`, and after `/rename` and one more message it shows `d08 renamed` with the same id.

SKIP with the reason when this session has no gateway set up for `ccsession` (`~/.claude/ccsession.env` without gateway settings) or Claude Code asks for a login.

- Step 14: after the first reply, `c8 ccsession --here` lists one row `d08 first` with a session id of 8 characters, the `cat` prints that full id, and `ls -d ~/.claude/projects/-tmp-d08-c-repo` says `No such file or directory` (the history went to the throwaway HOME). Changed since 5.0.0: the list heading names the repo and worktree; its exact text is UNVERIFIED here.
- Step 15: `Resuming 'd08 first' (session <id8>)`; the list still shows `d08 first` right after `/rename`; after the next message it shows `d08 renamed` with the same id and no `d08 first`; relaunching `d08 renamed` resumes the same id.
- Step 16: only if `Tier mode:` was `on` in the Tier A entry: the help lists only the tiers of your `Access:` line; `d08-tier` prints `[ccsession] tier1a (...): model claude-gw-tier1a[1m]`, a shim line and `Starting new session labeled 'd08-tier'`; `ccsession: tier1a is not available to <user> (available: ...)` with `exit 2` is a PASS for a limited user. N/A when tier mode is off.

Run every command through the guide's `c8` helper, which sets `HOME=/tmp/d08/c-home`; ccsession starts Claude Code with `--dangerously-skip-permissions`, so type only the prompts the guide gives. Every Claude Code session here is interactive. The lines run as written in an `orca terminal create` shell on the test workspace (the scripted tiers of this file run on the same workspace, and the guard of this step needs `/tmp/d08/home` from Tier B on the same machine): the Claude launches go through `scripts/live-session.sh open --shell`, with the launch line ending `; exit`, and the checks between launches through `check`.

**Result:** (the runner fills this in)

#### Step 8: typed questions, the tab title, the shim and Orca (guide D08, Steps 8 to 12 and 17) [PERSON]

**Do:**

reuse: docs/testing/v5.0.0/user/D08-ccsession.md Steps 8 to 12 and Step 17 (Do blocks)

Before D08 Step 17, write down Orca's current Claude command (Settings > Agents > Claude > Command). Step 17 sets it to `/tmp/d08/bin/ccsession-orca-c8`; after the test, set it back to the value you wrote down, before removing `/tmp/d08` or stopping the shim, and write in the Result which value you restored.

**Expected result:** a person does the typing, closes a terminal tab and, with Orca, opens Orca's Claude command, then pastes the output into the Result; every line below holds.

- Summary: `--ask` prints only the chosen name, the shim survives its tab, and `ccsession-orca` asks only when Claude starts with no task, no name and no resume.

- Step 8: the eight `--ask` runs of the guide give `picked one`, an empty line, the `*` list, `gives up after 3s`, `^C` with `exit=130`, `exit=1` for Ctrl+D and for no terminal, and `exit=3` for two pasted lines.
- Step 9: the Orca-tab title starts with `my work` and ends with `Claude Code`, with `TITLE_OFF=1`; an untagged launch shows just `Claude Code`; a launch inside Claude Code (`CLAUDECODE=1`) sets no title.
- Step 10: after closing the second tab, `P=<one pid>` with `PPID 1` and `SID` equal to `PID`, a health answer with `"service": "ccsession-gateway-alias-proxy"`, and the next launch prints `Shim already running on 127.0.0.1:4890 (reusing)`.
- Steps 11 and 12: the `ccsession-orca` cases of the guide (automatic name, resume, untagged print mode, `CCSESSION_NAME`) and the tier-mode help. Run D08 Step 12 with its `for t in 0:2 1a:2 1b:3 2:6 3:6 4:1` loop replaced by the `jq` block of Step 23 above, changed to write `/tmp/d08/defaults.sh` and to name the slots `d08-t$n-m$k` instead of `e01-t$n-m$k`; keep the guide's `sed` line that patches `T1aModel01` (to `claude-opus-5-5`, window `1000000`) and the rest of the step as it is. The stale 5.0.0 loop leaves `T2bModel01` unset and the help check stops with `T2bModel01 is not set (needed by tier2b)`. The Step 12 expected text then reads: the help ends with `Tiers in this workspace (* = default):` and seven entries, `ccsession --tier tier0`, `tier1a`, `tier1b`, `tier2`, `tier2b`, `tier3`, `tier4`, each followed by `Tier <n>, 400000 token window: <its models>`; `tier1a` lists `claude-opus-5-5, d08-t1a-m2`, `tier2b` lists `d08-t2b-m1` to `d08-t2b-m4`, and only `tier2` carries the `*`; the `Tier mode:` line ends `tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4`. The `--tier 1A`, `--model claude-opus-5-5` and `--tier 9` results are as in the guide.
- Step 17: only with Orca; `ccsession-orca` as Orca's Claude command names the tab `<name>` followed by `Claude Code` and an Enter at the question gives an automatic name; Ctrl+C starts no Claude. SKIP with the reason without Orca.

First restore Orca's Claude command (see above), then stop the leftover test shim by its `/tmp/d08/home/...` path only. This step is reported as not run and listed in `human_open`; it never holds the verdict.

**Result:** (the runner fills this in)
