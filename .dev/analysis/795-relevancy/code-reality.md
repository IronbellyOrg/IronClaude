# Issue 795 relevancy: code reality (src/superclaude and tests)

- Command: `/sc:analyze src/superclaude tests --focus architecture --depth deep --format report`
- Question: is issue 795 (Coordinator C14: report entry content, milestones-only updates, removal at close; `superclaude orchestrator report-entry --closed`; `superclaude orchestrator` command group) still relevant given today's code?
- Refs checked: working tree on branch `Coordinator` (HEAD) and `origin/integration` (fetched read-only).
- Analyst: code-reality (one of seven parallel analysts). Report-only.

## 1. Existence table

Refs: `HEAD` = branch `Coordinator` at `e20e8cce6`; `INT` = `origin/integration` at `347d0049d` (fetched 2026-12-02); `ARCH` = `origin/clayphi/archive-orchestrator-655-20261120` at `d7d645ddd` (the archive branch that holds the rolled-back PR 684 tree). `INT` is well ahead of `HEAD` on the paths below (`git diff --stat HEAD origin/integration`: 27 files, +3053/-208 across issue_watch, issue_pipeline, sweep, observe, sc-closeout-protocol and main.py), so `INT` is the authority; `HEAD` is given where it differs.

| Thing | Exists | Ref | Evidence (file:line) |
|---|---|---|---|
| `superclaude orchestrator` click group | **no** | INT, HEAD | `src/superclaude/cli/main.py:18` (root group) and `:559`-`:600` (INT) register `eval, swarm, recommend, init-lite, reflect, issue-watch, issue-pipeline, sweep, review, observe, estimate`; no `orchestrator`. HEAD stops at `observe` (`main.py:596`). Every `orchestrator` hit under `src/superclaude/cli/` is the unrelated `audit/tool_orchestrator.py` or `eval/orchestrator.py`. |
| `report-entry` verb (any group) | **no** | INT, HEAD, ARCH | `git grep report[-_]entry` over `src`/`tests` finds only callers and fakes (rows below), never a definition. ARCH: also no definition; only reader comments (`agent-work-report/scripts/common.py:136`, `check.py:77`, `run.py:688`). |
| Report entry store (`.dev/coordinator/orchestrated/<owner>__<repo>__<N>.json`, `closed/`, `info/`) | **no** (INT, HEAD); reader-side only in ARCH | INT, HEAD, ARCH | `git grep '\.dev/coordinator'` over INT and HEAD `src`/`tests`: no hit. ARCH `common.py:59`-`:62` (`state_dir()` = `<repo>/.dev/coordinator`), `:133`-`:155` (layout and field list). |
| Work report skill `agent-work-report` (the reader of entries) | **no** (INT, HEAD); **yes** in ARCH | ARCH | ARCH `src/superclaude/skills/agent-work-report/` (SKILL.md, config.json, 18 scripts, 7 templates) and `tests/skills/test_agent_work_report.py`. `git ls-tree` of that path on INT and HEAD returns nothing. PR 684 merged 2026-11-20T02:01:07Z, then rolled back (issue snapshot line 8; SPEC.md:786 per snapshot line 27). |
| `/sc:closeout` caller of `report-entry --closed` | **yes** | INT, HEAD | INT `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1138` (probe `report-entry --help`), `:1143` (call `--key "$key" --closed`), `:1145`-`:1162` (first-word `moved` / `already_closed` / `no_entry`, else `entry_command_failed`). HEAD `settle.sh:1037`, `:1042`. |
| Closeout fallback when the verb is absent | **yes** | INT | `settle.sh:1139` prints `ENTRY escalated ... why=surface_absent`; `refs/settle.md:55` (user text), `:110` (U1 unverified). |
| Closeout entry key default `<owner>__<repo>__<N>` | **yes** | INT | `src/superclaude/commands/closeout.md:38`; same naming as ARCH `common.py:134`. |
| Test fake of `superclaude orchestrator report-entry` | **yes** | INT, HEAD | INT `tests/skills/test_closeout_protocol.py:397`-`:408` (`FAKE_SUPERCLAUDE`), `:2891` (asserts the call line). HEAD `:396`-`:399`, `:2675`. |
| Observer (`superclaude observe`) reading entry files or an allowlist | **no** | INT | `src/superclaude/cli/observe/adapter.py:1`-`:7` ("only three argv shapes"), `:29` (`worker-list`), `:32` (`check --types question`); no file source except `--fixture` (`parse.py:809`). `git grep -i 'allowlist|recommend|suggested'` in `cli/observe`: no hit. |
| Watcher per-issue "entry" in `dispatch.json` | **yes** (different thing) | INT | `src/superclaude/cli/issue_watch/record.py:1` (`dispatch.json`), `:37` (`ENTRY_STATES` pending, launched, unknown, failed, abandoned, claimed), `:72` (`class Entry`). |
| Milestone writers today (claim, stage advance, complete) | **yes** (no entry write) | INT | `issue_pipeline/cli.py:421` `complete` (posts result comment, moves Project Status; `complete.py:1`-`:25`), `:481` `advance`, `:313`/`:358` `record-create`/`record-mark` (approval rows, `approval_record.py:1`-`:20`). None mentions an entry or the report. |
| `superclaude orchestrator --help` answers "No such command" | **yes** (inferred) | INT | No registration in `main.py`; click's default for an unknown name is "No such command" (pattern pinned for `prd` at `tests/cli/test_cli_registration.py:113`). Not executed in this run: UNVERIFIED by a live call. |

