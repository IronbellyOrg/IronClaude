# Issue 795 relevancy: PR window 2 (merged 2026-11-29 to 2026-12-01)

Analyst: pr-window-2. Method: `/sc:analyze --focus architecture --depth deep --format report`. Report-only; no source edit, commit or GitHub write.

## 1. Slice covered

- Query: `gh pr list --repo IronbellyOrg/IronClaude --state merged --search "merged:2026-11-29..2026-12-01" --limit 300`, run 2026-12-02T17:03Z.
- Count: **54 merged PRs**.
- Numbers scanned: 929, 933, 934, 935, 936, 937, 938, 940, 941, 944, 945, 946, 947, 948, 959, 960, 962, 964, 965, 966, 967, 968, 969, 972, 977, 978, 979, 981, 982, 983, 986, 987, 988, 990, 1012, 1014, 1015, 1016, 1017, 1018, 1019, 1020, 1021, 1024, 1025, 1027, 1028, 1029, 1031, 1032, 1033, 1035, 1038, 1044.
- Triage, step 1: the changed-file list of every PR (`gh pr view N --json files`), ignoring `.dev/tasks/` and `plugins/` paths on the first pass.
- Triage, step 2: the added lines of every PR diff (`gh pr diff N`), counted for `report-entry|report_entry|report entry`, `milestone`, `superclaude orchestrator|orchestrator report`, `observer|dashboard` and `work report|agent-work-report`. Hits in 14 PRs (1018, 1025, 1028, 962, 967, 968, 986, 978, 977, 944, 940, 937, 935, 947). Context was read for each one. The `milestone`, `observer` and `dashboard` hits in 935, 937, 940, 947, 977 and 986 are only in pytest logs and task prompts under `.dev/tasks/`, so they are noise.
- Deep read (body plus the code on `origin/integration`): 944, 968, 977, 978, 982, 987, 988, 1012, 1017, 1018, 1025, 1029, 1038. 933 was read on its body and is unrelated (API-error continuation).
- Ground truth for "what exists now": `git grep` and `git show` over the local `origin/integration` ref, head `347d0049d` (merge of PR 1085, committed 2026-12-02T16:52Z). It holds every PR of this slice: `git log origin/integration --grep` finds the merges of 1044, 1029, 1012 and 968. Every `file:line` below is on that commit.


## 2. Overlaps found

**Headline:** no PR in this slice builds any part of 795. None creates the `superclaude orchestrator` command group or a `report-entry` verb, writes an entry file, sets a milestone policy or adds an observer allowlist. Checked on `origin/integration@347d0049d`: `git grep` for `report-entry|report_entry` under `src tests docs` finds only the closeout consumer (`docs/designs/sc-closeout.md`, `src/superclaude/skills/sc-closeout-protocol/`, `tests/skills/test_closeout_protocol.py`, which has a fake command at line 398). A search for an `orchestrator` click group under `src/superclaude/cli` finds only an unrelated method, `audit/profile_generator.py:230`. No duplicates and no conflicts were found. Every overlap is adjacent: the PR changes a consumer, a data source or a trigger of the future entry.

