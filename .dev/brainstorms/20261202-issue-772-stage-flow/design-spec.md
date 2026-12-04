# Design: stage flow through the issue watcher, issue 772

Grounding: index_state: fresh (0 added, 0 modified, 0 removed), checked_at 2026-12-02T05:54:50Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-772, access mcp. Tools used: `codegraph_status`, `codegraph_node` (symbol `handoff_create_command`, and the outline of `cli.py`), `codegraph_callers` (`_input_entry`: one caller, `action` at `cli.py:215`), `codegraph_impact` (`handoff_create_command`: only itself; the command is registered through a click decorator the graph does not follow, so this is a lead and `graph:empty` applies to any wider consumer claim), `codegraph_files` (`issue_pipeline` holds 12 modules). The markdown files (claim reference, worker contract, launch prompt, templates, worker brief) are not indexed and were read directly. Nothing was run or tested.

Inputs: `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` (the merged spec; its adversarial status is partial) and `.dev/issues/772/issue-summary.md`. Type: architecture. Format: spec. This document writes no implementation code; code-shaped blocks are interface definitions only.

Facts below were read in this run unless marked "(advocates)", meaning an advocate in the debate read it and this run did not re-read it.

## 1. What this design decides

The merged spec left seven open items (O-1 to O-7) and recommended a check that still depended on a model remembering to run it (R-C13). One fact removes most of that problem.

**Key fact.** The coordinator adopts only issues the watcher claimed with `--stage` (`WORKER-CONTRACT.md:328`), and the claim's own final output says a claim the watcher did not make is never adopted (`claim.md:183`). So every record the coordinator validates at H2 is a watcher stage claim, and the stage and level stored in the record are known to be real. The check at H2 therefore needs no flag and no marker. This also answers the merge's open question about a manual claim being checked against the plan row: a manual claim is never adopted, so the coordinator never checks one.

| # | Decision | Choice | Replaces in the merged spec |
|---|---|---|---|
| D1 | Where the check logic lives | One pure function and one data table in `src/superclaude/cli/issue_pipeline/stage_steps.py`; a read-only verb `steps-check` in `cli.py` | Kept (R-C1, R-C7) |
| D2 | Who calls it | Three callers: claim Wave 5 (early, repairs once), coordinator H2 (authoritative, every adopted record, no flag), coordinator level-none adoption (report only) | R-C13 resolved as a coordinator check; O-6 closed |
| D3 | `handoff-create --check-steps` | Not built. H2 covers every adopted record, so the flag would only duplicate it | R-C9 dropped |
| D4 | Check bound to the hashed bytes | `steps-check` prints `ok sha256=<hex>` of the exact bytes it checked; H2 compares that value with the stored hash | New; replaces the same-byte rule inside `handoff-create` |
| D5 | Level none | A refusal is reported and never blocks the start | O-7 closed (recommended default kept: the owner did not answer on 2026-12-02; the owner may still choose fail-closed) |
| D6 | Blocked claim followed by a move to Implement | The `continue.md` branch of Wave 8 runs only when the open handoff's outcome is `ready` | O-2 closed |
| D7 | Blocked claim recovery | Documented path: a person settles the record, then re-runs the same claim | O-1 closed |
| D8 | Worktree copy not hashed | Accepted gap, stated in the contract and the risks | O-3 closed |
| D9 | Full Submit brief head conflict | A prerequisite of amendment A5; no change now | O-5 closed |
| D10 | Full sentence and "unstaged" | The sentence of R-D1 stays; the same scoping goes into `launch-prompt.md:36` | R-D7 resolved |
| D11 | Section 14.4 sentence | Reworded so it no longer contradicts the coordinator's continuation | R-A3 corrected |

## 2. Component map