## 2. Current readers and writers of report entries

**Writers:** none on any ref. No code on INT, HEAD or ARCH creates or updates an entry file. ARCH documents that `superclaude orchestrator report-entry` "writes them" (`common.py:136`), but that verb was never in the tree.

**Readers / movers:**

| Component | Ref | What it reads | What it writes | Evidence |
|---|---|---|---|---|
| `/sc:closeout` entry step (`settle.sh entry`) | INT, HEAD | `gh pr view --json mergedAt`; then the exit code and first stdout word of `superclaude orchestrator report-entry --key <key> --closed` | nothing itself; one `ENTRY <status> key=...` line | INT `settle.sh:1124`-`:1163`; contract `docs/designs/sc-closeout.md:66` (D10), `:369`-`:375`, `:631` (U1) |
| `agent-work-report` (the work report skill) | ARCH only | `.dev/coordinator/orchestrated/*.json`, `orchestrated/info/*.json`, `orchestrated/closed/*.json` | moves a closed entry into `closed/` and adds `closed_at`, `close_reason` (`run.py refresh`) | ARCH `common.py:133`-`:155`, `run.py:680`-`:695`; `check.py:72`-`:80` (`template_problems(..., orchestrated=True)`, "its `report-entry` verb checks with it") |
| `superclaude observe` (the observer) | INT | Orca `orchestration worker-list --json --limit 100`, `orchestration check --all --types question --run <id> --json`, `skills list --json` discovery | `--snapshot` file only | INT `observe/adapter.py:1`-`:7`, `:29`-`:32`; `commands.py:213` |
| `superclaude sweep` | INT | Orca `run-current`, `worker-list`, `worker-show`, `task-list`, `worktree ps` | its report file and run ledger JSON | INT `sweep/probes.py:55`-`:78`; `sweep/ledger.py:1`-`:6` |
| issue watcher (`issue-watch`) | INT | GitHub, its own `dispatch.json` | `dispatch.json` per-issue `Entry` rows (state machine incl. `claimed`) | INT `issue_watch/record.py:1`, `:37`, `:72`, `:96` |
| issue pipeline (`issue-pipeline complete`, `advance`, `record-*`) | INT | GitHub Project items; approvals dir | result comment, Project Status, approval rows | INT `issue_pipeline/complete.py:1`-`:25`; `approval_record.py:1`-`:20` |

Net: the only live code that touches "report entry" today is the closeout caller, and on every install it ends at `surface_absent` (`settle.sh:1138`-`:1140`). The entry file format exists only as reader-side comments on the archive branch.

## 3. Reuse candidates

| Candidate | Ref | Why it fits 795 | Evidence |
|---|---|---|---|
| `FileStore(<dir>).lock()` (exclusive non-blocking flock) from the watcher | INT | Gives one-writer-per-entry and a `lock-held` answer for concurrent milestone calls; already reused outside the watcher by `approval_record.py` without editing `record.py`. 35 callers (codegraph, HEAD). | INT `issue_watch/record.py` (`FileStore`), `issue_pipeline/approval_record.py:14`-`:18`, `:32` (import) |
| `write_prepared_bytes` atomic write + directory sync | INT | Idempotent, crash-safe entry write and the `closed/` move. | INT `swarm/atomic.py:14`; used the same way in `approval_record.py:18`, `:33` |
| `issue_pipeline` click group pattern (`@click.group(name=...)`, `_run_record` JSON-returning wrapper, deferred `main.add_command`) | INT | Template for a new `orchestrator` group with closed-word output. | INT `issue_pipeline/cli.py:40`, `:61`; `main.py:581`-`:583` |
| Archived entry layout and field list | ARCH | Ready-made schema and path (`.dev/coordinator/orchestrated/<owner>__<repo>__<N>.json`, `closed/`, `info/`) that matches closeout's key default and its `moved` word. | ARCH `common.py:133`-`:155`; INT `closeout.md:38` |
| Archived `template_problems(..., orchestrated=True)` | ARCH | The validator the verb was meant to call on every write (S04-F33 "through the template"). | ARCH `check.py:72`-`:80` |
| Existing closeout fake and tests | INT | Already pin the CLI shape `orchestrator report-entry --key k --closed` and the three first words; 795's command can be checked against them directly. | INT `tests/skills/test_closeout_protocol.py:397`-`:408`, `:2891` |
| Milestone hook points that already run | INT | `issue-pipeline complete` (result posted, Status moved) and watcher `claimed` state are natural "claim" / "PR ready" milestones; no new trigger needed. | INT `complete.py:1`-`:25`; `record.py:37` |

