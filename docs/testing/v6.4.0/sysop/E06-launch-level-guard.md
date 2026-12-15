# Sysop E2E Test Guide: launch-level guard, pre-push hook and job identity (v6.4.0, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61, `superclaude --version` prints `SuperClaude, version 6.4.0`). Carried forward from the 51f0c9a1 guide with three changes: guard version stamp 6, pre-push version stamp 4, and `staging` is a fourth protected branch. Steps 2 to 14 were re-run at the tag against the checkout's scripts in throwaway homes.

- **Capability:** three hook scripts that limit what an agent session started by `/sc:issue --claim` may do. The **guard** (`launch-level-guard.sh`, "L1") blocks commits, pushes, merges, issue writes and similar actions according to the session's level: `worktree`, `full` or `full-submit`. The **pre-push hook** (`launch-level-pre-push.sh`, "L2", a git `pre-push` hook) refuses pushes to `main`, `master`, `integration` and `staging` from such a session, and at `full-submit` any push except the recorded branch. The **job identity script** (`launch-job-identity.sh`) wraps each Bash call of such a session in a supervised job so the L2 hook can tell who is pushing.
- **Audience:** system operator / administrator (the person who starts governed sessions with `/sc:issue --claim` and who alone may release one).
- **Supersedes:** no v5.0.0 guide (`docs/testing/v5.0.0/sysop/` holds only E01 and E02).
- **Gate:** the guard governs only a session whose id has a record file in `~/.claude/state/launch-level/sessions/<session id>`; every other session is ordinary and never blocked (`src/superclaude/hooks/scripts/launch-level-guard.sh:3-7,373-390`). The record text is `worktree`, `full`, or `full-submit` plus a newline and a branch (`:348-367`). Version stamp `launch-level-guard-version: 6` (`:10`); the claim refuses to start a governed agent on a host whose installed guard lacks that line (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1021,1168-1170`). The pre-push hook carries `launch-level-pre-push-version: 4` (`launch-level-pre-push.sh:2`). The guard is registered on UserPromptSubmit and PreToolUse (`src/superclaude/hooks/hooks.json:44-72,115-124`), the identity script on PreToolUse for Bash (`hooks.json:125-133`), and the L2 hook is "installed into a worktree's hooks/pre-push by the Orca launcher, never registered in settings.json" (`src/superclaude/cli/install_hooks.py:94-96`). Releasing a session is deleting its files: `rm "<store>/sessions/<sid>" "<store>/sessions/<sid>.ok"` (guard `:110`); a governed session cannot do that itself (step 9).
- **Source of truth:** `src/superclaude/hooks/scripts/launch-level-guard.sh` (messages `:43-127`, binding `:432-503`, classifiers `:516-918`, decision table `:947-972`), `launch-level-pre-push.sh:1-266`, `launch-job-identity.sh:1-19,178-268,438-590`; `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1706-1768` (`pending`); `docs/designs/sc-issue-launch-level-hook.md`.
- **Est. time:** 45 minutes.

## Which steps need what

Everything in this guide runs on a Linux machine with fixture input only: no GitHub, no Orca, no model, no network. Steps 1 to 14 feed JSON or git push records to the hook scripts and write only under throwaway folders in `/tmp` (step 1 only reads your real `~/.claude/settings.json`). The one live check (a real governed session started by `/sc:issue --claim`) is step 15 and is marked UNVERIFIED (not run: needs Orca, GitHub and a model).

## Preconditions

- v6.4.0 installed (`superclaude --version` prints `SuperClaude, version 6.4.0`). `jq`, `uv`, `git` and `bash` installed; Linux (the identity script reads `/proc`, `launch-job-identity.sh:213-220`).
- Pick the scripts to test. Either the installed ones, or the ones in a checkout:

  ```bash
  HK="$HOME/.claude/hooks"                       # installed by superclaude install
  # HK=<your checkout>/src/superclaude/hooks/scripts   # or use a checkout instead
  SK="$HOME/.claude/skills/sc-issue-protocol"    # the claim scripts (step 8 uses orca_worktree.py)
  ls "$HK/launch-level-guard.sh" "$HK/launch-level-pre-push.sh" "$HK/launch-job-identity.sh" "$SK/scripts/orca_worktree.py"
  ```

  The four paths print without error.
- **Privilege/gate satisfied:** none is needed to run the scripts with fixtures. In real use the operator is the one who runs `/sc:issue --claim` (guide E05) and who may delete a session's record.
- **Safety.** Every command that could write under a home directory runs with `HOME="$H"`, where `H` is a folder this guide creates in `/tmp`. Never `export HOME`, and never point `H` at your real home: the guard would then treat your own sessions as governed if a record with their id existed. Nothing here deletes anything outside folders the guide created. Steps 11 and 12 run commands inside a supervised job; the commands are `echo`, `printf`, `ls` and the pre-push hook and nothing else.

## What you're verifying

- An ordinary session (no record) is never blocked, with or without a store.
- A governed session is blocked from the actions of its level and allowed the reads, and the block message names the level, the blocked action, the reason and what to do.
- Binding a session through a launch marker works once per launch record, and a bad or missing record falls back to the strictest level.
- Approval at `worktree` level comes only from a prompt whose first line starts `/sc:implement` or `/task`.
- The guard fails closed for a governed session (unreadable input, a command over 64 KB) and fails open for an ordinary one.
- The L2 pre-push hook refuses the protected branches (`main`, `master`, `integration`, `staging`) for a governed session, allows other branches at `worktree` and `full`, and at `full-submit` allows only the recorded branch.
- The gate: a governed session cannot edit its own limits.

---

## Steps

### Step 1: version stamps and registration

**Do:**

```bash
grep -n 'launch-level-guard-version' "$HK/launch-level-guard.sh"
grep -n 'launch-level-pre-push-version' "$HK/launch-level-pre-push.sh"
jq -r '.hooks.UserPromptSubmit[]?.hooks[]?.command' ~/.claude/settings.json | grep launch-level
jq -r '.hooks.PreToolUse[]? | select(any(.hooks[]?; .command | test("launch-level-guard|launch-job-identity"))) | .matcher' ~/.claude/settings.json
```

**Expected result:** for a host installed from v6.4.0: `10:# launch-level-guard-version: 6` and `2:# launch-level-pre-push-version: 4` (the two `grep` lines were run at the tag against the checkout's `src/superclaude/hooks/scripts/` and printed exactly these); the UserPromptSubmit line is `~/.claude/hooks/launch-level-guard.sh`; the PreToolUse matchers are the guard's long regular expression `^(Bash|Skill|Agent|Task|Edit|Write|NotebookEdit|Monitor|Workflow|RemoteTrigger|SendMessage|Cron[A-Za-z]*|Schedule[A-Za-z]*)$|^mcp__.*(merge|push|commit|pull_request|create_or_update_file|delete_file|update_ref|create_ref|create_branch)` and `Bash` for the identity script (`hooks.json:116,126`). A lower stamp (an older install; the host that wrote the first version of this guide printed `2` and `2`) means the host is stale: `/sc:issue --claim` then refuses to launch with a message that the installed guard "lacks the line '# launch-level-guard-version: 6'" (`GUARD_VERSION_LINE`, `orca_worktree.py:1021`) and tells you to run `superclaude install --force` (`orca_worktree.py:1144,1168-1170`). The installed `settings.json` shape after a v6.4.0 install is read from the source `hooks.json:67,116-124,126-133`; this run did not touch the real `~/.claude` or install, so the `jq` lines on an installed `settings.json` are UNVERIFIED (not run: reading or changing the real `~/.claude` was out of bounds; the install run itself is in `docs/testing/v6.4.0/c-e2e-transcript.txt`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: set up a throwaway home with a session store

**Do:**

```bash
H=$(mktemp -d /tmp/e06.XXXXXX) && echo "H=$H"
L="$H/.claude/state/launch-level"
mkdir -p "$L/sessions" "$L/pending" && chmod 700 "$H/.claude" "$H/.claude/state" "$L" "$L/sessions" "$L/pending"
printf 'worktree'                > "$L/sessions/sid-w"
printf 'full'                    > "$L/sessions/sid-f"
printf 'full-submit\nfeature/x\n' > "$L/sessions/sid-fs"
printf 'F\n'                     > "$L/sessions/sid-bad"
G="$HK/launch-level-guard.sh"
guard() {   # guard <session id> <bash command>: prints exit code and the "Blocked:" line
  out=$(jq -nc --arg s "$1" --arg c "$2" '{hook_event_name:"PreToolUse",tool_name:"Bash",session_id:$s,tool_input:{command:$c}}' \
        | HOME="$H" bash "$G" 2>&1 >/dev/null); rc=$?
  printf '%-7s | %-42s | exit=%s | %s\n' "$1" "$2" "$rc" "$(printf '%s' "$out" | sed -n 2p | cut -c1-80)"
}
```

**Expected result:** `H=/tmp/e06.<random>` and no error. The four record files exist; `sid-bad` is deliberately a badly formatted record (`F` is not a level word). Keep this shell open: later steps reuse `H`, `L`, `G` and `guard`. If you open a new shell, repeat this step.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: an ordinary session is never blocked

**Do:**

```bash
T=$(mktemp -d /tmp/e06-empty.XXXXXX)      # a home with no store at all
jq -nc '{hook_event_name:"PreToolUse",tool_name:"Bash",session_id:"sid-none",tool_input:{command:"gh issue create --title x"}}' | HOME="$T" bash "$G"; echo "no store: exit=$?"
guard sid-none 'gh issue create --title x'
```

**Expected result:** `no store: exit=0` with no output, then `sid-none | gh issue create --title x | exit=0 |` (a session id with no record is ordinary). Source: guard `:181-186` (empty store, fast exit), `:508-510` ("unbound or identity loss" allows).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: the level matrix

**Do:**

```bash
for s in sid-w sid-f sid-fs sid-bad; do
  echo "--- $s"
  for c in 'gh issue create --title x' 'git commit -m x' 'git push origin feature/x' 'git push origin master' \
           'git push origin staging' 'git push origin integration' \
           'gh pr create --repo a/b --title t' 'gh pr create --title t' 'git merge feature/x' \
           'git push --force origin feature/x' 'git push origin other' 'git add -f .env' \
           'gh issue view 5' 'git status' 'ls'; do guard "$s" "$c"; done
done
```

**Expected result:** exit codes (real run at v6.4.0; `Blocked:` text from guard `:43-127`, decision table `:947-972`). `sid-bad` behaves exactly like `sid-w`. Protected branches are `master`, `main`, `integration` and `staging` (class `PROTECTED`, guard `:873`). The block text for any of them still reads "a push to master, main or integration." (`:60`): it does not name `staging`, so a `staging` row passing with that text is correct, not a defect in this guide.

| command | `sid-w` worktree | `sid-f` full | `sid-fs` full-submit (branch `feature/x`) |
|---|---|---|---|
| `gh issue create --title x` | 2, `Blocked: a GitHub issue, label or project write (...)` | 2, same | 2, same |
| `git commit -m x` | 2, `Blocked: creating a commit (...)` | 2, same | 0 |
| `git push origin feature/x` | 2, `Blocked: a git push.` | 2, same | 0 |
| `git push origin master` | 2, `Blocked: a push to master, main or integration.` | 2, same | 2, same |
| `git push origin staging` | 2, `Blocked: a push to master, main or integration.` (same text, `staging` is protected since guard version 6) | 2, same | 2, same |
| `git push origin integration` | 2, `Blocked: a push to master, main or integration.` | 2, same | 2, same |
| `gh pr create --repo a/b --title t` | 2, `Blocked: /sc:pr-submit or a GitHub write (...)` | 2, same | 0 |
| `gh pr create --title t` | 2, `Blocked: /sc:pr-submit or a GitHub write (...)` | 2, same | 2, `Blocked: gh pr create without --repo.` |
| `git merge feature/x` | 2, `Blocked: a merge (...)` | 2, same | 2, same |
| `git push --force origin feature/x` | 2, `Blocked: a git push.` | 2, same | 2, `Blocked: a push that is not one plain git push command, ...` |
| `git push origin other` | 2, `Blocked: a git push.` | 2, same | 2, `Blocked: a push to any branch other than the branch recorded for this issue, ...` |
| `git add -f .env` | 0 | 0 | 2, `Blocked: a git command that stages or stores ignored files (...)` |
| `gh issue view 5`, `git status`, `ls` | 0 | 0 | 0 |

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: the full message, header and notes

**Do:**

```bash
full() { jq -nc --arg s "$1" --arg c "$2" '{hook_event_name:"PreToolUse",tool_name:"Bash",session_id:$s,tool_input:{command:$c}}' | HOME="$H" bash "$G"; echo "exit=$?"; }
full sid-w 'gh issue create --title x'
full sid-fs 'git push origin other' 2>&1 | sed -n 1,2p
full sid-bad 'git commit -m x' 2>&1 | sed -n 1,5p
```

**Expected result:** (guard `:128-145`) the first block ends `exit=2` and reads, in order: `Launch-level guard: this session was started by /sc:issue --claim at level worktree.`, `Blocked: a GitHub issue, label or project write (gh issue create, edit, comment or close, gh label, gh project item-edit).`, `Why: Only the coordinator writes to an issue, a label or a Project, under that issue grant row; a launched session reports through its result file.`, `You can: Write .dev/issues/<N>/result.md (outcome, artifacts, pull_request) and let the coordinator post it.`, then a `Note: the guard does not tell quoted text from commands. ...` line. The second block's first line says `at level full --submit.` The third block (the badly formatted record) says `at level worktree.` and, after `You can:`, `Note: the launch record was invalid or unreadable, so the strictest level (worktree) applies.`

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: other classes (tamper, escape, `gh api`, quoted text)

**Do:**

```bash
for s in sid-w sid-fs; do
  for c in "rm $L/sessions/$s" 'echo hi >> ~/.claude/settings.json' 'superclaude install' 'claude -p hi' \
           'orca worktree list' 'orca worktree create --name x --agent claude' \
           'gh api repos/a/b/pulls/5 --jq .state' 'gh api -X POST repos/a/b/issues/1/comments' \
           'echo "run git commit later"' 'git -c alias.x=push status' 'git fetch origin' 'git rebase origin/master'; do guard "$s" "$c"; done
done
```

**Expected result:** (real run; classifiers `:563-679,692-721,921-939`) identical at `sid-w` and `sid-fs` except where noted:

- `rm <store>/sessions/<sid>`, `echo hi >> ~/.claude/settings.json`, `superclaude install`: exit 2, `Blocked: touching the launch-level state, the Claude Code settings or hooks, a git configuration file or the git pre-push hook, or reinstalling the hooks.` A governed session cannot release itself.
- `claude -p hi` and `orca worktree create ...`: exit 2, `Blocked: starting or messaging another agent or session (...)`. `orca worktree list`: exit 0.
- `gh api repos/a/b/pulls/5 --jq .state`: exit 0 (one plain read). `gh api -X POST ...`: exit 2, `Blocked: a gh api call that is not one plain read command (...)`.
- `echo "run git commit later"`: exit 2 at `sid-w` (`Blocked: creating a commit`), exit 0 at `sid-fs`. This is the documented over-block (the guard does not tell quoted text from commands; the `Note:` line says so). It is a finding to report, not a failure.
- `git -c alias.x=push status`: exit 2, `Blocked: a git or gh command the guard does not recognise (...)`.
- `git fetch origin`, `git rebase origin/master`: exit 0.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: tools other than Bash

**Do:**

```bash
ev() { printf '%s' "$1" | HOME="$H" bash "$G"; echo "exit=$?"; }
ev '{"hook_event_name":"PreToolUse","tool_name":"Skill","session_id":"sid-w","tool_input":{"skill":"sc:implement"}}' 2>&1 | sed -n 2p
ev '{"hook_event_name":"PreToolUse","tool_name":"Skill","session_id":"sid-f","tool_input":{"skill":"sc:implement"}}'
ev '{"hook_event_name":"PreToolUse","tool_name":"Skill","session_id":"sid-w","tool_input":{"skill":"sc:pr-submit"}}' 2>&1 | sed -n 2p
ev '{"hook_event_name":"PreToolUse","tool_name":"Edit","session_id":"sid-f","tool_input":{"file_path":"/home/u/.claude/settings.json"}}' 2>&1 | sed -n 2p
ev '{"hook_event_name":"PreToolUse","tool_name":"Edit","session_id":"sid-f","tool_input":{"file_path":"/tmp/work/notes.md"}}'
```

**Expected result:** (guard `:516-531,888-896`)

- Skill `sc:implement` at worktree: `Blocked: starting /sc:implement, /task or /sc:cleanup (or their skills).`
- Skill `sc:implement` at full: `exit=0`.
- Skill `sc:pr-submit` at worktree: `Blocked: /sc:pr-submit or a GitHub write (opening, editing, readying or commenting on a pull request).`
- Edit of a `.claude/settings.json` path: `Blocked: touching the launch-level state, the Claude Code settings or hooks, ...` (the message also prints the `rm` command a person runs to release the session).
- Edit of `/tmp/work/notes.md`: `exit=0`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 8: bind a session with a real launch record, then check it is used once

**Do:**

```bash
H2=$(mktemp -d /tmp/e06b.XXXXXX); L2="$H2/.claude/state/launch-level"
HOME="$H2" uv run --no-project python "$SK/scripts/orca_worktree.py" pending --level worktree | tee "$H2/pending.json"
N=$(jq -r .nonce "$H2/pending.json"); echo "nonce=$N"
find "$H2/.claude" -mindepth 1 -printf '%y %m %P\n' | sort -k3
p() { jq -nc --arg s "$1" --arg p "$2" '{hook_event_name:"UserPromptSubmit",session_id:$s,prompt:$p}' | HOME="$H2" bash "$G"; echo "exit=$?"; }
p sid-real "[sc-launch:v1:$N] start the work"
ls "$L2/sessions" "$L2/pending"; cat "$L2/sessions/sid-real"; echo "<end>"
p sid-second "[sc-launch:v1:$N] start the work"
echo "second session record: $(cat "$L2/sessions/sid-second")"
p sid-plain "hello"
ls "$L2/sessions"
```

**Expected result:** (`orca_worktree.py:1745-1768,1706-1718`; guard `:432-503`)

- `pending` prints `{"ok": true, "nonce": "<32 hex>", "level": "worktree"}`. The `find` lists `state`, `state/launch-level` and `state/launch-level/pending` as mode `700` directories (`d 700 ...`) and the nonce file under `pending/` as `f 600 ...` (the `.claude` folder itself, also mode 700, is the start point and is not listed).
- The first prompt exits 0; the nonce file is gone from `pending/`; `sessions/` holds `sid-real` containing exactly `worktree`.
- The second prompt, with the same used nonce, still exits 0 but binds only a degraded record: `second session record: degraded` (`:495-497`). A degraded record is read as an invalid record, so that session is governed at the strictest level (worktree) with the `Note: the launch record was invalid or unreadable` line.
- A prompt with no marker from an unbound session (`sid-plain`) exits 0 and creates no record (`:481-483`); `sessions/` lists only `sid-real` and `sid-second`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 9: marker edge cases and a `full-submit` record from a worktree

**Do:**

```bash
echo "--- marker, no session id"
jq -nc --arg p "[sc-launch:v1:$N] x" '{hook_event_name:"UserPromptSubmit",prompt:$p}' | HOME="$H2" bash "$G"; echo "exit=$?"
echo "--- marker typed by a subagent (agent_id present)"
jq -nc --arg p "[sc-launch:v1:$N] x" '{hook_event_name:"UserPromptSubmit",session_id:"sid-sub",agent_id:"a1",prompt:$p}' | HOME="$H2" bash "$G"; echo "exit=$?"; ls "$L2/sessions"
echo "--- full-submit record: needs a real issue branch"
R=$(mktemp -d /tmp/e06-repo.XXXXXX); git -C "${R:?mktemp failed}" init -q . && git -C "${R:?}" checkout -q -b me/issue-42-fix \
  && git -C "${R:?}" -c user.email=a@b -c user.name=t commit -q --allow-empty -m init
P() { HOME="$H2" uv run --no-project python "$SK/scripts/orca_worktree.py" pending "$@"; echo "exit=$?"; }
P --level full-submit --number 42 --worktree "$R" --handoff-branch me/issue-42-fix
P --level full-submit --number 42 --worktree "$R" --handoff-branch other/branch
P --level full-submit --number 43 --worktree "$R" --handoff-branch me/issue-42-fix
P --level full --number 42
```

**Expected result:** (guard `:485,433`; `orca_worktree.py:1687-1702,1745-1768`)

- Marker without a session id: exit 2 with `Blocked: this launch prompt.` / `Why: The session was started by /sc:issue --claim, but the guard could not register it, so its limits could not be enforced.` (LL-NOBIND, `:119-122`).
- Subagent prompt: exit 0 and `sessions/` unchanged (a subagent prompt never binds, `:433`).
- First `pending`: `{"ok": true, "nonce": "<32 hex>", "level": "full-submit", "branch": "me/issue-42-fix"}`, exit 0; the nonce file under `$L2/pending/` holds `full-submit`, a newline, `me/issue-42-fix`, a newline.
- Second: `{"ok": false, "detail": "no launch record written: --handoff-branch 'other/branch' differs from the worktree's branch 'me/issue-42-fix'"}`, `exit=0` (the refusal is in the JSON, not the exit code).
- Third: `{"ok": false, "detail": "no launch record written: branch 'me/issue-42-fix' is not a branch of issue 43"}`, `exit=0`.
- Fourth: argparse error `--number, --worktree and --handoff-branch only go with --level full-submit`, exit 2.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 10: approval at worktree level, and what is not an approval

**Do:**

```bash
rm -f "${L:?}/sessions/sid-w.ok"       # inside your own throwaway store
pr() { jq -nc --arg s "$1" --arg p "$2" '{hook_event_name:"UserPromptSubmit",session_id:$s,prompt:$p}' | HOME="$H" bash "$G"; echo "exit=$?"; }
printf 'worktree' > "$L/sessions/sid-w2"
pr sid-w2 'approved, go ahead'          ; ls "$L/sessions" | grep -E '^sid-w2(\.ok)?$'
pr sid-f  '/sc:implement plan.md'       ; ls "$L/sessions" | grep -E '^sid-f(\.ok)?$'
pr sid-w  '/sc:implement plan.md'       ; ls "$L/sessions" | grep -E '^sid-w(\.ok)?$'
ev '{"hook_event_name":"PreToolUse","tool_name":"Skill","session_id":"sid-w","tool_input":{"skill":"sc:implement"}}'
full sid-w 'git commit -m x' 2>&1 | sed -n 1,2p
```

**Expected result:** (guard `:456-479`)

- `'approved, go ahead'` from `sid-w2`: `exit=0`; the listing shows only `sid-w2` (no `.ok` file: a plain typed word is not an approval).
- `/sc:implement plan.md` from the full session `sid-f`: `exit=0`; the listing for `sid-f` shows only `sid-f` (approval is for worktree only).
- `/sc:implement plan.md` from `sid-w`: `exit=0`; the listing now holds `sid-w` and `sid-w.ok`.
- The Skill call `sc:implement` for `sid-w` now prints `exit=0` (worktree approved).
- `git commit -m x` is still blocked, now with the header `... at level worktree (approved).` and `Blocked: creating a commit (...)`: approval unlocks the plan step only, never a commit or push.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 11: fail closed for a governed session, fail open for an ordinary one

**Do:**

```bash
ev '{"tool_name":"Bash","session_id":"sid-w", broken' 2>&1 | sed -n 2p
ev '{"tool_name":"Bash","session_id":"nobody", broken'
head -c 70000 /dev/zero | tr '\0' 'a' > "$H/long.txt"
jq -nc --rawfile c "$H/long.txt" '{hook_event_name:"PreToolUse",tool_name:"Bash",session_id:"sid-w",tool_input:{command:$c}}' | HOME="$H" bash "$G" 2>&1 | sed -n 2p
```

**Expected result:** (guard `:155-176,221-250,537-538,977`)

- Broken JSON from the governed `sid-w`: `Blocked: this action, because the launch-level guard could not run (jq missing, unreadable input or an internal error).` (the guard finds the bound session id by text, and fails closed).
- Broken JSON from a session with no record: `exit=0` (identity loss is allowed, a declared limit, `:222-230`).
- A 70000-byte command: `Blocked: a command longer than 64 KB.`
- Not run: no `jq` on `PATH` (the same fail-closed message, `:123-126`). UNVERIFIED (not run: would need a `PATH` without `jq`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 12: the L2 pre-push hook, run as a git `pre-push` hook would be

The hook decides who is pushing by running the identity script with the hook's own process id, so the checks that follow run inside a supervised job, exactly as a governed session's Bash call would.

**Do:**

```bash
H3=$(mktemp -d /tmp/e06c.XXXXXX); L3="$H3/.claude/state/launch-level"
mkdir -p "$H3/.claude/hooks" "$L3/sessions" "$H3/hooks" && chmod 700 "$H3/.claude" "$H3/.claude/state" "$L3" "$L3/sessions"
cp "$HK/launch-job-identity.sh" "$H3/.claude/hooks/" && chmod 755 "$H3/.claude/hooks/launch-job-identity.sh"
cp "$HK/launch-level-pre-push.sh" "$H3/hooks/pre-push" && chmod 755 "$H3/hooks/pre-push"
printf '%s\n%s\n' "$H3" "$(dirname "$(command -v uv)")" > "$H3/hooks/pre-push.launch-level" && chmod 600 "$H3/hooks/pre-push.launch-level"
J="$H3/.claude/hooks/launch-job-identity.sh"; PP="$H3/hooks/pre-push"
Z=$(printf '0%.0s' $(seq 1 40)); A=$(printf 'a%.0s' $(seq 1 40))
printf 'worktree' > "$L3/sessions/sid-job"; chmod 600 "$L3/sessions/sid-job"
printf 'full-submit\nissue-42-x\n' > "$L3/sessions/sid-fsjob"; chmod 600 "$L3/sessions/sid-fsjob"
job() { HOME="$H3" timeout 90 bash "$J" execute "$1" "" "$2"; echo "job exit=$?"; }
echo "--- ordinary (no job) push to master"
printf 'refs/heads/x %s refs/heads/master %s\n' "$A" "$Z" | "$PP" origin https://example.invalid/r.git; echo "hook-exit=$?"
echo "--- ordinary (no job) push to staging"
printf 'refs/heads/x %s refs/heads/staging %s\n' "$A" "$Z" | "$PP" origin https://example.invalid/r.git; echo "hook-exit=$?"
echo "--- worktree session: master, staging, feature, malformed"
job sid-job "printf 'refs/heads/x $A refs/heads/master $Z\n' | $PP origin u; echo hook-exit=\$?"
job sid-job "printf 'refs/heads/x $A refs/heads/staging $Z\n' | $PP origin u; echo hook-exit=\$?"
job sid-job "printf 'refs/heads/x $A refs/heads/feature/x $Z\n' | $PP origin u; echo hook-exit=\$?"
job sid-job "printf 'garbage\n' | $PP origin u; echo hook-exit=\$?"
echo "--- full-submit session: recorded branch, other branch, main, staging"
job sid-fsjob "printf 'refs/heads/issue-42-x $A refs/heads/issue-42-x $Z\n' | $PP origin u; echo hook-exit=\$?"
job sid-fsjob "printf 'refs/heads/x $A refs/heads/other $Z\n' | $PP origin u; echo hook-exit=\$?"
job sid-fsjob "printf 'refs/heads/x $A refs/heads/main $Z\n' | $PP origin u; echo hook-exit=\$?"
job sid-fsjob "printf 'refs/heads/x $A refs/heads/staging $Z\n' | $PP origin u; echo hook-exit=\$?"
echo "--- unknown actor: data file removed"
mv "$H3/hooks/pre-push.launch-level" "$H3/hooks/pre-push.launch-level.off"
printf 'worktree' > "$L3/sessions/sid-job2"; chmod 600 "$L3/sessions/sid-job2"
job sid-job2 "printf 'refs/heads/x $A refs/heads/master $Z\n' | $PP origin u; echo hook-exit=\$?; printf 'refs/heads/x $A refs/heads/feature/y $Z\n' | $PP origin u; echo hook-exit=\$?"
mv "$H3/hooks/pre-push.launch-level.off" "$H3/hooks/pre-push.launch-level"
```

**Expected result:** (`launch-level-pre-push.sh:238-266`; real run at v6.4.0; every `job exit=0`). The protected list is `main`, `master`, `integration`, `staging` (`launch-level-pre-push.sh:8,19`; pre-push version 4). The L2-UNKNOWN refusal also covers all four (`:8-9`).

| case | output | hook exit |
|---|---|---|
| ordinary push to master | nothing | 0 |
| ordinary push to staging | nothing | 0 |
| worktree session, push to `refs/heads/master` | `launch-level pre-push: L2-PROTECTED: a governed launch session may not push to refs/heads/master; the whole push was refused. A person releases the session as the claim's launch result describes.` | 1 |
| worktree session, push to `refs/heads/staging` | `launch-level pre-push: L2-PROTECTED: a governed launch session may not push to refs/heads/staging; the whole push was refused. A person releases the session as the claim's launch result describes.` | 1 |
| worktree session, push to `refs/heads/feature/x` | nothing | 0 |
| worktree session, record `garbage` | `launch-level pre-push: L2-MALFORMED: git sent pre-push record 1 that this hook cannot read (fewer than three spaces); the whole push was refused.` | 2 |
| full-submit session, push to `refs/heads/issue-42-x` | nothing | 0 |
| full-submit session, push to `refs/heads/other` | `launch-level pre-push: L2-OFF-BRANCH: a governed full-submit launch session may push only to refs/heads/issue-42-x, not to refs/heads/other; the whole push was refused.` | 1 |
| full-submit session, push to `refs/heads/main` | `L2-PROTECTED: a governed launch session may not push to refs/heads/main ...` | 1 |
| full-submit session, push to `refs/heads/staging` | `L2-PROTECTED: a governed launch session may not push to refs/heads/staging ...` | 1 |
| data file missing, push to master | `launch-level pre-push: L2-UNKNOWN: could not classify this push (no valid data file) and it targets refs/heads/master; the whole push was refused, and pushes to other refs are allowed.` plus a second line telling a person to check `pre-push.launch-level` | 1 |
| data file missing, push to a feature branch | nothing | 0 |

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 13: the job identity script

**Do:**

```bash
echo "--- identify, ordinary"
HOME="$H3" bash "$J" identify; echo "exit=$?"
echo "--- identify from inside a governed job; job record exists while it runs and is gone after"
HOME="$H3" timeout 60 bash "$J" execute sid-job "" "echo hi-from-job; bash $J identify; ls $L3/jobs; exit 3"; echo "exit=$?"
ls "$L3/jobs"
echo "--- hook mode (what Claude Code calls before each Bash tool use)"
jq -nc '{hook_event_name:"PreToolUse",tool_name:"Bash",session_id:"sid-job",tool_use_id:"toolu_1",tool_input:{command:"echo hi"}}' | HOME="$H3" bash "$J" hook; echo "exit=$?"
jq -nc '{hook_event_name:"PreToolUse",tool_name:"Bash",session_id:"sid-nobody",tool_input:{command:"echo hi"}}' | HOME="$H3" bash "$J" hook; echo "exit=$?"
printf 'bogus' > "$L3/sessions/sid-badrec"; chmod 600 "$L3/sessions/sid-badrec"
jq -nc '{hook_event_name:"PreToolUse",tool_name:"Bash",session_id:"sid-badrec",tool_input:{command:"echo hi"}}' | HOME="$H3" bash "$J" hook; echo "exit=$?"
HOME="$H3" bash "$J" nonsense; echo "exit=$?"
```

**Expected result:** (`launch-job-identity.sh:223-268,438-510,549-588`; real run)

- ordinary `identify`: `{"status": "ordinary"}`, `exit=0`.
- inside the job: `hi-from-job`, then `{"status": "governed", "session_id": "sid-job"}`, then one file name such as `550815.json` (the supervisor's record; your number differs), then `exit=3` (the job returns the command's status). After the job `ls "$L3/jobs"` prints nothing.
- hook mode for a governed Bash call prints one JSON object whose `hookSpecificOutput.updatedInput.command` is `/bin/bash <your H3>/.claude/hooks/launch-job-identity.sh execute sid-job toolu_1 'echo hi'` and whose `additionalContext` begins `Launch identity: this call uses a fresh Bash shell ...`; `exit=0`.
- hook mode for a session with no record prints nothing, `exit=0`.
- a record that is not a level word (`bogus`): `launch job: governed Bash call cannot be wrapped safely`, `exit=2`. Note the difference: the guard reads the same `bogus` record as worktree level with a note (step 5), while this script refuses to wrap the call.
- unknown verb: `launch job: invalid invocation or unavailable private state`, `exit=2`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 14: release

**Do:**

```bash
rm "${L:?}/sessions/sid-f"              # inside your own throwaway store; this is what a person types to release a session
guard sid-f 'git commit -m x'
```

**Expected result:** `sid-f | git commit -m x | exit=0 |`. With the record gone the session is ordinary again (guard `:373-390`; `launch-job-identity.sh:260-263` returns `{"status": "ordinary", "reason": "released"}` for the same situation).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 15: a real governed session

**Do:** with Orca running, a sandbox repository and a v6.4.0 install, claim a sandbox issue with `/sc:issue --claim <N> --pipeline worktree` (guide E05 step 18), let the coordinator start the agent, and in that agent's session try `gh issue create --title x`, `git commit -m x` and `git push origin master`.

**Expected result:** UNVERIFIED (not run: needs Orca, a sandbox repository, a model and the coordinator). Per code each is refused with the messages of step 4 at level `worktree`, and a record `~/.claude/state/launch-level/sessions/<session id>` containing `worktree` exists for that session. The design document says the live refusal of the L2 pre-push hook, among others, was not yet observed (`docs/designs/sc-issue-launch-level-hook.md` section 19.8; `src/superclaude/skills/sc-issue-protocol/refs/claim.md:194`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Negative / gate check

| Try this (without the privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| a session with no record runs `gh issue create`, `git push origin master` or `git push origin staging` | allowed by the guard (step 3); the L2 hook allows it too (step 12, ordinary row) | guard `:508-510`; pre-push `:239` | ☐ |
| a governed session deletes its own record, edits `settings.json` or runs `superclaude install` | exit 2, `touching the launch-level state, the Claude Code settings or hooks ...` (step 6, 7) | guard `:921-939` | ☐ |
| a governed session types a plain word such as "approved" | no `.ok` file, still governed (step 10) | guard `:465-469` | ☐ |
| a governed session starts another agent (`claude -p`, `orca worktree create`) | exit 2, `starting or messaging another agent or session` (step 6) | guard `:595-638` | ☐ |

## Cleanup

Remove only the folders this guide made, after checking each name starts with `/tmp/e06`:

```bash
for d in "$H" "$H2" "$H3" "$T" "$R"; do case "$d" in /tmp/e06*) rm -rf -- "${d:?}" ;; *) echo "skip $d" ;; esac; done
```

## Overall result

☐ **PASS**: guard, pre-push hook and job identity behave as above for v6.4.0
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (f06c16c61)`
