## T1 card excerpt

## Coverage map (Step 1B.0)

Pass 1 (labeled IDs): 0 rows. Pass 2 (inferred, quote-pinned): 10 rows. coverage_degraded: parsed-sparse (inferred 10 > parsed 0), so no Tier 1 stop.

| id | source quote (source.md) | task coverage | result |
|---|---|---|---|
| INF-001 | "at level full-submit the guard allows a push only to the branch that was recorded for the launch" (source.md:5) | Task 1 (record), Task 3(a)(b) | mapped |
| INF-002 | "denies forced staging of ignored files" (source.md:5) | Task 3(c) | mapped, bypassable (finding F2) |
| INF-003 | "no change to levels worktree and full" (source.md:5) | Constraints, Task 3 acceptance bullet 3 and 4, Task 2 | mapped |
| INF-004 | "a full-submit record without a branch must fail closed to denying the push" (source.md:12) | Task 3 acceptance bullet 2 | mapped |
| INF-005 | "keep the one-word record readable by older guard copies where possible" (source.md:12) | Constraints, Task 1 acceptance bullet 3 | mapped |
| INF-006 | "the guard stays a bash hook with no new dependency" (source.md:12) | Constraints | mapped |
| INF-007 | "edit src/ and tests/ and docs only, never stage .claude/ paths; no upstream; UV only" (source.md:12) | Constraints (UV only not restated) | mapped |
| INF-008 | "Out of scope: an allowlist of staged paths ..., any change to SUBMIT_AUTHORIZED, R38 wording" (source.md:12) | Constraints | mapped |
| INF-009 | "coordinator duty H7/H8 ... starts the agent with `pending --level <level>`" (source.md:9) | Task 4 | mapped |
| INF-010 | "designs docs/designs/sc-issue-launch-level-hook.md and sc-issue-claim-pipeline-flag.md name the one-word record" (source.md:10) | Task 4 | partial (finding F5) |

coverage_pct (parsed) = null; coverage_pct_union = 10 mapped of 10 (2 with gaps: INF-002, INF-010).

## Findings (grounded)

F1 BLOCKING (Missing). The plugin mirror of both hooks is tracked and must stay byte-identical, and the plan never updates it.
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh` and `plugins/superclaude/hooks/scripts/launch-job-identity.sh` are tracked files (git ls-files) and `cmp` shows both identical to the src copies today.
- tests/hooks/test_launch_level_guard.py:4753-4758 asserts `mirror.read_text() == HOOK.read_text()` and the stamp text. Task 3 changes the guard and bumps the stamp, so `uv run pytest tests/hooks` (Task 3 acceptance) fails until the mirror is copied. `make sync-dev` copies to `.claude/`, not to `plugins/`.
- Fix: Task 2 and Task 3 each copy their hook to the `plugins/superclaude/hooks/scripts/` mirror, and the stamp test (and its name, "carry_stamp_three") is updated to 4.

F2 BLOCKING (Decision/Safety). The forced-staging check in Task 3(c) misses abbreviated long options.
- Task 3(c) names `-f`, `--force` and clustered short options. Git accepts any unambiguous prefix of a long option. I ran `git add --forc a.env` and `git add --f b.env` on ignored files in a scratch repo: both staged them (`git ls-files` showed a.env and b.env). So `git add --f .env` passes the planned check and the goal "denies forced staging of ignored files" (source.md:5) is not met.
- Fix: FORCEADD matches `--f`, `--fo`, `--for`, `--forc`, `--force` (any non-empty prefix of `--force`), plus the existing forms; acceptance adds `git add --f .env` and `git add --forc .env`.

F3 MEDIUM. Task 2 tells the implementer to size "the read limit at line 151". Line 151 is `data = os.read(fd, limit + 1)` where `limit` is the shared constant `LIMIT = 65536` (launch-job-identity.sh:71, :142) used for every state file; only the check at line 183 needs to change. "No larger" would push someone to lower a shared limit.

F4 MEDIUM. Unnamed dependents of the one-word record: tests/hooks/test_launch_level_guard.py:166 (`_pending` helper docstring and writer), src/superclaude/cli/issue_pipeline/brief.py:161 (comment on `pending`), docs/designs/issue-pipeline-guard-g2.md:18 and docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:264,1442 (describe the pending record). Task 4 updates only two design docs, so these drift.

F5 MEDIUM. Task 3 does not say where FORCEADD is detected. The `add` verb sits in the no-op list of the G3 subcommand table (launch-level-guard.sh:727), command position only; the new class must be added in that table, the class loop (line 809) and the table (lines 811-829), because the default arm `*) ll_deny LL-BROKEN` (line 828) would otherwise fire on an unlisted class. The plan names the loop for PUSHBR but not for FORCEADD.

F6 NOTE. Task 4 depends only on Task 1; the contract's H7 `--branch` instruction is only safe once the guard (Task 3) reads the record, so it should also depend on Task 3 (an older guard degrades the whole session to worktree, which is strict but loses the grant).

## Grounding verified this run

- Record read: launch-level-guard.sh:266 and :306 (`read -r -N 13`), level case :268-273.
- Canonical push regex and PROTECTED: launch-level-guard.sh:739-743; PUSHFORM for non-canonical push: :745.
- Class loop and table: :809-830. FS allows SUBMIT, COMMIT, PUSH, SKILL (:813).
- Identity hook: LEVELS :74, check :183.
- orca_worktree.py: publish_pending :1664, cmd_pending :1691, cmd_launch :1952 (record at :1997), `pending` --level choices :2130.
- Pins of the guard stamp: tests/hooks/test_launch_level_guard.py:265, :4756-4758; tests/skills/test_issue_orca_worktree.py:1392, :2156-2164, :2319-2322; GUARD_VERSION_LINE orca_worktree.py:1015.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-03T12:15Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-771-a5 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-771-a5 (shell hooks are not indexed: use Read/Grep for them)

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### .dev/tasks/to-do/TASK-WF-issue771FollowUp-20261203-121409/source.md:1-14

```markdown
Issue 771 follow-up: bind the full-submit launch-level grant to the approved branch and block forced staging