| Component | File | Change |
|---|---|---|
| Check logic | `src/superclaude/cli/issue_pipeline/stage_steps.py` (new) | `STAGE_CHAINS`, `check_next_steps`, reason constants |
| CLI verb | `src/superclaude/cli/issue_pipeline/cli.py` | New `steps-check` command beside `handoff-create` (`cli.py:166-260`); reuses `_run_record` (`cli.py:40-50`) |
| Claim | `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | New Wave 5 step after step 4 (`:105`); blocked branch in Wave 8 (`:159`); `continue.md` guard (`:172`); Final output bullet (`:183-187`); `W-NEXT-STEPS-INVALID` remedy row |
| Contract | `src/superclaude/core/WORKER-CONTRACT.md` | H2 sentence (`:337`); level none adoption sentence (`:330`); relaunch sentence (`:331`) |
| Brief | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` | Relaunch line (`:27`) |
| Launch prompt | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` | Worktree wait paragraph and plan exception (`:31-33`); "stage nothing" scoping (`:36`) |
| Full meaning | `SKILL.md:17`, `commands/issue.md`, `refs/chains.md`, `claim.md` Wave 5 step 3, `docs/designs/issue-watcher-status-pipelines.md` | One sentence in five files |
| Stale text | `commands/issue.md:49` and the docs listed in section 1 of the merged spec | Corrected |

No change to `cycle.py`, `record.py`, `launch.py`, `END_STATUS`, `STAGE_MOVES` or `orca_worktree.py`.

## 3. The check

### 3.1 Data

`STAGE_CHAINS` maps a stage and a level group to the allowed command sequences. Level groups: `single` (levels `none` and `worktree`, claim.md `:103` "every stage runs only its own command") and `chain` (levels `full` and `full-submit`, the table of `refs/chains.md`).

| Stage | `single` | `chain` |
|---|---|---|
| research | `/sc:research` | `/sc:research` |
| spec | `/sc:design`, or `/sc:brainstorm` then `/sc:design` | (`/sc:design`, or `/sc:brainstorm` then `/sc:design`), `/sc:workflow`, `/sc:implement` |
| plan | `/sc:workflow` | `/sc:workflow`, `/sc:implement` |
| implement | `/sc:implement` | `/sc:implement` |
| debug | `/sc:troubleshoot` without `--fix` | `/sc:troubleshoot` with `--fix` |

Source of each row: `claim.md:103` (stage commands, the two spec routes by the `spec-route:` line, `--fix` only at full) and `launch-prompt.md:52-73` (stage blocks). The data structure is a mapping from `(stage, group)` to a tuple of allowed sequences, each a tuple of command names; the `--fix` rule is a separate field of the debug row, not part of the command name.

### 3.2 Function

Interface: `check_next_steps(text: str, stage: str, level: str) -> str | None`. It returns `None` when the file is valid and one closed reason otherwise. It never raises on bad content and never echoes file text.

Level spelling is one rule: inside the module and the verb the levels are `none`, `worktree`, `full`, `full-submit`. The `Level:` line value `full --submit` (`templates/next-steps.md:6`) maps to `full-submit` on input.

Order of checks (the first failing check decides the reason):

1. Decode. Bytes that are not UTF-8, or more than 64 KiB: `next-steps-unreadable`. The 64 KiB figure is a design choice, not read from code; the implementer may set another value and must state it in the module.
2. Headers. Exactly one `Stage:` line and exactly one `Level:` line (the template, `next-steps.md:6`). Zero or several of either, or a value that does not equal the argument after level mapping: `next-steps-stage-mismatch` or `next-steps-level-mismatch`.
3. Steps. A step is a line that starts with a number, a point and a backticked command (the template shape, `next-steps.md:10,12`). The command name is the first slash-command token inside the first backticks. The one allowed non-slash step is the criteria `append` in the exact closed form of `launch-prompt.md:16`; the matcher skips it. Any other step that is not a slash command, or a sequence not in the allowed set for the stage and group: `next-steps-chain-mismatch`.
4. Fix flag. `/sc:troubleshoot` carries `--fix` exactly when the group is `chain`: otherwise `next-steps-fix-mismatch`. Flags other than `--fix` are not compared (stated in code as `shortcut: flags other than --fix are not checked, upgrade if a wrong flag ever reaches an agent`).
5. Boundary. The `Plan boundary:` line must read `after step <K>` or `before step 1`. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (`claim.md:105`); when the chain has no such step, `<K>` is the number of the final numbered step, including an allowed criteria append (terminal-chain rule). A first step that is itself the implementation step gives `before step 1`. Any other value: `next-steps-boundary-mismatch`.

A missing file is `next-steps-missing`, decided by the verb before the function is called.

### 3.3 Verb

`superclaude issue-pipeline steps-check --next-steps <path> --stage <stage> --level <level>`.

- Reads the file once into memory; the function checks that snapshot and the verb hashes the same snapshot.
- Success prints `ok sha256=<64 hex>` and exits 0.
- A refusal prints `refused:<reason>` and exits 1, through `_run_record` (`cli.py:40-50`). That helper catches only `ApprovalError`, so the module raises a subclass or the verb maps its reasons to `ApprovalError`; the implementer picks one and keeps the printed form (`refused:<reason>`).
- Read-only: it writes no file and takes no lock.

Reasons are the six names of section 3.2 plus `next-steps-missing` and `next-steps-unreadable`, all valid under `_CODE = [a-z][a-z0-9-]{0,63}` (advocates, `handoff.py:97`).

### 3.4 Coupling tests

- `STAGE_CHAINS` equals the table of `refs/chains.md`, reusing the row parse of `tests/skills/test_issue_protocol.py:1365-1386` (advocates).
- The `--fix` rule, the two spec routes, the append form and the boundary rule are read from the text of `claim.md:103-105` and `launch-prompt.md:16`, so a reword of those lines fails a test (closes the gap the probe named as INV-008).

## 4. Call flow

```text
watcher claim -> /sc:issue --claim N --pipeline L --stage S
  Wave 5 step 2   write next-steps.md
  Wave 5 step 4   write Plan boundary line
  Wave 5 step 4b  NEW: steps-check (every --stage claim, every level)
        ok        -> go on (Wave 5 step 5 render prompt, Wave 6, 7, 8)
        refused   -> rewrite next-steps.md once from the template, check again
                     second refusal -> warning W-NEXT-STEPS-INVALID
                       level none:      print warning, claim ends (no Wave 8)
                       worktree/full:   skip Wave 7, Wave 8 writes outcome=blocked
  Wave 8          handoff-create (unchanged flags)