## 4. Collisions

| # | Collision | Ref | Evidence | Effect on 795 |
|---|---|---|---|---|
| C1 | **"remove at close" vs closeout's `moved`.** 795 says the entry is removed at close and "gone after close". Closeout expects `--closed` to answer `moved` or `already_closed`, i.e. the entry survives in a closed place; ARCH moves it into `orchestrated/closed/` and adds `closed_at`, `close_reason`, and its daily run reads `closed/` again. | INT, ARCH | snapshot lines 14, 18, 19; INT `settle.sh:1149`-`:1155`; `docs/designs/sc-closeout.md:370`-`:375`; ARCH `common.py:135`, `:149`, `run.py:687`-`:695` | A literal "delete" build would make `already_closed` impossible and drop the history the report reads. 795's done-when must say "moved to closed/" (or explicitly overrule closeout's contract). |
| C2 | **Stored links vs FR-46 session_id only.** 795 Watch-out says store only `session_id` and build links at read time. ARCH's schema stores `orchestrator.link` and `worker.link` (`orca://session/<id>`). | ARCH | snapshot lines 29-30; ARCH `common.py:146`-`:147` | Reusing the archived schema as-is would break FR-46; the five fields must be re-derived. |
| C3 | **"Five fields" are not named.** 795 says "writes the five fields" but its own list (assignee, coordinator link, worker link or "no live session" with reason, last-update time) is four or five depending on reading; ARCH has ~20 fixed fields plus written parts incl. `recommend` and `suggested`, which FR-80 forbids showing. | ARCH | snapshot lines 14, 16, 30; ARCH `common.py:139`-`:149` | The allowlist acceptance check cannot be written until the five names are fixed. |
| C4 | **The word "entry".** The watcher already has per-issue `Entry` rows in `dispatch.json` with states incl. `claimed`. | INT | `issue_watch/record.py:37`, `:72` | Naming only; a new `ReportEntry` type or module beside the watcher should not reuse `Entry` / `ENTRY_STATES`. Low. |
| C5 | **Observer is Orca-only by design.** `observe` may run only three argv shapes and reads no files except a fixture; 795 wants "the observer shows exactly the allowlisted ones". | INT | `observe/adapter.py:1`-`:7`, `:29`-`:32`; `tests/observe/test_render.py:325` (header must not contain `orchestrator`) | Showing entry fields in `observe` is a new file source and changes a pinned design; it may belong to the TUI dashboard (issue 718) instead. |
| C6 | **Report skill absent.** The milestones feed a report that is not installed on INT; SPEC.md:778 marks FR-45/46/48 "blocked until the skill is restored". | INT, ARCH | `git ls-tree` empty for `skills/agent-work-report` on INT/HEAD; snapshot lines 25, 27 | 795's entries would have no reader except closeout until restore is decided. |
| C7 | **Module name `orchestrator`.** `src/superclaude/cli/eval/orchestrator.py` and `audit/tool_orchestrator.py` exist. | INT | `eval/commands.py:92`; `audit/tool_orchestrator.py:146` | No import clash for a new `cli/orchestrator/` package (different package); readability only. |
| C8 | **CLI roster test.** | INT | `tests/cli/test_cli_registration.py:31`, `:96` (subset check only) | No collision: adding a group does not fail the roster. |
| C9 | **merged_pr_log guard tests.** They assert `scripts/merged_pr_log.py` and its Orca doc never name `orchestrator`, `work report` or `agent-work-report`. | INT | `tests/merged_pr_log/test_merged_pr_log.py:815`-`:818`, `:842`-`:850` | Only a collision if 795 wires the merged-PR log; leave it independent. |

## 5. Suggested edits to issue 795

1. **Fix the close semantics (C1).** Replace "removes it when the issue closes" and "is gone after close" with "moves it to `orchestrated/closed/` and records `closed_at` and `close_reason`". Otherwise say that 795 overrules closeout's `moved` / `already_closed` contract and name who changes `settle.sh:1145`-`:1162` and `docs/designs/sc-closeout.md:370`-`:375`.
2. **Name the five fields (C3)** and list the allowlist values in the issue, with `session_id` as the only session fact stored (FR-46) and `recommend` / `suggested` excluded (FR-80). Add an acceptance check that an entry file holding `link`, `recommend` or `suggested` is refused.
3. **Name the store path and key.** State `.dev/coordinator/orchestrated/<owner>__<repo>__<N>.json` (ARCH `common.py:133`-`:135`) and the key `<owner>__<repo>__<N>` (INT `closeout.md:38`). 795 does not say where the file lives today.
4. **Add an acceptance check that runs closeout's own test fake against the real command.** Run the `settle.sh entry` cases in `tests/skills/test_closeout_protocol.py` with the real `superclaude orchestrator report-entry` instead of `FAKE_SUPERCLAUDE` (`:397`-`:408`), for a moved, an already-closed and a missing key. This closes U1 (`refs/settle.md:110`, `sc-closeout.md:631`).
5. **Add a concurrency and idempotency check.** Two milestone calls for one key at once give one write and one `lock-held` or retry answer, and a repeated milestone call writes nothing new. Reuse `FileStore.lock` and `write_prepared_bytes` (section 3).
6. **Say which "observer" is meant (C5).** `superclaude observe` reads Orca only (`observe/adapter.py:1`-`:7`). Either change the check to the TUI dashboard (issue 718) or state that 795 adds an entry-file source to `observe`, and list the design and tests that would change (`tests/observe/test_render.py:325`).
7. **State the dependency on the report skill (C6).** On INT the only reader is closeout. Say whether 795 waits for the decision to restore `agent-work-report` (SPEC.md:786, according to the issue snapshot) or ships with closeout as the only consumer.
8. **Name the milestone call sites.** For each milestone (claim, plan done, blocked or asking, PR opened, review rounds, PR ready, merged, closed), name the existing code that calls `report-entry`, for example the watcher's `claimed` transition (`record.py:37`), `issue-pipeline complete` (`complete.py`) and closeout (`settle.sh:1143`). Without this, the check "exactly one write per milestone" has nothing to test.
9. **Correct the stale reference.** `docs/designs/sc-closeout.md` cites `docs/designs/orchestrator.md` line 491, and that file does not exist on INT. Only `docs/designs/orchestrator-mode*.md` exist. Any 795 text that points there should point at the real file (this is a design-slice lead; I did not check it further).
10. **Already true, keep it:** the statement that no `orchestrator` group exists on integration is still correct at `347d0049d` (section 1).

## 6. Findings by severity

| Sev | Finding | Ref | Evidence |
|---|---|---|---|
| Blocking (Decision) | 795's "remove at close" contradicts the shipped closeout contract `moved` / `already_closed` and the archived reader that keeps `closed/` entries. Its done-when check ("gone after close") would fail closeout's `already_closed` path. | INT, ARCH | `settle.sh:1148`-`:1155`; `sc-closeout.md:370`-`:375`; ARCH `common.py:135`, `:149` |
| Blocking (Missing) | The five fields and the allowlist are not named, so the acceptance check "holds the five fields; the observer shows exactly the allowlisted ones" cannot be tested. | issue | snapshot lines 16, 20 |
| Medium | The target "observer" reads only Orca and is pinned by a design that allows three argument shapes. Showing entry fields there is a design change that 795 does not mention. | INT | `observe/adapter.py:1`-`:7` |
| Medium | The archived entry schema stores `link`, `recommend` and `suggested`. Restoring it as-is breaks FR-46 and FR-80. | ARCH | `common.py:140`, `:146`-`:147` |
| Medium | Every closeout run today ends with the entry item at `surface_absent`, so the cost of the gap is live (the issue states this, and the code confirms it). | INT | `settle.sh:1138`-`:1140` |
| Note | The name "entry" is already used by the watcher's `dispatch.json` rows. | INT | `record.py:37`, `:72` |
| Note | A `cli/orchestrator/` package would sit beside the existing `eval/orchestrator.py` and `audit/tool_orchestrator.py`. There is no import clash. | INT | `eval/commands.py:92` |

**Relevancy verdict (code slice):** still relevant. Nothing that 795 asks for is built on integration, HEAD or the archive branch. The command group, the verb, the store, the milestone calls and the observer allowlist are all absent, and a shipped consumer (`/sc:closeout`) already depends on the verb. The issue text needs the edits above before it is built, mainly the close semantics and the field list.

## 7. Codegraph

Codegraph: index_state=fresh, checked_at=2026-12-02T17:03:43Z; degraded: graph:ref-mismatch (the index covers the HEAD working tree, but most findings come from `origin/integration` and the archive branch through `git show` and `git grep`. Graph rows were used only for HEAD leads: `codegraph_search report_entry` found only the closeout test fake, and `codegraph_callers FileStore` gave 35 callers, 20 of them shown, so graph:truncated.)