| PR | What it did | 795 part touched | Class |
|---|---|---|---|
| 1025 (issue 970, merged 2026-12-01) | Ships `/sc:closeout` and `sc-closeout-protocol` in the plugin as byte copies of `src/`. That includes `settle.sh cmd_entry` (`settle.sh:1097`), which runs `superclaude orchestrator report-entry --help` and then `--key <key> --closed` (`settle.sh:1138`, `:1143`), and the U1 note (`refs/settle.md:110`). It adds the test `test_closeout_plugin_mirror_is_a_byte_copy_of_src` (`tests/commands/test_closeout_command.py:135`). | The 2026-12-02 "also" line (the `--closed` first-word contract) | Adjacent (consumer). The consumer of 795's verb now ships on two surfaces, `src/` and `plugins/`, and a byte test pins them equal. |
| 1038 (merged 2026-12-01) | Copies the six closeout files changed by 1029 back into the plugin mirror. | Same "also" line | Adjacent (mirror upkeep). No change to the entry contract. |
| 1018 (issue 970, merged 2026-12-01) | `settle.sh`: replaces `printf \| grep -q` pipes with here-strings so `pipefail` no longer refuses large evidence tables. | Consumer of the "also" line | Adjacent, no effect on the contract. The entry step reads the first word with `sed -n 1p <<<"$out" \| awk '{print $1}'` (`settle.sh:1145`). Whether 1018 changed that line is UNVERIFIED. The PR body lists 15 sites by their pre-change line numbers. |
| 1029 (issue 790, merged 2026-12-01) | Adds `settle.sh audit` (`cmd_audit`, `settle.sh:855`), a read-only post-merge check that prints `AUDIT clear\|flagged\|escalated`, and a new `audit:` field in the closeout result block (`templates/result.md:12`). It also adds brief lines for the coordinator's worker brief. | Indirect: the inputs of the future verb | Adjacent. `docs/designs/sc-closeout.md:681` (row 2, written in PR 683 on 2026-11-19, outside this window) says the 655 side's wave 8 call of `report-entry` is read-then-write and adds `--audit-result <file>` and `--closeout-result <file>` to an already closed entry, and that the verb must also accept the skill's call with only `--key` and `--closed`. 795's body names neither input. Whether the "audit" of `sc-closeout.md:681` is the `settle.sh audit` that 1029 built is UNVERIFIED, because 681 predates 1029. |
| 968 (issue 949, merged 2026-12-01) | Adds the handoff record, one per worktree claim and full claim (`src/superclaude/cli/issue_pipeline/handoff.py`, schema `sc-handoff/v1`, line 38). It holds `claim.session_id` (`:100`), `coordinator_id` (`:90`), `execution.{dispatch_id, run_id, terminal}` (`:104-106`), `state` (`:40-46`) and `updated_at`. It also adds the CLI verbs `handoff-create/show/mark` (`cli.py:166`, `:263`, `:276`). | S02-F19 (the entry carries coordinator and worker links, or "no live session" with the reason) and the Watch-out "store only `session_id`" | Adjacent (data source). This is the first durable, validated per-issue record of the session facts that the entry must link at render time. It is not an entry file: it has no assignee field, no milestone policy, no removal at close and no observer allowlist. |
| 944 and 946 (issue 891, merged 2026-11-30) | Add the Implement Status and stepwise Status moves. New coordinator verbs `advance` (`cli.py:481`) and `claim-status` (`cli.py:768`). The stage-to-Status map is at `complete.py:59-66` (Research, Spec, Plan, Implement, Debug and Ready move to In review). | S07-F8 and S08-F11 (a fixed list of milestones) | Adjacent (candidate trigger points). Some of 795's milestones line up with Status moves (for example, "plan done" is Plan moving to In review), but neither PR writes any report entry. |
| 1012, 987, 978 (issue 771, merged 2026-12-01) | Design and contract text for the coordinator's post-merge finish. `WORKER-CONTRACT.md:355-358` (**Post-merge finish**): save the PR number, run a read-only merge check at each wake, ask the person before running `/sc:closeout`, and route a not-done result to `remaining.md`. | S08-F11 ("remove it at close") | Adjacent (trigger path). This is the coordinator path that leads to `/sc:closeout` and so to `report-entry --closed`. `docs/designs/issue-closeout-coordinator-route.md` never mentions the entry (grep for `entry\|report-entry\|work report` finds nothing). |
| 988 and 977 (issue 755, merged 2026-12-01) | The Run rule: each open Task title is exactly `<owner>/<repo>#<N>` (`WORKER-CONTRACT.md:97`), because closeout matches Tasks by that title. | Entry key naming (not named in 795) | Adjacent. Closeout's default entry key is a different shape, `<owner>__<repo>__<issue number>` (`src/superclaude/commands/closeout.md:38`). The two are not in conflict but are not aligned either. |
| 1028 and 962 (merged 2026-11-30 and 2026-12-01) | Iteration-3 epic text: "Closeout ... settles the issue, the work report entry and the Orca task" (`.dev/iterations/iteration-3/epics/E1B-ryan.md`, `E4B-swill-ib.md`). | None directly | Adjacent (documentation only). The plan assumes that the entry step settles. Today it always escalates `surface_absent`. |