coordinator wake (every record whose outcome is ready)
  H2 Validate     existing checks + NEW: steps-check on the claim's copy
                  with the record's stage and level; compare printed sha256
                  with the stored hash.  refused or mismatch -> report, start nothing
  H3 .. H10       unchanged

coordinator, level none adoption
  before adopt-create: steps-check with the stage taken from claim-status
  live Status and level none.  refused -> report only; the start goes on
```

Why the order: the Wave 5 call is the early, cheap repair that gives the person feedback at claim time. The H2 call is the authority: a model that skips the Wave 5 step, or writes a ready record from an unchecked file, is stopped at H2, which the coordinator runs on every record. Neither call depends on a flag.

### 4.1 Wave 5 text (design of the new step)

After step 4, "Run `superclaude issue-pipeline steps-check --next-steps <D>/next-steps.md --stage <stage> --level <L>` for every `--stage` claim. On `refused:<reason>`, write `<D>/next-steps.md` again from `templates/next-steps.md` and check again, once. A second refusal is a warning, never a STOP: print `W-NEXT-STEPS-INVALID <reason>`. At `--pipeline none` the claim then ends as it does today (no Wave 8). Otherwise skip Wave 7 and write the Wave 8 handoff with `--outcome blocked --reason <reason>` (the code printed after `refused:`, which already starts with `next-steps-`; no second prefix is added), `--worktree-status none` and without `--path`, `--branch`, `--match-key`, `--launch-prompt`, `--next-steps` and `--issue-summary` (the form of `claim.md:159`)." The repair must not rewrite a file already bound to an open handoff.

Remedy row for `W-NEXT-STEPS-INVALID`: "the claim could not produce a valid step file; a person settles the blocked handoff with `handoff-mark --to settled`, then re-runs the same claim by hand; for every Status except Implement the watcher does not re-dispatch a claimed issue (only an approver's move to Implement re-arms it, `cycle.py:1101-1114`, section 5 O-1)".

### 4.2 Final output

A handoff written with outcome `blocked` prints no `Level:` line and not the "the coordinator starts the agent" sentence (`claim.md:183`); it prints the reason and the settle command. The pinned `written` bullet test (`tests/skills/test_issue_protocol.py:1034-1039`, advocates) is left alone.

### 4.3 H2 and level none sentences (contract)

H2 gains: "For every record, run `superclaude issue-pipeline steps-check --next-steps <the claim's copy of next-steps.md> --stage <the record's stage> --level <the record's level>`. The printed `sha256` must equal the stored hash. A refusal or a different hash is reported to the person and nothing starts." The existing hash comparison stays; the new call binds the check to the same bytes.