Context: PR 1125 (merged, issue 771 amendment A5) turned SUBMIT_AUTHORIZED on, so the coordinator can start level full-submit agents. Codex's security review (P2, comment 4782991563 on PR 1125, https://github.com/IronbellyOrg/IronClaude/pull/1125) found, and I verified in the code, that the launch-level guard src/superclaude/hooks/scripts/launch-level-guard.sh authorizes at level FS every commit and any canonical `git push [-u] origin <branch>` to any branch except master, main and integration (the case at lines 736-746 sets PROTECTED only for those three names; lines 808-820 allow SUBMIT/COMMIT/PUSH at FS). A launched agent that reads a hostile issue could publish off-scope content to an attacker-chosen branch, or run `git add -f .env` and commit it. Git verbs add, checkout, branch, commit are all allowed at FS (the G3 subcommand table, around lines 700-735), so binding to the current branch name alone is not enough: the agent can create another branch first.

Goal: at level full-submit the guard allows a push only to the branch that was recorded for the launch, and denies forced staging of ignored files, with no change to levels worktree and full.

Known facts to ground the plan in (verify each in the code before a task names it):
- The binding record: pending/<nonce> holds one word (worktree, full or full-submit), written by publish_pending and cmd_pending in src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py (about lines 1664-1700 and 1988-2020); the guard moves it to sessions/<sid> on the first prompt carrying [sc-launch:v1:<nonce>] (ll_publish, ll_link_take, around lines 290-345) and reads it back with `read -r -N 13` (lines 262-275); src/superclaude/hooks/scripts/launch-job-identity.sh (LEVELS at line 74) also reads the word.
- The handoff record already stores the approved branch (the `branch` field of handoff-create; coordinator duty H7/H8 in src/superclaude/core/WORKER-CONTRACT.md starts the agent with `pending --level <level>` then the brief).
- Tests: tests/hooks/test_launch_level_guard.py, test_launch_job_identity.py, test_launch_level_guard_worker.py, tests/skills/test_issue_orca_worktree.py, tests/issue_pipeline tests; designs docs/designs/sc-issue-launch-level-hook.md and sc-issue-claim-pipeline-flag.md name the one-word record.