No overlap was found in the other 40 PRs, which cover model tiers and agents, spec-panel, issue templates, the issue watcher, sweep, ccsession, the complexity framework, the estimator, the worker-stop guard and the eval docs. 982 (the claim estimator) writes a shadow `result.json` at claim time, but not a report entry.


## 3. What remains of 795 after these PRs

All of it. As far as this slice shows, 795 is still relevant and still unbuilt.

- **The `superclaude orchestrator` command group and the `report-entry` verb.** Neither exists on `origin/integration@347d0049d` (section 2 headline). Until they do, `settle.sh:1138-1140` prints `ENTRY escalated key=<key> why=surface_absent` on every closeout. After PR 1025 this is true on both the `src/` surface and the plugin surface.
- **Creating the entry at claim (S08-F11).** Not built. 968 adds a claim-time handoff record but no report entry.
- **Updates at named milestones only (S07-F8, S08-F11).** Not built. 944 and 946 add Status moves that could serve as trigger points, but nothing writes an entry.
- **Five fields through a template, plus the owner's allowlist for the observer (S04-F33).** Not built. No PR in this slice touches an observer allowlist. The `observer` hits are only in pytest logs.
- **Removal at close, and the `--closed` first-word contract (`moved`, `already_closed`, `no_entry`, exit 0).** Not built. The consumer is still at `settle.sh:1143-1162`, and the contract is still UNVERIFIED as U1 (`docs/designs/sc-closeout.md:631`).
- **Every "Done when" check (fixture run, chatter-count test, observer allowlist test, first-word contract).** None is met by this slice.


## 4. Suggested edits to 795 from this slice

These are suggestions only. Each one adds a fact that a builder of 795 would otherwise have to find again.

1. **Name the verb's optional inputs.** Add to the 2026-12-02 "also" line that `report-entry` must accept the closeout skill's call with only `--key` and `--closed`. Per `docs/designs/sc-closeout.md:681`, it must also accept a later read-then-write call with `--audit-result <file>` and `--closeout-result <file>` on an already closed entry, and two calls in either order must give the same final state. Today 795 names only the first-word contract. Mark the link between `--audit-result` and the `settle.sh audit` of PR 1029 as UNVERIFIED until someone checks it.
2. **Name the key format.** State that the entry key is `<owner>__<repo>__<issue number>`, the default of `/sc:closeout --entry-key` (`src/superclaude/commands/closeout.md:38`). Or state that 795 owns that format and closeout follows it. 795 says `--key <key>` without defining a key. The Task title rule `<owner>/<repo>#<N>` (`WORKER-CONTRACT.md:97`, PR 988) is a separate format.
3. **Name the session-fact source for S02-F19.** Under "Watch out", say the worker and coordinator links come from the handoff record of PR 968 (`src/superclaude/cli/issue_pipeline/handoff.py`: `claim.session_id`, `coordinator_id`, `execution.dispatch_id`, `execution.run_id`). The entry should store only `session_id` (FR-46) and build the links at render time. This keeps a second store of session facts from appearing.
4. **Note the two shipped consumer copies.** Under "Relevant files", list `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (`cmd_entry`, line 1097) and its plugin twin, with the byte test `tests/commands/test_closeout_command.py:135` (PR 1025). Any `settle.sh` change made with 795 (for example, closing U1 or removing the `surface_absent` fallback text) must touch both copies, or CI fails, as it did before PR 1038.
5. **Optional: tie the milestone list to existing triggers.** Say which of the six milestones (plan done, blocked or asking, PR opened, review rounds, PR ready, merged) hook onto existing events: Status moves through `issue-pipeline advance` or `complete` (`cli.py:481`, `complete.py:59-66`, PRs 944 and 946); the post-merge merge check in `WORKER-CONTRACT.md:357` (PR 1012); and handoff `state` changes (PR 968). This makes the "exactly one write per milestone" test concrete.


## 5. Codegraph

Codegraph: index_state=fresh, checked_at=2026-12-02T17:02:56Z; degraded: none

Note: the index covers this worktree's checkout (branch `Coordinator`, head `e20e8cce6`, 2026-11-26). That checkout predates every PR in this slice. The one lookup (`codegraph_search report_entry`) returned only the fake command in `tests/skills/test_closeout_protocol.py:396`. All findings were therefore grounded with `git grep` and `git show` on `origin/integration@347d0049d`, not with the graph.