Level none (`WORKER-CONTRACT.md:330`) gains: "Before `adopt-create`, run `steps-check` with the stage derived from the fresh `claim-status` live Status through the Status table below and the level `none`. A refusal is reported to the person; it does not stop the start, because the brief is built from the table and the file's chain is not run (`worker-brief.txt:35-45`)."

## 5. State and recovery

Facts: a `claimed` entry is skipped for every Status except Implement (`cycle.py:1101-1112`, advocates and this run's probe); `_RESETTABLE` is `abandoned` and `unknown` only (`record.py:483`, advocates); an unsettled handoff blocks the next one (`handoff.py:434-435`, advocates); the adoption row is keyed by issue and stage and is created only at H6, after H2 (`WORKER-CONTRACT.md:341`).

- **O-1 closed (D7).** A blocked claim leaves the watcher entry `claimed` with no agent, exactly as a failed Wave 7 does today (`claim.md:159`). Recovery: a person settles the blocked record with `handoff-mark --to settled` (allowed from `handed-off` for failed and blocked outcomes, `WORKER-CONTRACT.md:337`), then re-runs the same claim by hand (`/sc:issue --claim N --pipeline L --stage S`). The watcher does not re-dispatch it: its `claimed` entry is skipped for every Status except Implement (`cycle.py:1101-1112`), and settling the handoff does not change that entry. The re-run is not on the watcher's path and is not refused (`claim.md:43`: a re-claim is allowed and idempotent), and with no open handoff it writes a new one (`claim.md:161`). The coordinator adopts that handoff through the `claimed` entry and the handoff record (`WORKER-CONTRACT.md:335-338`). No adoption row was created for the blocked record, because `adopt-create` runs at H6 after H2, so the blocked record itself does not cause `already-started`. This holds only when no earlier attempt at the same issue and stage created a row: the adoption row is keyed by issue and stage only and nothing retires it (`WORKER-CONTRACT.md:341`), so after any earlier started attempt the re-run still gets `already-started`, starts nothing and a person decides. This path is reasoned from the code and contract text and has not been observed (`claim.md:174`, observation AC-11 is still open). It needs no code.
- **O-2 closed (D6).** `claim.md:172` writes `continue.md` for a re-armed Implement claim when "a handoff for the issue is already open". A blocked or failed open handoff never starts an agent, so `continue.md` would sit in a worktree with no agent. Design text for `:172`: "Only when that open handoff's outcome is `ready` (read it with `handoff-show`); when it is `failed` or `blocked`, write nothing, print the stored reason and say a person settles the record first."
- **O-3 closed (D8).** H2 hashes the claim's copy only; the worktree copy is compared only for the launch prompt at H6 (`WORKER-CONTRACT.md:337,341`). The checked file and the file the agent reads can differ in a reused worktree. Accepted and stated in the risks; a hash of the worktree copy at H6 is a possible follow-up issue, not part of this one.
- **O-5 closed (D9).** At `full-submit` the brief head says `Local commit: not authorized` (`worker-brief.txt:22`) while the submit block commits (`launch-prompt.md:47`). The coordinator refuses `full-submit` until amendment A5 (`WORKER-CONTRACT.md:338`). Design rule: the A5 change must also move the `Local commit:` line out of the shared head for that level, and the test that keeps the head equal to contract section 5 moves with it. Nothing changes now.

## 6. Text design

### 6.1 Full (one sentence, five files)

Final sentence, word for word, from the merged spec (R-D1): "`full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges."

Placement: `SKILL.md:17`, the `--pipeline` row of `commands/issue.md`, "Stage chains by level" in `refs/chains.md`, `claim.md` Wave 5 step 3, the design table and section 14.4. It contains the literal pinned at `tests/skills/test_issue_protocol.py:1026` (advocates). It stays out of `launch-prompt.md:36`, because the tests at `test_issue_protocol.py:405-422` (advocates) allow publication tokens only in the submit block. The A5 refusal stays outside the sentence.

Manual versus watcher, named once in the same five files: a manual claim's steps come from the recommended chain and its level may be picked from the issue (`claim.md:102,104`); a watcher claim's steps come from the stage table and its level is the Pipeline value (`launch.py:139-142`, advocates).

### 6.2 "Unstaged" (D10)

Commands inside a Full chain stage `.dev/tasks/` (`sc-implement-protocol/refs/commit-step.md:135`, `refs/managed-workspace.md:36`; checked by the orchestrator in this run). `launch-prompt.md:36` today says "Leave all changes in the working tree and stage nothing." Design change: "Leave all changes in the working tree and stage nothing yourself; the commands you run may stage `.dev/tasks/`." The first words stay `Level: full.` (`test_launch_prompt_handoff.py:233-251`, advocates), and no publication token is added.

### 6.3 Relaunch line, one line, three places

`worker-brief.txt:27`, the last sentence of `WORKER-CONTRACT.md:331` and design `:66` and `:80` take the line of R-T1 of the merged spec. Each clause is true against the code read in this run: only a live Status of Implement leaves the skip (`cycle.py:1101-1112`, advocates); the re-arm source rule reads the last Status the watcher saw (`predicates.py:337-355`, read in this run); the continuation needs the recorded move, a fresh `claim-status` read and an idle, empty prompt (`WORKER-CONTRACT.md:364`, read in this run); a dead worker is not relaunched (`:366`, read in this run). The tests that move: `tests/issue_pipeline/test_brief.py:30,313-320`, `tests/skills/test_worker_contract.py:3992` (advocates). Add a test that "move the Status back to an allowed value" appears in none of the four files.

### 6.4 Section 14.4 sentence (D11)

The merged spec's sentence "only the agent's chain starts the next stage" conflicts with the coordinator's continuation of a person's move (`WORKER-CONTRACT.md:364`). Replace it with: "Status moves mirror progress. A stage chain runs only inside one agent session. After In review, a person's move to Research, Spec, Plan or Debug does not start a new run; the coordinator sends that stage's command into the live session. The watcher launches once per approval and re-arms only for Implement."

### 6.5 Worktree with Plan

Wait paragraph (`launch-prompt.md:31`) opens: "For stages other than `plan` and `implement`, and for a claim with no stage block below, when the plan exists, print its path and the words `Waiting for approval`, then wait." Plan exception (`:33`) becomes: "For the stage `plan`, the tasklist package is the last step: write `.dev/issues/<N>/result.md`, print no wait line and end your turn. Any later Implement instruction is handled only under the coordinator's Continuation of Implement rule." The Implement exception stays. Also fix the Final-output text at `claim.md:183` (worktree: "waits for a person to approve the plan") for the plan stage: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." Same fix in `docs/user-guide/commands.md:338` and `docs/designs/sc-issue-claim-pipeline-flag.md:232`.

## 7. Tests

New:

| Test file | Asserts |
|---|---|
| `tests/issue_pipeline/test_stage_steps.py` (new) | One accepted fixture per stage and level (5 x 4), both spec routes, the closed append form; one rejected fixture per reason; header-first ordering; terminal-chain boundary; level mapping `full --submit` to `full-submit`; no reason echoes file text |
| `tests/issue_pipeline/test_steps_check_cli.py` (new) | `ok sha256=<hex>` equals the hash of the file bytes; `refused:<reason>` with exit 1; the verb writes nothing |
| `tests/skills/test_issue_protocol.py` | Table equals `chains.md`; rules read from `claim.md:103-105` and `launch-prompt.md:16`; the Full sentence identical in five files and "one local commit" in none; Wave 5 names `steps-check`; the blocked Final-output bullet; `continue.md` guard text |
| `tests/skills/test_worker_contract.py` | H2 names `steps-check` and the sha256 comparison; level none sentence; relaunch sentence |

Moved (change with the text): `tests/issue_pipeline/test_brief.py:30,313-320`; `tests/skills/test_worker_contract.py:3992` and `:4273-4278`; `tests/skills/test_issue_orca_worktree.py:1294-1303`; `tests/commands/test_issue_command.py:251` (it pins "always passes `--pipeline none`" and fails when `commands/issue.md:49` is corrected; advocates and orchestrator).

Kept as pins, no new watcher tests: `tests/issue_watch/test_cycle.py:5542-5588`, `:5752-5760`, `:6029-6040` (advocates).

Fixtures come from `templates/next-steps.md` and the chain table, not from the code under test. No real stage claim's `next-steps.md` was read. Before the module merges, one real claim per stage must be run and its file must pass; otherwise the check can refuse a real file worded differently from the template (it fails closed, and H2 reports it).

## 8. Order of work for the plan

1. `stage_steps.py`, the verb, their tests, the coupling tests.
2. Text edits to `claim.md` (Wave 5, Wave 8, `:172`, Final output) and the contract (H2, level none) with their tests.
3. Relaunch line, Plan wording, Full sentence, stale-text fixes, with the moved tests.
4. `make sync-dev` and `make verify-sync`; stage `src/` and `docs/` only, never `.claude/`.

## 9. Risks and residual gaps

- A real stage claim may word a step differently from the template; the check then refuses it (fails closed). Mitigation: step 1 of section 7 above, one real claim per stage.
- The H2 check is a coordinator duty written in prose. A coordinator that skips it is the same failure one level up. It is a smaller surface than a claim model (one agent, one duty list, already tied to hash comparison), but the design does not claim it is mechanical. A mechanical alternative, a `steps_checked` field in the handoff record written by a verb, needs a schema change and is not chosen.
- Level none: the file can change between the check and the start; there is no hash at none (`WORKER-CONTRACT.md:330`).
- Worktree copy not hashed (section 5, O-3).
- The Full meaning still has copies outside the five files (`HOW-WE-WORK.md:301` and its plugin copy, the user guide, two designs). They are aligned by review (R-D9 of the merged spec) and can drift again.
- The coordinator's continuation after In review for a level none worker is UNVERIFIED (whether that worker is still alive after `worker_done`).
- What a re-armed Implement claim starts at a governed level when the earlier handoff is already settled is UNVERIFIED (`claim.md:172` covers only an open handoff).
- The watcher caps candidates at 10 and launches at 50 a day (`cycle.py:33-46,943-952`, advocates); these are launch controls, not cost limits. Completion is not atomic with a person's Status move (`complete.py:22-28`, advocates).
- The 64 KiB limit of section 3.2 is a design choice with no source.

## 10. Owner decisions

Only the owner answers these; the design recommends. Each answer line says what it does.

**Status of the answers, 2026-12-02: decided.** The owner answered in chat on 2026-12-02 at 13:19 UTC, in the owner's words: "decision 3 - a1 b) add unattended implement c) one new module checked d) current full + submit allows commits". The coordinator's reading of that, which this design follows: (a) a1, keep the chains as built; (b) b2, add a build at level none, which needs an unattended `/sc:implement` and is its own issue, 1077 (https://github.com/IronbellyOrg/IronClaude/issues/1077); (c) c1, the one new module and verb; (d) d1, Full keeps its current meaning, and Full Submit already allows commits through `/sc:pr-submit`, with no change to the launch guard. The extra question below was not answered, so its recommended default stays. This design stays a design: nothing is implemented, and the build at level none belongs to issue 1077, not to this issue.

**(a) Does Status movement only show progress, or does it drive chaining?**
- **Decided: a1** (owner, 2026-12-02 13:19 UTC): keep the chains as built at `full` and `full-submit`. No code change; one launch per approval.
- a2: every stage runs alone and a person's move starts the next. Needs the re-arm extended to all Statuses and the adoption key reworked; reverses issue 891.
- a3: extend chains to Research and Debug. Speculative; Debug would feed `/sc:implement` with code no person read.

**(b) Does the Implement stage answer "should a build step exist"?**
- **Decided: b2** (owner, 2026-12-02 13:19 UTC, "add unattended implement"): add a build at level none. It needs an unattended `/sc:implement`, so it is moved to its own issue, 1077 (https://github.com/IronbellyOrg/IronClaude/issues/1077). This design adds no build at level none: until 1077 is delivered, level none still ends `implement_level_none` (`cycle.py:1016-1021`) and the Implement stage works at the governed levels as built. Requirement R-B1 of the merged spec (no code here) therefore stands for this issue.
- b1: the Implement stage is the build step and level none stays without a build. Not chosen.
- b3: add a separate Build Status. Duplicates the submit block.

**(c) Where should the code check sit?**
- **Decided: c1** (owner, 2026-12-02 13:19 UTC, "one new module checked"): this design (module, verb, Wave 5 call, H2 call, level none report). Covers every adopted stage claim; adds a module, a verb and edits to two primitives.
- c2: inside `orca_worktree.py prompt`. Skipped for kept prompts and level none.
- c3: only in `handoff-create`. Misses level none, and a refusal writes no record.
- c4: tests only. No runtime protection.

**(d) Which meaning of Full?**
- **Decided: d1** (owner, 2026-12-02 13:19 UTC, "current full + submit allows commits"): Full keeps its current meaning, the sentence of section 6.1, a text-only change. Full Submit already allows commits through `/sc:pr-submit`, so the launch guard does not change.
- d2: Full plus one local commit. Needs the launch guard to allow a commit, which `SKILL.md:108` says is never unlocked, and conflicts with `worker-brief.txt:22`.
- d3: every stage alone at full. Only coherent with a2.

**One more question for the owner (C-012 / O-7): at level none, should a bad chain in `next-steps.md` stop the start? Not answered on 2026-12-02; the recommended default below stays (report only, no stop). The owner may still change it.**
- Yes, stop on every refusal: safest, but a typo in a file that level none never runs would block the work.
- No, report only (recommended, section 4.3): the brief is built from the fixed table, so the file's chain is not run; the person is told.

## 11. Deviations from the merged spec

- R-C9 (`--check-steps` on `handoff-create`) is dropped; H2 covers every adopted record.
- R-C13 is built as a coordinator check at H2 without a flag or marker, which closes O-6.
- `steps-check` prints `ok sha256=<hex>` (the merged spec printed `ok`); this binds the check to the hashed bytes.
- The section 14.4 sentence of R-A3 is reworded (section 6.4).
- R-W1 and R-W2 are kept; the Final-output and docs fixes for the plan stage are added (section 6.5).
- Open items O-1 to O-7 are closed here, each with the recorded reason; O-4 is closed by D5 (the stage comes from the live Status, and at level none a mismatch is only reported).

No `/sc:implement` or `/task` was run, and no application code was written.