Constraints: keep the one-word record readable by older guard copies where possible (a record with no branch keeps today's behaviour for worktree and full; a full-submit record without a branch must fail closed to denying the push); the guard stays a bash hook with no new dependency; no change to levels worktree and full; edit src/ and tests/ and docs only, never stage .claude/ paths; no upstream (SuperClaude-Org) interaction; UV only. Out of scope: an allowlist of staged paths beyond denying `git add -f`/`--force`, any change to SUBMIT_AUTHORIZED, R38 wording (issue 774).

Owner instruction 2026-12-03: "Just create branch and fix issue here" (branch ironbelly/issue-771-guard, worktree issue-771-a5).
```

### .dev/tasks/to-do/TASK-WF-issue771FollowUp-20261203-121409/TASK-WF-issue771FollowUp-20261203-121409.md:1-75

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issue771FollowUp-20261203-121409
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Bind the full-submit launch-level grant to the approved branch and block forced staging

Source: ./source.md
Goal: A launched agent at level `full-submit` can push only to the branch recorded for its launch and cannot stage ignored files with `git add -f`, while levels `worktree` and `full` behave exactly as before.

## Constraints

- Levels `worktree` and `full` change in no way: same record word, same decisions, same messages.
- The guard stays a bash hook with no new dependency. A `full-submit` record that holds no branch (an old one-word record) denies the push and still lets every other action behave as today.
- A record that older guard copies cannot read must degrade to the strictest level (`worktree`), never to a looser one.
- Branch values are validated: only `A-Z a-z 0-9 . _ / -`, starting with a letter, digit or `_`, at most 200 characters, never `master`, `main` or `integration`.
- Edit `src/`, `tests/` and `docs/` only. Installed texts name no `src/superclaude/` path. No SuperClaude-Org interaction. R38 wording belongs to issue 774. Do not change `SUBMIT_AUTHORIZED`.
- The L2 pre-push hook (`launch-level-pre-push.sh`) is not changed.

## Phase 1: Record the approved branch

## Task 1: Write the branch into the launch record

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: change `publish_pending(word)` (line 1664) to `publish_pending(word, branch=None)`; with a branch it writes the two lines `<word>` and `branch=<branch>` (each newline-terminated), without one it writes the bare word as today. Add `--branch` to the `pending` subcommand (lines 2124-2132); for `--level full-submit` it is required and validated by the branch rule of the Constraints, and any other level with `--branch` is refused; a refusal prints `{"ok": false, "detail": ...}` and writes no record. In `cmd_launch` (line 1952, record written at line 1997) read the worktree's branch with `git -C <worktree> symbolic-ref --short HEAD` and pass it when `word` is `full-submit`; when the branch cannot be read or fails validation, finish with a failed launch result and no record.

Acceptance criteria:
- `pending --level full-submit --branch ironbelly/issue-9` writes `pending/<nonce>` holding exactly `full-submit\nbranch=ironbelly/issue-9\n` (mode 0600), and prints the nonce as before.
- `pending --level full-submit` without `--branch`, a branch of `main`, a branch with a space or `..`, and `--level full --branch x` are refused with `ok: false` and no file is created.
- `pending --level worktree` and `pending --level full` still write the bare word.
- The manual `launch --submit` path writes the two-line record with the worktree's branch, and a launch whose branch cannot be read fails with no record and no agent.
- `uv run pytest tests/skills/test_issue_orca_worktree.py -q` passes with new tests for each case above.

## Task 2: Accept the two-line record in the identity hook

Depends on: Task 1

In `src/superclaude/hooks/scripts/launch-job-identity.sh` change the record check at line 183 so that a record is valid when it is one of the three words (with an optional newline) as today, or exactly `full-submit\nbranch=<branch>\n` with the branch rule of the Constraints; anything else stays invalid. The read limit at line 151 must be large enough for the longest valid two-line record and no larger.

Acceptance criteria:
- `tests/hooks/test_launch_job_identity.py` (line 213 parametrizes the record forms) passes with new cases: the two-line form is valid, a branch of `main`, a missing `branch=` key, a third line and a two-line record for `worktree` or `full` are invalid.
- `uv run pytest tests/hooks/test_launch_job_identity.py tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_guard_with_identity.py -q` passes.

## Phase 2: The guard enforces the branch

## Task 3: Bind the push and block forced staging in the guard

Depends on: Task 2

In `src/superclaude/hooks/scripts/launch-level-guard.sh`: (a) read the session record whole (bounded) instead of `read -r -N 13` at lines 262-275 and in `ll_link_take` (lines 300-315): the level is the first line, valid exactly as today; a second line `branch=<valid branch>` is accepted only for `full-submit` and sets `LL_BR`; any other content keeps the existing fallback (worktree with the state note). (b) In the canonical push check (lines 736-746) at level FS, a destination different from `LL_BR`, or any destination when `LL_BR` is empty, adds the class `PUSHBR`; at the final table (lines 809-830) `PUSHBR:FS` is denied with a new message `LL-PUSH-BRANCH` (blocked: a push to a branch other than the one recorded for this launch; why: the grant covers only that branch; you can: push the recorded branch by name) and is listed in the class loop; PUSHBR never arises at W, WA or F. (c) A new class `FORCEADD` for `git add` with `-f`, `--force` or a clustered short option containing `f` (for example `-fA`, `-Af`) at level FS, denied with a new message `LL-FORCE-ADD` (blocked: staging ignored files with git add -f; why: ignored files can hold secrets; you can: stage the files by name without -f, or ask the person); at W, WA and F nothing changes. (d) Bump the header line 10 to `launch-level-guard-version: 4`, `GUARD_VERSION_LINE` at `orca_worktree.py:1015`, and every pin of that line in `tests/hooks/test_launch_level_guard.py` (lines 265, 4756-4758) and `tests/skills/test_issue_orca_worktree.py` (lines 1392, 2156-2164 and 2319-2322, with their expected text).

Acceptance criteria:
- With a bound FS session whose record names `ironbelly/issue-9`: `git push origin ironbelly/issue-9` and `git push -u origin ironbelly/issue-9:ironbelly/issue-9` are allowed; `git push origin attacker`, `git push origin HEAD:other` and `git push origin ironbelly/issue-9:other` are denied (the last two by `LL-PUSH-BRANCH`); a push to `main` is still denied as protected.
- With a bound FS session whose record is the bare word `full-submit`, every push is denied by `LL-PUSH-BRANCH` and commits are allowed as today.
- `git add -f .env`, `git add --force .env`, `git add -fA` and `git add -Af` are denied at FS; plain `git add path` is allowed at FS; the same `git add -f` at worktree and full gives the same decision as before this change.
- A record `full\nbranch=x\n` and a record `full-submit\nbranch=main\n` degrade to worktree with the state note.
- `uv run pytest tests/hooks tests/skills/test_issue_orca_worktree.py -q` passes with new guard tests for each case above and the version 4 pins.

## Phase 3: Coordinator and design text

## Task 4: Pass the branch from the coordinator and update the design

Depends on: Task 1

In `src/superclaude/core/WORKER-CONTRACT.md` step H7 (line 406) change the sentence "Run `pending --level <level>` once and keep its nonce" so that for level `full-submit` the call is `pending --level full-submit --branch <the handoff's branch>`; the branch is the `branch` field of the handoff record (H1 and H2 already hold it), and the other levels keep `pending --level <level>`. Update the record sections of `docs/designs/sc-issue-launch-level-hook.md` (the one-word record, the push rule and the message table) and `docs/designs/sc-issue-claim-pipeline-flag.md` (rows IR-1, LA-2 and D5) so that they describe the optional second line, the branch binding and the two new messages.

Acceptance criteria:
- `WORKER-CONTRACT.md` H7 names `--branch` for level `full-submit` and no other level; it contains no `src/superclaude` path.
- A pin in `tests/skills/test_worker_contract.py` (beside the existing H7 pins) checks the `--branch` sentence and a mutation that removes it fails; `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_issue_handoff_agreement.py -q` passes.
- The two design files no longer say the record is one word without mentioning the full-submit branch line, and `make lint`, `make sync-dev` and `make verify-sync` pass.
```

### src/superclaude/hooks/scripts/launch-level-guard.sh:258-273

```bash
# A valid id with a record (of any file kind) is positively governed. Its level
# is exactly one allowed word plus an optional newline; anything else is
# worktree with the LL-STATE note; .ok at worktree gives worktree (approved).
if [ -n "$LL_SID" ] && { [ -e "$LL_STORE/sessions/$LL_SID" ] || [ -L "$LL_STORE/sessions/$LL_SID" ]; }; then
    LL_GOVERNED=1
    LL_FILE="$LL_STORE/sessions/$LL_SID"
    LL_REC=
    if [ -f "$LL_FILE" ] && [ ! -L "$LL_FILE" ] && [ -r "$LL_FILE" ]; then
        IFS= read -r -N 13 LL_REC <"$LL_FILE"
    fi
    case $LL_REC in
    worktree | worktree$'\n') LL_LEVEL=W ;;
    full | full$'\n') LL_LEVEL=F ;;
    full-submit | full-submit$'\n') LL_LEVEL=FS ;;
    *) LL_LEVEL=W LL_NOTE_STATE=1 ;;
    esac
