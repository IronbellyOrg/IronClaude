# Sysop E2E Test Guide - `issue-pipeline` (the approval core) (`v6.4.0`)

Anchor: v6.4.0 (tag f06c16c61, `superclaude --version` prints 6.4.0)

Supersedes: `docs/testing/master-51f0c9a1/sysop/E04-issue-pipeline.md` (anchor 51f0c9a1). That guide stays as a historical record. What changed since it was written: nothing in the command group. `src/superclaude/cli/issue_pipeline/` has no diff between the anchor and v6.4.0 (`git diff 51f0c9a13..v6.4.0 -- src/superclaude/cli/issue_pipeline` prints nothing), the `--help` still lists the same 20 subcommands in the same order, and all thirteen Tier B steps were run again on 15 December 2026 with the output unchanged. Only the version lines and the `WORKER-CONTRACT.md` line numbers moved (the "Issue pipeline duties" heading moved from line 424 to line 438, 14 lines lower). The command group `superclaude issue-pipeline` has 20 subcommands (the real `--help` lists the 20 below).

- **Capability:** the approval core that a project's coordinator (the one long-running agent session per repository, see `src/superclaude/core/WORKER-CONTRACT.md`) uses to run a watcher-claimed issue: it reserves a start so a worker is never started twice (adoption row), records that a person approved one exact plan (approval row), hashes plan files, checks next-step files and the "route floor", keeps the claim's handoff record, releases a bound worker session, records the owner's order to publish a plan that failed review, and writes the run result and Project Status back to GitHub. Every verb prints a closed word or a small JSON object, never GitHub or file text.
- **Audience:** system operator / administrator (the coordinator's owner)
- **Gate:** the group is operator-only because several of its verbs write for the whole project and are meant for the coordinator alone. `complete` and `advance` write to GitHub ("coordinator only", "Run it only under the issue's grant row", `src/superclaude/cli/issue_pipeline/cli.py:593-597,629-633`); `publish-ok` is "coordinator only" (`cli.py:480`) and `release-worker` is what the coordinator runs after it recorded a plan approval (`src/superclaude/cli/issue_pipeline/release.py:3-13`). A worker session never runs them: the launch-level guard refuses these verbs for a bound worker by a text pattern that is best effort, and the grant-row rule is the control (`src/superclaude/core/WORKER-CONTRACT.md:470,484`; the guard itself is outside this guide: `UNVERIFIED (not run: needs a bound worker session)`). Inside the group, a plan approval cannot be recorded before the issue is adopted (`record-create` refuses with `refused:no-adoption`, `src/superclaude/cli/issue_pipeline/approval_record.py:337-338`), and a start is never repeated (`adopt-create` refuses a second time, `approval_record.py:235-253`). A grant row is recorded from the person's confirmation as WC-3 of the contract defines it (`WORKER-CONTRACT.md:486`).
- **Source of truth:** `src/superclaude/cli/issue_pipeline/cli.py:38-1165`; `approval_record.py:37-573`; `plan_hash.py:24-90`; `approval_line.py:18-62`; `stage_steps.py:14-172`; `route_floor.py:23-317`; `handoff.py:38-106,413,581`; `release.py:27-108`; `complete.py:54-241,393-425,517-540`; `discover.py:370-416`; `src/superclaude/core/WORKER-CONTRACT.md:438-486` ("Issue pipeline duties"); real `--help` and the runs below
- **Est. time:** Tier A: 2 minutes. Tier B: 40 to 50 minutes. Tier C: depends on your GitHub setup (optional).

## What each tier needs

| Tier | Needs | Writes | Status of the expected results |
|---|---|---|---|
| A (Step 1) | `superclaude` on your `PATH` | nothing | run for real against v6.4.0 on 15 December 2026 |
| B (Steps 2 to 13) | Linux, `bash` and `superclaude`; no network | files under `/tmp/e04` only; `HOME` is `/tmp/e04/home` in every command | run for real against v6.4.0 on 15 December 2026; every output below was seen. No GitHub call, no Orca call |
| C (Step 14) | a GitHub login, the repository's watcher configuration, a Project | GitHub (a comment and a Project Status) | `UNVERIFIED (not run: needs GitHub access)` |

## Preconditions

- IronClaude v6.4.0 installed (tag `f06c16c61`): `superclaude --version` prints `SuperClaude, version 6.4.0`, and `superclaude issue-pipeline --help` lists the 20 subcommands of Step 1. Check the version first: on the host where this guide was run the `superclaude` on `PATH` (`/usr/local/bin/superclaude`) still printed `SuperClaude, version 6.1.0`, so the run used the checkout's own `.venv/bin/superclaude` as `SC` (Step 2 takes `SC` from `command -v superclaude`; set `SC` by hand before Step 2 if yours is older than 6.4.0).
- `/tmp/e04` does not exist (`[ ! -e /tmp/e04 ] && echo OK` prints `OK`).
- **Privilege/gate satisfied.** Tier B needs no privilege and no grant row: it uses only local files under `/tmp/e04`, and the verbs that write to GitHub (`complete`, `advance`) are run only with arguments they refuse before any GitHub call (Step 13). Tier C needs the coordinator's authority.
- **Safety.**
  - Every Tier B command runs through `ip` (Step 2), which sets `HOME=/tmp/e04/home`, so `~/.claude`, `~/.config/superclaude` and `~/.claude/state/launch-level` are never touched. Only the default of `publish-ok` and `release-worker` is the real launch-level store `~/.claude/state/launch-level` (`release.py:40-41`, `cli.py:468`): this guide always passes `--store /tmp/e04/store`.
  - Never run `complete` or `advance` with arguments that pass their checks: they post a comment and move a Project Status on GitHub. Step 13 uses only arguments that are refused first (`complete.py:221-241,410-424`; `advance`, `complete.py:530-534`).
  - Never run `stage-status`, `claim-status`, `complete` or `advance` against a real issue as part of this guide.

## What you're verifying

- The group has the 20 subcommands of Step 1, and `route-floor` is a subgroup with one verb, `check` (`cli.py:1109-1114`).
- Refusals are closed words: `refused:<reason>` with exit 1 (`_EXIT_REFUSED`), a configuration problem is exit 2 (`_EXIT_CONFIG`), and a held lock prints `lock-held, retry` and exits 75 (`cli.py:38-54`).
- `init` creates the approvals folder with mode 0700 and its `lock` with mode 0600, and is safe to repeat (`approval_record.py:81-98`).
- `plan-hash` gives one SHA-256 over a named list of plan files, sorted by name, and refuses every unsafe name (`plan_hash.py:24-90`).
- `check-approval` accepts only the long approval line with the right record id and hash (`approval_line.py:18-62`).
- The adoption row (`reserved`, `started`, `uncertain`) stops a second start, and the approval row (`recorded`, `instructed`, `acked`, `revoked`) moves only forward, except `revoked` (`approval_record.py:44-46,235-298,545-572`).
- `steps-check` and `route-floor check` judge a `next-steps.md` offline (`stage_steps.py:121-172`; `route_floor.py:285-317`).
- `handoff-create`, `handoff-show` and `handoff-mark` keep the claim's handoff record, refuse a bad one and refuse a ready handoff that breaks the route floor (`cli.py:194-373`).
- `publish-ok` and `release-worker` write only into the store you name and refuse bad input (`approval_record.py:476-542`; `release.py:65-108`).
- `claim-status`, `stage-status` and `pending-list` refuse a missing or mismatched configuration before any GitHub call (`cli.py:890-904,978-995,1070-1082`).

---

## Steps

### Tier A - the command surface (read-only)

#### Step 1 - The group lists 20 subcommands `[FREE]`

**Do:**

```bash
superclaude issue-pipeline --help | sed -n '/^Commands:/,$p'
```

**Expected result:** twenty names, in this order (real output at v6.4.0; the group is defined at `cli.py:65-67`). The descriptions are cut to your terminal width:

```text
Commands:
  adopt-create    Reserve (issue, stage); only a `created` result may...
  adopt-mark      Mark the adoption row `started` (with the Dispatch id)...
  advance         Move the Status one allowed step, only from the...
  check-approval  Print ok or a closed refusal for the approval LINE...
  claim-status    Print the claim-time approval, assignee, labels, edits...
  complete        Post the run's result comment and, for `succeeded`,...
  handoff-create  Write the handoff record of ISSUE_DIR (the claim's...
  handoff-mark    Move one handoff record forward and/or write its closed...
  handoff-show    Print every handoff record of ISSUE_DIR with its...
  init            Create the approvals directory (0700) and its lock file...
  pending-list    Read-only: list the unadopted level-none claims and the...
  plan-hash       Print the ordered plan file list and the plan hash of...
  publish-ok      Record the owner's order to publish a failed plan, or...
  record-create   Create the approval row, or append evidence to the...
  record-mark     Move the approval row forward (`instructed`, `acked`)...
  record-show     Print the approval row.
  release-worker  Release a bound worker's session once a live approval...
  route-floor     The route floor: brainstorm and design come before the...
  stage-status    Print the plan-stage status of ISSUE as closed keys;...
  steps-check     Print `ok sha256=<hex>` of the checked bytes, or...
```

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

### Tier B - the approval core on local files (no GitHub, no Orca)

#### Step 2 - Build the fixture and the helper `[LOCAL-WRITE]`

**Do:**

```bash
SC="$(command -v superclaude)"; [ -n "$SC" ] || { echo "superclaude is not on PATH"; false; }
[ ! -e /tmp/e04 ] || { echo "/tmp/e04 exists: run Cleanup first"; false; }
mkdir -p /tmp/e04/home /tmp/e04/plan /tmp/e04/worktree /tmp/e04/wts && chmod 700 /tmp/e04
printf 'SC=%q\n' "$SC" > /tmp/e04/e4.sh
cat >> /tmp/e04/e4.sh <<'EOF'
ip() {  # ip <subcommand> [options]: issue-pipeline with a throwaway HOME
  HOME=/tmp/e04/home "$SC" issue-pipeline "$@"
}
EOF
source /tmp/e04/e4.sh
printf 'Plan A\n' > /tmp/e04/plan/plan.md
printf 'Tasks\n' > /tmp/e04/plan/tasks.md
ip --help | sed -n '/^Commands:/,$p' | tail -n +2 | wc -l
```

**Expected result:** `20`. Nothing else is printed.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 3 - `init` creates the approvals folder, and is safe to repeat `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
ip init /tmp/e04/appr; echo "exit=$?"
stat -c '%a %n' /tmp/e04/appr /tmp/e04/appr/lock
ip init /tmp/e04/appr; echo "again exit=$?"
```

**Expected result:** (`init_command`, `cli.py:105-114`; `init_dir`, `approval_record.py:81-98`)

```text
ok
exit=0
700 /tmp/e04/appr
600 /tmp/e04/appr/lock
ok
again exit=0
```

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 4 - `plan-hash`: one hash over named files, and every unsafe name refused `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
ip plan-hash /tmp/e04/plan plan.md; echo "exit=$?"
ip plan-hash /tmp/e04/plan tasks.md plan.md; echo "exit=$?"
ip plan-hash /tmp/e04/plan; echo "exit=$?"
ip plan-hash /tmp/e04/plan /etc/passwd; echo "exit=$?"
ip plan-hash /tmp/e04/plan ../x; echo "exit=$?"
ip plan-hash /tmp/e04/plan nofile.md; echo "exit=$?"
ip plan-hash /tmp/e04/plan plan.md plan.md; echo "exit=$?"
ln -s plan.md /tmp/e04/plan/link.md
ip plan-hash /tmp/e04/plan link.md; echo "exit=$?"
ip plan-hash /tmp/e04/nodir plan.md; echo "exit=$?"
```

**Expected result:** (`plan_hash_command`, `cli.py:70-82`; `compute`, `plan_hash.py:77-90`; reasons `plan_hash.py:24-36`)

```text
file: plan.md
plan-sha256: 769b2de28143c38e97dc57b3f6d1cf871a092406df7f35654674dc0245e9058f
exit=0
file: plan.md
file: tasks.md
plan-sha256: 0243e914dbf2526556698482afdf27f9d9d311dbbf14b9003a30b7ab1a44ae2b
exit=0
refused:no-names
exit=1
refused:absolute-name
exit=1
refused:dotdot-name
exit=1
refused:missing
exit=1
refused:duplicate-name
exit=1
refused:symlink
exit=1
refused:bad-dir
exit=1
```

- The hash depends on the exact bytes. The two hashes above are for the files written in Step 2 (`Plan A` and `Tasks`, each with one trailing newline). If your hash differs, check the file bytes, and use your own hash in the next steps instead of the one shown.
- The file list is printed sorted by name (`tasks.md plan.md` on the command line became `plan.md`, `tasks.md`), because the hash is taken over the sorted names (`plan_hash.py:54`).
- Each refusal closes with exit 1 and prints no file text.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 5 - `check-approval`: only the long line with the right hash is accepted `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
H1=$(ip plan-hash /tmp/e04/plan plan.md | sed -n 's/^plan-sha256: //p'); echo "H1=$H1"
ip check-approval /tmp/e04/plan plan.md --line approved; echo "exit=$?"
ip check-approval /tmp/e04/plan plan.md --line 'yes please'; echo "exit=$?"
ip check-approval /tmp/e04/plan plan.md --line "approved ap-7-plan-${H1:0:12} plan-sha256=$H1"; echo "exit=$?"
ip check-approval /tmp/e04/plan plan.md --issue 7 --line "approved ap-7-plan-${H1:0:12} plan-sha256=$H1"; echo "exit=$?"
ip check-approval /tmp/e04/plan plan.md --issue 8 --line "approved ap-7-plan-${H1:0:12} plan-sha256=$H1"; echo "exit=$?"
printf 'Plan B\n' > /tmp/e04/plan/plan.md
ip check-approval /tmp/e04/plan plan.md --line "approved ap-7-plan-${H1:0:12} plan-sha256=$H1"; echo "exit=$?"
printf 'Plan A\n' > /tmp/e04/plan/plan.md
```

**Expected result:** (`check_approval_command`, `cli.py:85-102`; `check`, `approval_line.py:43-62`)

```text
H1=769b2de28143c38e97dc57b3f6d1cf871a092406df7f35654674dc0245e9058f
refused:bare
exit=1
refused:malformed
exit=1
ok
exit=0
ok
exit=0
refused:mismatch
exit=1
refused:mismatch
exit=1
```

- The bare word `approved` is accepted only on the comment channel, never by this check: `refused:bare` (`approval_line.py:50-51`).
- The record id is `ap-<issue>-plan-<first 12 hex of the hash>` (`record_id`, `approval_line.py:29-30`); a line for issue 7 does not pass with `--issue 8`.
- After the plan file changed (`Plan B`), the same line is `refused:mismatch`: the approval is for one exact plan. The file was put back at the end of the step.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 6 - The adoption row and the approval row `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
A=/tmp/e04/appr
H1=$(ip plan-hash /tmp/e04/plan plan.md | sed -n 's/^plan-sha256: //p')
ip record-create $A --issue 7 --plan-hash $H1 --channel comment --evidence-id c1 --actor 99; echo "exit=$?"
ip adopt-create $A --issue 7; echo "exit=$?"
ip adopt-create $A --issue 7; echo "exit=$?"
ip adopt-mark $A --issue 7 --state started; echo "exit=$?"
ip adopt-mark $A --issue 7 --state started --dispatch-id dsp_1; echo "exit=$?"
ip adopt-create $A --issue 7; echo "exit=$?"
ip adopt-mark $A --issue 7 --state uncertain; echo "exit=$?"
ip record-create $A --issue 7 --plan-hash $H1 --channel comment --evidence-id c1 --actor 99; echo "exit=$?"
ip record-create $A --issue 7 --plan-hash $H1 --channel comment --evidence-id c1 --actor 99 | grep -o '"result": "[a-z]*"'
ip record-create $A --issue 7 --plan-hash $H1 --channel label --evidence-id l1 --actor 99 | grep -o '"result": "[a-z]*"\|"id": "[a-z0-9]*"'
ip record-create $A --issue 7 --plan-hash $H1 --channel bogus --evidence-id l1 --actor 99 2>&1 | tail -n 1; echo "exit=${PIPESTATUS[0]}"
ip record-create $A --issue 7 --plan-hash abc --channel label --evidence-id l1 --actor 99; echo "exit=$?"
ip record-show $A --issue 7 --plan-hash $H1 | grep -o '"state": "[a-z]*"\|"record_id": "[a-z0-9-]*"'
ip record-show $A --issue 9 --plan-hash $H1; echo "exit=$?"
```

**Expected result:** (`approval_record.py:235-371`; verbs `cli.py:117-140,376-418`)

```text
refused:no-adoption
exit=1
{"result": "created", "row": {"created_at": "<UTC time>", "dispatch_id": null, "issue": 7, "kind": "adoption", "stage": "plan", "state": "reserved", "updated_at": "<UTC time>"}}
exit=0
refused:uncertain-launch
exit=1
refused:bad-dispatch-id
exit=1
{"result": "marked", "row": {... "dispatch_id": "dsp_1", ... "state": "started", ...}}
exit=0
refused:already-started
exit=1
refused:bad-move
exit=1
{"result": "created", "row": {... "evidence": [{"actor": "99", "channel": "comment", "id": "c1", "time": "<UTC time>"}], ... "record_id": "ap-7-plan-769b2de28143", "stage": "plan", "state": "recorded", ...}}
exit=0
"result": "exists"
"result": "exists"
"id": "c1"
"id": "l1"
Error: Invalid value for '--channel': 'bogus' is not one of 'label', 'comment', 'reply'.
exit=2
refused:bad-hash
exit=1
"record_id": "ap-7-plan-769b2de28143"
"state": "recorded"
refused:no-row
exit=1
```

- **The gate in the data:** `record-create` before `adopt-create` is `refused:no-adoption` (`approval_record.py:337-338`). Only the caller that gets `created` may start a worker; a second `adopt-create` on a `reserved` row says `uncertain-launch` ("a start may or may not have happened; never start again"), and on a `started` row `already-started` (`approval_record.py:239-253`).
- `adopt-mark --state started` needs the Dispatch id (`refused:bad-dispatch-id`); `started` to `uncertain` is not a move (`bad-move`) (`approval_record.py:268-298`).
- A second approval for the same plan, from any channel, appends evidence to the same row and answers `exists`; the same evidence id again changes nothing (`approval_record.py:323-371`). The last `record-show` lists both evidence ids: the first `record-create` (`comment`, `c1`) and the label one (`l1`) are in `evidence`.
- An unknown `--channel` is a usage error from the command parser (exit 2), not a refusal word.
- Files in `/tmp/e04/appr` now: `adoption-7-plan.json`, `approval-7-plan-<64 hex>.json`, `lock` (`_adoption_path`, `_approval_path`, `approval_record.py:126-134`).

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 7 - The approval row moves only forward, and `revoked` can be reopened by new evidence `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
A=/tmp/e04/appr
H1=$(ip plan-hash /tmp/e04/plan plan.md | sed -n 's/^plan-sha256: //p')
st() { ip record-show $A --issue 7 --plan-hash $H1 | grep -o '"state": "[a-z]*"' | tail -n 1; }
ip record-mark $A --issue 7 --plan-hash $H1 --state acked; echo "exit=$?"
ip record-mark $A --issue 7 --plan-hash $H1 --state instructed >/dev/null; echo "exit=$?"; st
ip record-mark $A --issue 7 --plan-hash $H1 --state acked >/dev/null; echo "exit=$?"; st
ip record-mark $A --issue 7 --plan-hash $H1 --state instructed; echo "exit=$?"
ip record-mark $A --issue 7 --plan-hash $H1 --state revoked >/dev/null; echo "exit=$?"; st
ip record-mark $A --issue 7 --plan-hash $H1 --state revoked; echo "exit=$?"
ip record-create $A --issue 7 --plan-hash $H1 --channel comment --evidence-id c2 --actor 99 >/dev/null; st
ip adopt-mark /tmp/e04/nodir --issue 7 --state uncertain; echo "exit=$?"
ls -A $A | sed "s/$H1/<hash>/"
```

**Expected result:** (`record_mark`, `approval_record.py:545-572`)

```text
refused:bad-move
exit=1
exit=0
"state": "instructed"
exit=0
"state": "acked"
refused:bad-move
exit=1
exit=0
"state": "revoked"
refused:bad-move
exit=1
"state": "recorded"
refused:not-initialized
exit=1
adoption-7-plan.json
approval-7-plan-<hash>.json
lock
```

- The only moves are `recorded` to `instructed` to `acked`, and `revoked` from any state that is not already `revoked` (`approval_record.py:46,564-568`). `recorded` straight to `acked` is `bad-move`; so is moving back, and so is revoking twice.
- New approval evidence (`c2`) on a `revoked` row reopens it as `recorded`; a replay of old evidence does not (`approval_record.py:362-368`).
- A folder that was never initialized is `refused:not-initialized` for a mutating verb (`_locked`, `approval_record.py:101-105`). (A read verb on a missing folder says `refused:no-row` instead: `record-show` does not take the lock.)

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 8 - `steps-check` and `route-floor check` judge a next-steps file offline `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
R=/tmp/e04
printf 'Stage: plan\nLevel: worktree\n1. `/sc:workflow "plan the thing"`\nPlan boundary: after step 1\n' > $R/ns-ok.md
ip steps-check --next-steps $R/ns-ok.md --stage plan --level worktree; echo "exit=$?"
ip steps-check --next-steps $R/ns-ok.md --stage spec --level worktree; echo "exit=$?"
ip steps-check --next-steps $R/ns-ok.md --stage plan --level full; echo "exit=$?"
ip steps-check --next-steps $R/nofile.md --stage plan --level none; echo "exit=$?"
printf 'Stage: plan\nLevel: worktree\n1. `/sc:implement x`\nPlan boundary: before step 1\n' > $R/ns-bad.md
ip steps-check --next-steps $R/ns-bad.md --stage plan --level worktree; echo "exit=$?"
printf 'Stage: plan\nLevel: worktree\n1. `/sc:workflow x`\nPlan boundary: before step 1\n' > $R/ns-bnd.md
ip steps-check --next-steps $R/ns-bnd.md --stage plan --level worktree; echo "exit=$?"
printf -- '- Type: feature\n- Complexity: medium (a few files)\n' > $R/sum-feature.md
printf -- '- Type: bug\n- Complexity: medium (x)\n' > $R/sum-bug.md
printf 'Stage: plan\nLevel: worktree\n1. `/sc:brainstorm idea`\n2. `/sc:design x --output .dev/issues/7/design-spec.md`\n3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/7/criteria.md --to .dev/issues/7/design-spec.md`\n4. `/sc:workflow x`\n' > $R/ns-floor-ok.md
printf '1. `/sc:workflow x`\n2. `/sc:implement y`\n' > $R/ns-floor-bad.md
printf 'Stage: plan. Only plan.\n' > $R/lp.md
printf 'no steps here\n' > $R/ns-none.md
ip route-floor check --summary $R/sum-feature.md --next-steps $R/ns-floor-ok.md; echo "exit=$?"
ip route-floor check --summary $R/sum-feature.md --next-steps $R/ns-floor-bad.md; echo "exit=$?"
ip route-floor check --summary $R/sum-bug.md --next-steps $R/ns-floor-bad.md; echo "exit=$?"
ip route-floor check --summary $R/sum-feature.md --next-steps $R/ns-floor-bad.md --launch-prompt $R/lp.md; echo "exit=$?"
ip route-floor check --summary $R/sum-feature.md --next-steps $R/nofile.md; echo "exit=$?"
ip route-floor check --summary $R/sum-feature.md --next-steps $R/ns-floor-bad.md --json; echo "exit=$?"
ip route-floor check --summary $R/sum-feature.md --next-steps $R/ns-none.md; echo "exit=$?"
```

**Expected result:** (`steps_check_command`, `cli.py:302-323`; `check_next_steps`, `stage_steps.py:121-145`; `route_floor_check_command`, `cli.py:1130-1165`; `decide`, `route_floor.py:285-317`)

```text
ok sha256=cfc83f851acecdb9a41ad05b8dab1a1656f6fb5de4bc3c780599c915cd02fcc7
exit=0
refused:next-steps-stage-mismatch
exit=1
refused:next-steps-level-mismatch
exit=1
refused:next-steps-missing
exit=1
refused:next-steps-chain-mismatch
exit=1
refused:next-steps-boundary-mismatch
exit=1
route floor: held
exit=0
route floor: violated: missing-brainstorm
exit=1
route floor: not applicable (bug)
exit=0
route floor: not applicable (stage)
exit=0
route floor: not checked (bad input)
exit=2
{"floor": "violated", "next_steps_sha256": "0c1303f278fc8ebdb7e0511f103fab8ee33e910d63307ef3c37524f907c0626f", "reason": "missing-brainstorm", "steps": ["/sc:workflow", "/sc:implement"]}
exit=1
route floor: violated: no-steps
exit=1
```

- `steps-check` prints the SHA-256 of the exact bytes it checked; the coordinator compares it with the stored hash of the handoff's `next-steps.md` (`WORKER-CONTRACT.md:451`). Its reasons are the closed words of `stage_steps.py:18-33`. The first hash above is for the file written here (byte for byte); a different hash means different bytes.
- A `plan` stage at level `worktree` allows exactly one step, `/sc:workflow`; `/sc:implement` there is `chain-mismatch`; the `Plan boundary:` line must name the step before the first implement step (`stage_steps.py:30-59,148-161`).
- The route floor: for a feature of medium, complex or unreadable size, `/sc:brainstorm` then `/sc:design` must both come before any build step (`/sc:workflow`, `/sc:implement`, `/task`, `/sc:task`); a bug or a simple feature is `not applicable`; a launch prompt that carries a rendered `Stage: <stage>. ` block is also `not applicable (stage)` (`route_floor.py:199-246,285-317`). Exit 0 means held or not applicable, 1 violated, 2 bad input (`cli.py:1136`).
- The `--json` form prints one object with `floor`, `reason`, `steps` and `next_steps_sha256` (`cli.py:1150-1161`).

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 9 - The handoff record `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
R=/tmp/e04
mkdir -p $R/issues/7 $R/issues/8 $R/issues/9 $R/claim8
ip handoff-create $R/issues/7 --issue 7 --repo IronbellyOrg/IronClaude --stage plan --level worktree --outcome blocked --reason claim-not-idle; echo "exit=$?"
stat -c '%a' $R/issues/7/handoff/*.json
HID=$(ip handoff-show $R/issues/7 --issue 7 | grep -o '"handoff_id": "[0-9a-f]*"' | head -n 1 | cut -d'"' -f4)
ip handoff-create $R/issues/8 --issue 7 --repo IronbellyOrg/IronClaude --stage plan --level worktree --outcome blocked --reason x; echo "exit=$?"
ip handoff-create $R/issues/7 --issue 7 --repo IronbellyOrg/IronClaude --stage plan --level worktree --outcome ready; echo "exit=$?"
ip handoff-create $R/issues/7 --issue 7 --repo IronbellyOrg/IronClaude --stage plan --level none --outcome blocked --reason x; echo "exit=$?"
ip handoff-mark $R/issues/7 --issue 7 --handoff-id $HID --expect-revision 1 --to settled; echo "exit=$?"
ip handoff-mark $R/issues/7 --issue 7 --handoff-id $HID --expect-revision 1 --to settled; echo "exit=$?"
ip handoff-mark $R/issues/7 --issue 7 --handoff-id $HID --expect-revision 2 --set bogus=1; echo "exit=$?"
ip handoff-mark $R/issues/7 --issue 7 --handoff-id 00000000000000000000000000000000 --expect-revision 1 --to settled; echo "exit=$?"
ip handoff-show $R/issues/7 --issue 8; echo "exit=$?"
printf 'Stage: plan. Only write the plan.\n' > $R/claim8/launch-prompt.md
printf 'Stage: plan\nLevel: worktree\n1. `/sc:workflow "plan the thing"`\nPlan boundary: after step 1\n' > $R/claim8/next-steps.md
printf -- '- Type: feature\n- Complexity: medium (a few files)\n' > $R/claim8/issue-summary.md
ip handoff-create $R/issues/8 --issue 8 --repo IronbellyOrg/IronClaude --stage plan --level worktree --outcome ready \
  --path $R/worktree --branch issue-8-x --claim-started-at 2026-12-08T10:00:00Z \
  --launch-prompt $R/claim8/launch-prompt.md --next-steps $R/claim8/next-steps.md --issue-summary $R/claim8/issue-summary.md; echo "exit=$?"
ip handoff-show $R/issues/8 --issue 8 | grep -o '"state": "[a-z-]*"\|"outcome": "[a-z]*"\|"level": "[a-z-]*"'
printf 'no stage block\n' > $R/claim8/launch-prompt2.md
printf '1. `/sc:workflow x`\n2. `/sc:implement y`\n' > $R/claim8/next-steps2.md
ip handoff-create $R/issues/9 --issue 9 --repo IronbellyOrg/IronClaude --stage plan --level worktree --outcome ready \
  --path $R/worktree --branch issue-9-x --claim-started-at 2026-12-08T10:00:00Z \
  --launch-prompt $R/claim8/launch-prompt2.md --next-steps $R/claim8/next-steps2.md --issue-summary $R/claim8/issue-summary.md; echo "exit=$?"
ls -A $R/issues/9
```

**Expected result:** (`handoff_create_command`, `cli.py:194-299`; `handoff_mark_command`, `cli.py:339-373`; `handoff.py:38-106,413,581`)

```text
{"handoff_id": "<32 hex>", "reason": null, "revision": 1, "state": "handed-off", "status": "written"}
exit=0
600
refused:issue-dir-mismatch
exit=1
refused:ready-fields-missing
exit=1
refused:bad-level
exit=1
{"handoff_id": "<same id>", "reason": null, "revision": 2, "state": "settled", "status": "written"}
exit=0
{"handoff_id": "<same id>", "reason": null, "revision": 2, "state": "settled", "status": "conflict"}
exit=0
refused:bad-set-key
exit=1
refused:not-found
exit=1
refused:issue-dir-mismatch
exit=1
{"handoff_id": "<32 hex>", "reason": null, "revision": 1, "state": "handed-off", "status": "written"}
exit=0
"level": "worktree"
"outcome": "ready"
"state": "handed-off"
refused:route-floor
exit=1
```

The last `ls -A` prints nothing (no `handoff` folder was made for issue 9).

- The record is a file with mode 0600 in `<issue folder>/handoff/` (`handoff.py:38-39`; seen `600`). The issue folder's last name must be the issue number (`_check_issue_dir`, `cli.py:148-151`).
- A `ready` handoff needs `--path`, `--branch`, `--claim-started-at` and the three input files (`ready-fields-missing`, `input-missing`); `--level` is `worktree`, `full` or `full-submit` (`handoff.py:40`).
- `handoff-mark` moves a record forward by one expected revision: a mark with an old revision is not an error but answers `"status": "conflict"` with the current revision, exit 0. A blocked or failed handoff may be settled from `handed-off` (`WORKER-CONTRACT.md:451`, "A person's decision to close such a handoff is `handoff-mark --to settled`"); `--set` accepts only the closed progress keys (`refused:bad-set-key`, `handoff.py:84-93,463-472`).
- A `ready` handoff whose `next-steps.md` breaks the route floor is `refused:route-floor` and nothing is written (`_route_floor_gate`, `cli.py:176-191,269-270`).
- A second `handoff-create` with an identical setup in the same second answers `"status": "already"` instead of writing a new record; at a later time it writes a new record (a worktree can have several attempts, `WORKER-CONTRACT.md:450`). This guide does not test that case: it depends on the clock.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 10 - `publish-ok`: the owner's order to publish a failed plan `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
S=/tmp/e04/store
HEAD40=0123456789abcdef0123456789abcdef01234567
ip publish-ok --issue 7 --head $HEAD40 --package TASK-WF-wf-20261208-123456 --evidence-id m1 --actor 99 --repo IronbellyOrg/IronClaude --store $S; echo "exit=$?"
stat -c '%a %n' $S/publish-ok $S/publish-ok/issue-7.json
grep -o '"state": "[a-z]*"' $S/publish-ok/issue-7.json
ip publish-ok --issue 7 --head abc --package TASK-WF-wf-20261208-123456 --evidence-id m1 --actor 99 --repo IronbellyOrg/IronClaude --store $S; echo "exit=$?"
ip publish-ok --issue 7 --head $HEAD40 --evidence-id m1 --actor 99 --repo IronbellyOrg/IronClaude --store $S; echo "exit=$?"
ip publish-ok --issue 7 --head $HEAD40 --package bogus --evidence-id m1 --actor 99 --repo IronbellyOrg/IronClaude --store $S; echo "exit=$?"
ip publish-ok --issue 7 --revoke --head $HEAD40 --store $S; echo "exit=$?"
ip publish-ok --issue 7 --revoke --store $S; echo "exit=$?"
ip publish-ok --issue 7 --revoke --store $S; echo "exit=$?"
ip publish-ok --issue 9 --revoke --store $S; echo "exit=$?"
```

**Expected result:** (`publish_ok_command`, `cli.py:442-509`; `publish_ok_record`, `approval_record.py:476-523`; `publish_ok_revoke`, `approval_record.py:526-542`)

```text
recorded
exit=0
700 /tmp/e04/store/publish-ok
600 /tmp/e04/store/publish-ok/issue-7.json
"state": "recorded"
refused:bad-head
exit=1
refused:bad-package
exit=1
refused:bad-package
exit=1
refused:bad-args
exit=1
revoked
exit=0
refused:bad-move
exit=1
refused:no-row
exit=1
```

- The row binds the order to the repository, the 40-hex head the worker reported and the package ids (`TASK-WF-<name>-<yyyymmdd>-<hhmmss>`); the plan gate honours it only while all three match (`cli.py:482-485`; `approval_record.py:389-401`). The gate itself is outside this guide: `UNVERIFIED (not run: needs a bound worker at the plan gate)`.
- `--revoke` takes no other option (`refused:bad-args`), and a row already `revoked` cannot be revoked again (`bad-move`).
- Without `--store` the verb writes `~/.claude/state/launch-level/publish-ok/` of the real home (`release.py:40-41`): do not run it that way in this guide.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 11 - `release-worker`: only a live approval releases a bound worker `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
A=/tmp/e04/appr
S=/tmp/e04/store
H1=$(ip plan-hash /tmp/e04/plan plan.md | sed -n 's/^plan-sha256: //p')
ip record-create $A --issue 7 --plan-hash $H1 --channel comment --evidence-id c3 --actor 99 >/dev/null
mkdir -p $S/sessions && chmod 700 $S/sessions
printf 'worktree' > $S/sessions/sess-1
printf 'full' > $S/sessions/sess-full
ip release-worker sess-1 $A --issue 7 --plan-hash $H1 --store $S; echo "exit=$?"
ls -A $S/sessions
ip release-worker sess-1 $A --issue 7 --plan-hash $H1 --store $S; echo "exit=$?"
ip release-worker sess-full $A --issue 7 --plan-hash $H1 --store $S; echo "exit=$?"
ip release-worker sess-none $A --issue 7 --plan-hash $H1 --store $S; echo "exit=$?"
ip release-worker 'bad id' $A --issue 7 --plan-hash $H1 --store $S; echo "exit=$?"
ip release-worker sess-1 $A --issue 7 --plan-hash $H1 --store /tmp/e04/nostore; echo "exit=$?"
printf 'worktree' > $S/sessions/sess-2
ip release-worker sess-2 $A --issue 9 --plan-hash $H1 --store $S; echo "exit=$?"
ip record-mark $A --issue 7 --plan-hash $H1 --state revoked >/dev/null
ip release-worker sess-2 $A --issue 7 --plan-hash $H1 --store $S; echo "exit=$?"
ls -A $S/sessions
```

**Expected result:** (`release_worker_command`, `cli.py:512-543`; `release`, `release.py:65-108`)

```text
released
exit=0
sess-1
sess-1.ok
sess-full
already-released
exit=0
refused:not-worktree-level
exit=1
refused:not-bound
exit=1
refused:bad-session-id
exit=1
refused:no-store
exit=1
refused:no-approval
exit=1
refused:approval-revoked
exit=1
sess-1
sess-1.ok
sess-2
sess-full
```

- The verb creates one file, `sessions/<session id>.ok`, which is what the launch-level guard reads for a worktree-level session ("worktree (approved)", `release.py:3-8`). It refuses unless the session record exists and says `worktree`, and unless a live approval row exists for that issue and plan hash: no row is `no-approval`, a revoked row `approval-revoked` (`release.py:48-62,86-98`).
- It is not a security boundary: a process of the same user can create the file or the rows directly (`release.py:9-13`).
- Run without `--store`, it works on `~/.claude/state/launch-level` of the real home. Do not do that here.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 12 - `claim-status`, `stage-status` and `pending-list` refuse before any GitHub call `[LOCAL-WRITE]`

**Do:**

```bash
source /tmp/e04/e4.sh
R=/tmp/e04
printf '12345\n' > $R/approvers.txt && chmod 600 $R/approvers.txt
cat > $R/issue-watch.json <<'EOF'
{"schema_version": 1, "enabled": false, "project_id": "PVT_e04test", "worktree": "/tmp/e04/worktree",
 "approvers_file": "/tmp/e04/approvers.txt", "state_dir": "/tmp/e04/state"}
EOF
HOME=/tmp/e04/home "$SC" issue-watch init-state --config $R/issue-watch.json
ip claim-status 7 --config $R/none.json; echo "exit=$?"
ip claim-status 7 --repo bad; echo "exit=$?"
ip claim-status 7 --repo Other/Repo --config $R/issue-watch.json; echo "exit=$?"
ip stage-status 7 --config $R/none.json; echo "exit=$?"
ip stage-status 7 --repo Other/Repo --config $R/issue-watch.json; echo "exit=$?"
ip stage-status 0 --config $R/issue-watch.json 2>&1 | tail -n 1
ip pending-list --approvals-dir $R/appr --worktrees-root $R/wts --config $R/issue-watch.json; echo "exit=$?"
ip pending-list --approvals-dir $R/nodir --worktrees-root $R/wts --config $R/issue-watch.json; echo "exit=$?"
ip pending-list --approvals-dir $R/appr --worktrees-root $R/nowts --config $R/issue-watch.json; echo "exit=$?"
ip pending-list --approvals-dir $R/appr --worktrees-root $R/wts --repo Other/Repo --config $R/issue-watch.json; echo "exit=$?"
```

**Expected result:** (`claim_status_command`, `cli.py:953-1006`; `stage_status_command`, `cli.py:839-919`; `pending_list_command`, `cli.py:1025-1089`; `build`, `discover.py:370-416`)

```text
state created: /tmp/e04/state
refused:config_invalid
exit=2
refused:bad-repo
exit=1
refused:repo-mismatch
exit=1
refused:config_invalid
exit=2
refused:repo-mismatch
exit=1
Error: Invalid value for 'ISSUE': 0 is not in the range x>=1.
{"counts": {"adopted": 0, "claimed": 0, "files": 0, "governed": 0, "report": 0, "unadopted": 0}, "files": [], "repo": "IronbellyOrg/IronClaude", "report": [], "schema": "sc-pending-list/v1", "unadopted": []}
exit=0
refused:approvals-dir-missing
exit=1
refused:worktrees-root-missing
exit=1
refused:repo-mismatch
exit=1
```

- The configuration is the watcher's own file (the same keys as `docs/testing/v6.4.0/sysop/E03-issue-watch.md`); a missing one is `refused:config_invalid` with exit 2 (`cli.py:896-899,984-987`). The default config is `~/.config/superclaude/issue-watch.json`, or the file in `~/.config/superclaude/issue-watch.d/` whose `repo` key equals `--repo` (`cli.py:814-836`).
- The repository defaults to the configuration's `repo` key (`IronbellyOrg/IronClaude` when absent); a different `--repo` is `refused:repo-mismatch` before any call (`cli.py:900-904,991-995`).
- `pending-list` is read-only. With an empty store it prints one JSON line with all counts 0 and the schema `sc-pending-list/v1` (`cli.py:1065-1089`). Its input folders must exist (`approvals-dir-missing`, `worktrees-root-missing`).
- Not run: with a valid configuration and no mismatch, `claim-status` and `stage-status` read GitHub (`gh api`, read-only GraphQL) and print the claim-time approval, assignee, labels, edits since approval and live Status as closed words (`claim_status.py:1-13`; `cli.py:728-805`): `UNVERIFIED (not run: needs GitHub access)`.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 13 - `complete` and `advance` are refused before any GitHub call when their input is bad `[LOCAL-WRITE]`

**Do:** every line below is refused before a `gh` call is made (`complete.py:221-241,410-424,530-534`). Do not change an argument to make one of them pass:

```bash
source /tmp/e04/e4.sh
R=/tmp/e04
printf 'outcome: succeeded\nartifacts: \npull_request: none\n' > $R/result.txt
ip complete --repo IronbellyOrg/IronClaude --issue 7 --project-id PVT_e04test --run 1 --outcome bogus; echo "exit=$?"
ip complete --repo notarepo --issue 7 --project-id PVT_e04test --run 1 --outcome failed; echo "exit=$?"
ip complete --repo IronbellyOrg/IronClaude --issue 7 --project-id nope --run 1 --outcome failed; echo "exit=$?"
ip complete --repo IronbellyOrg/IronClaude --issue 7 --project-id PVT_e04test --run 0 --outcome failed; echo "exit=$?"
ip complete --repo IronbellyOrg/IronClaude --issue 7 --project-id PVT_e04test --run 1 --outcome failed --stage bogus; echo "exit=$?"
ip complete --repo IronbellyOrg/IronClaude --issue 7 --project-id PVT_e04test --run 1 --outcome failed --began-at now; echo "exit=$?"
ip complete --repo IronbellyOrg/IronClaude --issue 7 --project-id PVT_e04test --run 1 --outcome failed --summary $R/nosummary.txt; echo "exit=$?"
ip complete --repo IronbellyOrg/IronClaude --issue 7 --project-id PVT_e04test --run 1 --outcome failed --summary $R/result.txt; echo "exit=$?"
ip advance --repo IronbellyOrg/IronClaude --issue 7 --project-id PVT_e04test --from Plan --to Done; echo "exit=$?"
ip advance --repo IronbellyOrg/IronClaude --issue 7 --project-id PVT_e04test --from Research --to Plan; echo "exit=$?"
ip advance --repo bad --issue 7 --project-id PVT_e04test --from Research --to Spec; echo "exit=$?"
```

**Expected result:** each line prints one word and `exit=1`, in this order:

```text
refused:bad_outcome
refused:bad_repo
refused:bad_project_id
refused:bad_run
refused:bad_stage
refused:bad_began_at
refused:bad_summary
refused:bad_summary
refused:bad_transition
refused:bad_transition
refused:bad_repo
```

- `complete` knows four outcomes, `succeeded`, `failed`, `blocked`, `partial`, and five stage words (`complete.py:54-56`). A result file must hold exactly the three lines `outcome:`, `artifacts:`, `pull_request:`, and its `outcome:` must agree with `--outcome`: a file that says `succeeded` with `--outcome failed` is `refused:bad_summary`, so a failed result is never reported as success (`complete.py:184-209,422-424`).
- `advance` moves a Status only along the closed set `Research` to `Spec`, `Spec` to `Plan`, `Plan` to `Implement`, `Ready` to `In progress`, and `In review` to each of Research, Spec, Plan, Implement, Debug (`STAGE_MOVES`, `complete.py:88-103`); every other pair is `refused:bad_transition`.
- Not run: a call that passes these checks posts one result comment (and, for `succeeded`, moves the Status to `In review`; a `failed`, `blocked` or `partial` outcome never moves it) or moves one Project Status, and needs the Project read to find exactly one live item (`refused:project_missing`, `refused:project_ambiguous`, `refused:status_option_missing`, `failed:...`, `complete.py:326-348`): `UNVERIFIED (not run: needs GitHub access and the coordinator's authority)`.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

### Tier C - against GitHub (optional, coordinator's owner only)

#### Step 14 - Read the claim-time status of a real issue `[EXTERNAL]`

`UNVERIFIED (not run: needs GitHub access)`. Do this only on a host that has the watcher configured, for an issue the watcher claimed, with the repository's real configuration.

**Do:**

```bash
superclaude issue-pipeline claim-status --repo IronbellyOrg/IronClaude <N>
superclaude issue-pipeline stage-status --repo IronbellyOrg/IronClaude <N>
```

**Expected result, derived from code:**

- `claim-status` is read-only. It prints one closed word per line for the approval, the assignee, the labels, the edits since approval and the live Project Status (the Status is data and is never refused), and exits 1 when approval, assignee, labels or edits fail (`cli.py:973-976,1003-1006`; `claim_status.py:62-90`). It prints no GitHub text.
- `stage-status` is read-only and always prints one JSON object with sorted keys: `issue`, `state`, `plan_reason`, `plan_reply_id`, `plan_hash`, `record_id`, `plan_files_checked`, `approvals` (a `label` and a `comment` channel, each with `accepted` and `reason`), `approved`, `label_revoked`, `status_seen`, `assignee_is_host_login`, `adoption_state`, `row_state`, `row_evidence_count`, `approver_role_state`, `approver_evidence_read_at`, `launch_account` and `approver_evidence` (`cli.py:777-802`). Without a plan reply it gives `no-plan-reply` (`claim_status.py:3-5`).
- A read that fails prints `refused:<closed word>` and exits 1 (`cli.py:916-918`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

---

## Negative / gate check (recommended)

Verify the core does **not** let a start or an approval through without its preconditions. A row that behaves otherwise is a finding.

| Try this (without privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[LOCAL-WRITE]` Record a plan approval before the issue is adopted (Step 6) | `refused:no-adoption`, exit 1 | `approval_record.py:337-338` | ☐ |
| `[LOCAL-WRITE]` `adopt-create` twice for one (issue, stage) (Step 6) | `refused:uncertain-launch` (reserved), then `refused:already-started`: a start is never repeated | `approval_record.py:239-253` | ☐ |
| `[LOCAL-WRITE]` Approve a plan whose file changed (Step 5) | `refused:mismatch`: an approval covers one exact plan | `approval_line.py:58-59` | ☐ |
| `[LOCAL-WRITE]` The bare word `approved` (Step 5) | `refused:bare` | `approval_line.py:50-51` | ☐ |
| `[LOCAL-WRITE]` Move an approval row backward or skip a state (Step 7) | `refused:bad-move` | `approval_record.py:564-568` | ☐ |
| `[LOCAL-WRITE]` A plan file given as an absolute path, `..` or a symlink (Step 4) | `refused:absolute-name`, `refused:dotdot-name`, `refused:symlink` | `plan_hash.py:46-50,61-64` | ☐ |
| `[LOCAL-WRITE]` Release a worker with no approval, or a revoked one (Step 11) | `refused:no-approval`, `refused:approval-revoked`; no `.ok` file is made | `release.py:48-62` | ☐ |
| `[LOCAL-WRITE]` A ready handoff that breaks the route floor (Step 9) | `refused:route-floor`; nothing is written | `cli.py:176-191` | ☐ |
| `[LOCAL-WRITE]` `complete` or `advance` with bad input (Step 13) | A closed `refused:` word, exit 1, before any GitHub call | `complete.py:221-241,530-534` | ☐ |
| `[LOCAL-WRITE]` `claim-status` or `stage-status` for another repository (Step 12) | `refused:repo-mismatch` before any call | `cli.py:900-904,991-995` | ☐ |
| `[EXTERNAL]` A worker session runs `complete`, `advance`, `publish-ok` or `release-worker` | Refused by the launch-level guard (a text pattern, best effort); the grant row is the control: `UNVERIFIED (not run: needs a bound worker session)` | `WORKER-CONTRACT.md:470,484` | ☐ |

## Cleanup

Nothing in your real `~/.claude`, `~/.config/superclaude` or GitHub state was changed. Remove the fixture folder this guide created:

```bash
cd /tmp && D=/tmp/e04 && case "$D" in /tmp/e04) rm -rf -- "${D:?}" ;; esac
[ ! -e /tmp/e04 ] && echo "clean"
```

The command removes the throwaway `HOME`, the approvals folder, the plan and next-steps files, the handoff records, the store and the configuration.

## Overall result

☐ **PASS** - admin capability works and is correctly gated for `v6.4.0`
☐ **FAIL** - see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (tag f06c16c61)`
