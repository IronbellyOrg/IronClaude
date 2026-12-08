# Issue 900: plan to switch the IronClaude and Coder watcher configs to the repo lists

PLAN ONLY. Nothing here was run. The coordinator and the owner decide the switch. Written 2026-12-08 from what was read on this host that day.

## State found (read, not changed)

- Live configs (mode 600), both with a local `approvers_file` and `approver_roles` `"on"`, `enabled` true, `owner_account_id` 7361222:
  - `/home/coder/.config/superclaude/issue-watch.d/IronClaude.json` (`approvers_file` = `.../IronClaude-approvers.txt`, state dir `/home/coder/.local/state/superclaude/issue-watch/IronClaude`)
  - `/home/coder/.config/superclaude/issue-watch.d/Coder.json` (`approvers_file` = `.../Coder-approvers.txt`, state dir `/home/coder/.local/state/superclaude/issue-watch/Coder`; its `repo` is `IronbellyOrg/Coder`, and its list is still the file `Coder.txt` in the IronClaude repo)
- Local lists hold exactly the ids of the repo lists: IronClaude 193966884, 254764696, 7361222; Coder 193966884, 7361222.
- Installed build `/usr/local/bin/superclaude` is SuperClaude 6.1.0 (`/opt/uv/tools/superclaude`, root-owned). It has `approvers_source`, `with_launch_account` and `static_list_ignored`, so every issue 900 fix is in it. No install step is needed on this host.
- `integration` holds `.github/CODEOWNERS`, `IronClaude.txt` and `Coder.txt` (tip 6051162e4 when read). The live `integration` ruleset (28081844) has 1 required review, code-owner review and `dismiss_stale_reviews_on_push` true.
- A read-only check of both source-mode configs (copies in `.dev/issues/900/check-config-source-copies/`) exited 0 and printed `approvers_origin: fresh` with a 40-character commit. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-900/.dev/issues/900/live-check-evidence.md`.
- Effect to expect after the switch: the host account 7361222 is dropped from the list (the warning `approver_is_launch_account (static_list_ignored)` prints). Today it approves through the local list. Nothing else about who approves changes; the role read stays.

## Steps (per project: IronClaude first, then Coder; nothing else to stop)

Run as the user that owns the configs (the watcher's user). `D=/home/coder/.config/superclaude/issue-watch.d`, `S=` the project's state dir above, `P` = `IronClaude` or `Coder`.

0. **Pre-check (read only).** `superclaude issue-watch status` for the project is healthy (no unknown or abandoned entry). Note the time of the last cycle (`tail -n 3 $S/audit.jsonl`). Do the switch right after a cycle ended, so there is time before the next one.
1. **Back up** (one dated copy of the config, one of the old list, both kept):
   `cp -p $D/$P.json $D/$P.json.bak-20261208` and `cp -p $D/$P-approvers.txt $D/$P-approvers.txt.bak-20261208`
2. **Swap the key** (atomic rename, mode 600, nothing else changes):
   `(umask 077; jq 'del(.approvers_file) | .approvers_source = {repo: "IronbellyOrg/IronClaude", branch: "integration", path: ".github/issue-watch-approvers/'$P'.txt"}' $D/$P.json > $D/$P.json.new) && mv $D/$P.json.new $D/$P.json`
3. **Check the config.** `superclaude issue-watch check-config --config $D/$P.json`. It must exit 0 and print `approvers_source: IronbellyOrg/IronClaude@integration:.github/issue-watch-approvers/$P.txt`, a 40-character `approvers_commit` and `approvers_origin: fresh`. Any other result: go to Rollback now.
4. **One dry-run cycle.** `superclaude issue-watch once --dry-run --config $D/$P.json` (reports decisions, launches nothing, writes no saved copy). Read the newest `cycle` line of `$S/audit.jsonl`: it must carry `approvers_commit`, exit 0, and no `approvers_unreadable` line.
5. **Let the real cycle run** (cron). After it: `cycle` line has `approvers_commit`, `$S/approvers-cache.json` exists with mode 600, and `status` is healthy. One more `gh` call per cycle is expected.
6. **Optional live accept and refuse** (the runbook, section 3.8 step 5): one test issue approved by a listed account shows `launched` in a dry run, one approved by an unlisted account shows `not_approved`.
7. **After a quiet week** (owner's call): rename the old local list so it cannot be read by mistake: `mv $D/$P-approvers.txt $D/$P-approvers.txt.retired-<date>`. Keep the dated backups; do not delete.

Switch IronClaude first and watch one full day of cycles before doing Coder; a different project config does not share state with it.

## Rollback (any step, takes seconds)

1. `cp -p $D/$P.json.bak-20261208 $D/$P.json` (the original config, with `approvers_file`; the local list file is untouched until step 7).
2. `rm -f $S/approvers-cache.json` (optional; the old code never reads it).
3. `superclaude issue-watch check-config --config $D/$P.json` must print `configuration is valid` and no `approvers_source` line.
4. If step 7 was done: `mv $D/$P-approvers.txt.retired-<date> $D/$P-approvers.txt` first, then 1 to 3.

Failure modes and what they do: GitHub unreadable → the cycle approves nobody and stops (exit 3, `approvers_unreadable`), unless the saved copy is under 3600 s old (then `approvers_stale` warning); a bad list line → exit 2 `approvers_invalid`; nothing is ever launched on a failed read.

## What to know before deciding

- **List changes need review now.** Every pull request to `integration` needs one approving review; a change to a list needs the code owner `@ironbelly` as intended; the owner's own pull requests need a second reviewer or the admin bypass. An admin can still merge a list change with no review (`--admin`).
- **Who can change a list without a person noticing**: only an admin login. The saved copy in the state directory is still a local file of the watcher's user.
- **Account 363222915** holds the maintain or admin role on IronClaude and approves through the role read today (`approver_gains_authority` in the check). The switch does not change it.
- **Not tested here:** `check-config` on the two live files (this session's guard blocked the command), the live accept/refuse of step 6, and the test pull request 1253 was closed unmerged by the user, with its branch deleted (see the evidence file).

## Not part of this plan

New repos get `approvers_source` from the config generator only when Coder rolls out the template with this IronClaude version; the short Coder issue text is in `.dev/issues/900/coder-rollout-issue.md` (draft, not filed).