```

### src/superclaude/hooks/scripts/launch-level-guard.sh:303-317

```bash
ll_link_take() {
    local w=
    { [ -f "$LL_TAKE" ] && [ ! -L "$LL_TAKE" ]; } || return 0
    { IFS= read -r -N 13 w <"$LL_TAKE"; } 2>/dev/null
    case $w in
    worktree | full | full-submit | worktree$'\n' | full$'\n' | full-submit$'\n')
        ln -- "$LL_TAKE" "$LL_SESS/$LL_SID" 2>/dev/null ;;
    *) ll_publish degraded ;;
    esac
    # Drop the taken record only once a binding exists, so a failed link never loses it.
    if [ -e "$LL_SESS/$LL_SID" ] || [ -L "$LL_SESS/$LL_SID" ]; then
        rm -f -- "$LL_TAKE" 2>/dev/null
    fi
    return 0
}
```

### src/superclaude/hooks/scripts/launch-level-guard.sh:716-747

```bash
                        # G3: the subcommand table, command position only.
                        LL_NX=${ws[LL_SI + 1]:-}
                        case $LL_S in
                        '') [ "$LL_HV" = 1 ] || [ "$LL_LV" = '$' ] || LL_CLASSES+='UNKNOWN ' ;;
                        commit | cherry-pick | revert | am | commit-tree) LL_CLASSES+='COMMIT ' ;;
                        update-ref)
                            for ((j = LL_SI + 1; j < ${#ws[@]}; j++)); do
                                case ${ws[j]} in HEAD | --stdin | refs/heads/*) LL_CLASSES+='COMMIT ' && break ;; esac
                            done ;;
                        merge | pull) LL_CLASSES+='MERGE ' ;;
                        push) LL_CLASSES+='PUSH ' ;;
                        add | apply | bisect | blame | branch | cat-file | check-attr | check-ignore | check-ref-format | checkout | clean | count-objects | describe | diff | diff-files | diff-index | diff-tree | fetch | for-each-ref | format-patch | fsck | gc | grep | hash-object | help | log | ls-files | ls-remote | ls-tree | merge-base | merge-tree | mv | name-rev | range-diff | read-tree | rebase | reflog | reset | restore | rev-list | rev-parse | rm | shortlog | show | show-branch | show-ref | stash | status | switch | tag | var | version | whatchanged | write-tree) ;;
                        remote) case $LL_NX in '' | -v | --verbose | get-url | show) ;; *) LL_CLASSES+='UNKNOWN ' ;; esac ;;
                        config) case $LL_NX in --get | --get-all | --get-regexp | --list | -l | get | list) ;; *) LL_CLASSES+='UNKNOWN ' ;; esac ;;
                        worktree) [ "$LL_NX" = list ] || LL_CLASSES+='UNKNOWN ' ;;
                        *) LL_CLASSES+='UNKNOWN ' ;;
                        esac
                    done
                    [ "$LL_SGH" = 1 ] || LL_CLASSES+=$LL_H5 # H5 only where no gh word is
                done
                # Canonical push (FR-L-33, FR-L-34): only one plain git push to origin passes.
                case $LL_CLASSES in
                *' PUSH '*)
                    LL_RE='^[[:space:]]*git push( (-u|--set-upstream))? origin ([A-Za-z0-9_][A-Za-z0-9._/-]*)(:([A-Za-z0-9_][A-Za-z0-9._/-]*))?[[:space:]]*$'
                    if [[ $cmd =~ $LL_RE ]]; then
                        LL_D=${BASH_REMATCH[5]:-${BASH_REMATCH[3]}}
                        case $LL_D in refs/heads/*) LL_D=${LL_D#refs/heads/} ;; heads/*) LL_D=${LL_D#heads/} ;; esac
                        case $LL_D in master | main | integration) LL_CLASSES+='PROTECTED ' ;; HEAD) LL_CLASSES+='PUSHFORM ' ;; esac
                    else
                        LL_CLASSES+='PUSHFORM '
                    fi ;;
                esac
```

### src/superclaude/hooks/scripts/launch-level-guard.sh:807-830

```bash
    # 9. One case on CLASS:LEVEL, taken in message precedence; any blocked class
    # blocks the call with the first blocked class's message.
    for LL_C in BIG TAMPER MERGE GHWRITE ISSUE PROTECTED ESCAPE MCP UNKNOWN SUBMIT REPO PUSH PUSHFORM COMMIT TURN IMPL SKILL; do
        case $LL_CLASSES in *" $LL_C "*) ;; *) continue ;; esac
        case $LL_C:$LL_LEVEL in
        IMPL:WA | IMPL:F | IMPL:FS | TURN:WA | TURN:F | TURN:FS) ;;
        SUBMIT:FS | COMMIT:FS | PUSH:FS | SKILL:FS) ;;
        IMPL:W | TURN:W) ll_deny "LL-$LL_C" ;;
        SUBMIT:W | SUBMIT:WA | SUBMIT:F | COMMIT:W | COMMIT:WA | COMMIT:F) ll_deny "LL-$LL_C" ;;
        PUSH:W | PUSH:WA | PUSH:F | SKILL:W | SKILL:WA | SKILL:F) ll_deny "LL-$LL_C" ;;
        REPO:W | REPO:WA | REPO:F | REPO:FS) ll_deny LL-REPO ;;
        PUSHFORM:W | PUSHFORM:WA | PUSHFORM:F | PUSHFORM:FS) ll_deny LL-PUSH-FORM ;;
        PROTECTED:W | PROTECTED:WA | PROTECTED:F | PROTECTED:FS) ll_deny LL-PROTECTED ;;
        MERGE:W | MERGE:WA | MERGE:F | MERGE:FS) ll_deny LL-MERGE ;;
        GHWRITE:W | GHWRITE:WA | GHWRITE:F | GHWRITE:FS) ll_deny LL-GH-WRITE ;;
        ISSUE:W | ISSUE:WA | ISSUE:F | ISSUE:FS) ll_deny LL-ISSUE ;;
        UNKNOWN:W | UNKNOWN:WA | UNKNOWN:F | UNKNOWN:FS) ll_deny LL-UNKNOWN ;;
        MCP:W | MCP:WA | MCP:F | MCP:FS) ll_deny LL-MCP ;;
        ESCAPE:W | ESCAPE:WA | ESCAPE:F | ESCAPE:FS) ll_deny LL-ESCAPE ;;
        TAMPER:W | TAMPER:WA | TAMPER:F | TAMPER:FS) ll_deny LL-TAMPER ;;
        BIG:W | BIG:WA | BIG:F | BIG:FS) ll_deny LL-BIG ;;
        *) ll_deny LL-BROKEN ;;
        esac
    done
```

### src/superclaude/hooks/scripts/launch-job-identity.sh:177-186

```python
def governed(root, sid):
    if not valid_id(sid):
        raise ValueError('invalid session')
    fd = subdir(root, 'sessions')
    try:
        data = read_file(fd, sid)
        if data not in LEVELS and not (data.endswith(b'\n') and data[:-1] in LEVELS):
            raise ValueError('invalid level')
    finally:
        os.close(fd)
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1664-1699

```python
def publish_pending(word: str) -> tuple[str, Path]:
    """Write ``pending/<nonce>`` (mode 0600, directories 0700); return nonce, path."""
    base = home_dir()
    for part in PENDING_PARTS:
        base = base / part
        if base.is_symlink():
            raise OSError(f"{base} is a symlink")
        if not base.exists():
            os.mkdir(base, 0o700)
            os.chmod(base, 0o700)
        elif not base.is_dir():
            raise OSError(f"{base} is not a directory")
        elif part != PENDING_PARTS[0]:
            os.chmod(base, 0o700)
    nonce = secrets.token_hex(16)
    tmp = base / f".tmp-{nonce}"
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as handle:
            handle.write(word)
        os.replace(tmp, base / nonce)
    except OSError:
        tmp.unlink(missing_ok=True)
        raise
    return nonce, base / nonce


def cmd_pending(args: argparse.Namespace) -> int:
    """Write one ``pending/<nonce>`` record for a coordinator-started worker (G2)."""
    try:
        nonce, _path = publish_pending(args.level)
    except OSError as exc:
        return emit(
            {"ok": False, "detail": f"could not write the launch record: {exc}"}
        )
    return emit({"ok": True, "nonce": nonce, "level": args.level})
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1987-2011

```python
    # Order: the already-launched and stale-prompt checks above come first, the
    # enforcement helper next, and only then publish_pending, so a refusal leaves
    # no launch record and starts no agent.
    refused, (l2, l2_reason), l2_notes = check_enforcement(wt)
    if refused:
        return finish(refused)
    hook = "installed"
    notes: list[tuple[str, str]] = []
    word = "full-submit" if args.submit else args.level
    try:
        nonce, pending = publish_pending(word)
        # The guard keeps the bound session file as a hard link of this record, so
        # its inode number picks this launch's session file out of the sessions folder.
        try:
            inode: int | None = pending.stat().st_ino
        except OSError:
            inode = None
    except OSError as exc:
        return finish(
            launch_result(
                "failed",
                [(failed, f"could not write the launch record: {exc}")],
                enforcement_hook=hook,
            )
        )
```

### tests/hooks/test_launch_level_guard.py:4753-4758

```python
def test_the_guard_and_its_mirror_carry_stamp_three_and_agree():
    mirror = ROOT / "plugins/superclaude/hooks/scripts/launch-level-guard.sh"
    assert mirror.read_text() == HOOK.read_text()
    assert "# launch-level-guard-version: 3" in HOOK.read_text().splitlines()[:10]
    assert "# launch-level-guard-version: 1" not in HOOK.read_text().splitlines()[:10]
    assert "# launch-level-guard-version: 2" not in HOOK.read_text().splitlines()[:10]
```


## Coverage slice


Pass 1 (labeled IDs): 0 rows. Pass 2 (inferred, quote-pinned): 10 rows. coverage_degraded: parsed-sparse (inferred 10 > parsed 0), so no Tier 1 stop.

| id | source quote (source.md) | task coverage | result |
|---|---|---|---|
| INF-001 | "at level full-submit the guard allows a push only to the branch that was recorded for the launch" (source.md:5) | Task 1 (record), Task 3(a)(b) | mapped |
| INF-002 | "denies forced staging of ignored files" (source.md:5) | Task 3(c) | mapped, bypassable (finding F2) |
| INF-003 | "no change to levels worktree and full" (source.md:5) | Constraints, Task 3 acceptance bullet 3 and 4, Task 2 | mapped |
| INF-004 | "a full-submit record without a branch must fail closed to denying the push" (source.md:12) | Task 3 acceptance bullet 2 | mapped |
| INF-005 | "keep the one-word record readable by older guard copies where possible" (source.md:12) | Constraints, Task 1 acceptance bullet 3 | mapped |
| INF-006 | "the guard stays a bash hook with no new dependency" (source.md:12) | Constraints | mapped |
| INF-007 | "edit src/ and tests/ and docs only, never stage .claude/ paths; no upstream; UV only" (source.md:12) | Constraints (UV only not restated) | mapped |
| INF-008 | "Out of scope: an allowlist of staged paths ..., any change to SUBMIT_AUTHORIZED, R38 wording" (source.md:12) | Constraints | mapped |
| INF-009 | "coordinator duty H7/H8 ... starts the agent with `pending --level <level>`" (source.md:9) | Task 4 | mapped |
| INF-010 | "designs docs/designs/sc-issue-launch-level-hook.md and sc-issue-claim-pipeline-flag.md name the one-word record" (source.md:10) | Task 4 | partial (finding F5) |

coverage_pct (parsed) = null; coverage_pct_union = 10 mapped of 10 (2 with gaps: INF-002, INF-010).
