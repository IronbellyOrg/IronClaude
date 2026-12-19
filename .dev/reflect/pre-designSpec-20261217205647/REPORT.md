```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.78
citations_total: 258
citations_revalidated: 258
citations_dropped: 7
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): outstanding-decision ledger plan, issue 989

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md`
- Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md` (byte copy of `.dev/issues/989/design-spec.md`)
- Verdict: **refactor**. 8 blocking findings, 3 medium, 6 notes. `status: partial` because the evidence validator dropped 2 citations and 5 inferred rows were dropped at emission (7 dropped citations in all, see below).
- Tier 2 (rule 4: the plan touches three domains, code, tests and docs). Three reviewers (analyzer, qa, refactorer), blind calibration of every card, adversarial merge by `sc-adversarial-protocol` (Mode A), disposition convergence 1.000, evidence validation of 138 findings citations.
- Routing for the caller: 8 blocking findings is more than 3, so the workflow routing rule gives `regenerate`.

## Summary of what must change

| Id | Grade | Task | One-line headline |
|---|---|---|---|
| M-1 | Blocking (Decision) | 19 (with Tasks 17, 20, 21) | Task 19 registration |
| M-2 | Blocking (Missing) | 17 / 19 | `asks repair` command has no owner task |
| M-3 | Blocking (Missing) | 15 (with Task 12) | Task 15 has no time check and no `mirror_pending` |
| M-4 | Blocking (Missing) | 22 (and every plan or package gate that runs `make verify-sync`) | Task 22 and every gate: `make sync-dev` before `make verify-sync` |
| M-5 | Blocking (Decision) | 16 | Task 16 retire hook |
| M-6 | Blocking (Missing) | 20 | Task 20 answer under unrelated ledger damage |
| M-7 | Blocking (Missing) | none (plan-wide constraint); Task 12 fixture | Test-isolation rule absent |
| M-8 | Blocking (Missing) | 20 | `asks answer` does not check the transcript is the coordinator's own |
| M-9 | Medium | 3 | Task 3 pin tests |
| M-10 | Medium | none | Per-package regression gate |
| M-11 | Medium | 25 | Task 25 artifact versus plan scope line |
| N-1 | Note | 8, 10, 11, 14, 15, 17, 20, 21 | Missing Depends-on lines |
| N-2 | Note | 23 | Task 23 depends on Task 19 |
| N-3 | Note | 26 | Task 26 read-first list |
| N-4 | Note | 3 | Policy objects line range in Task 3 |
| N-5 | Note | 22 | Task 22 style-test heading map |
| N-6 | Note | 2 | Task 2 private folder order |

Finding counts: blocking 8, label_high 0, medium 3, note 6.

## Inferred requirements (Pass 2)

Pass 1 parsed 6 labeled requirements (REQ-989001 to REQ-989006), all matched by the `Covers:` lines of the tasks (`coverage_pct` 1.00). Pass 2 inferred 120 rows; 115 passed the verbatim-quote check, 77 matched a task at containment 0.6 or more, 38 did not. `coverage_pct_union` 0.686, `S_dev_density` 0.314, `coverage_degraded: parsed-sparse`.

Reviewer 2 (qa) examined every unmatched row: 33 are delivered by named tasks and 5 are real gaps, all five now findings: INF-065 (M-3), INF-091 (M-6), INF-099 (M-7), INF-098 (M-10), INF-115 (N-1, graded Note after the executor's file-order rule was read).

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | this design splits that job into `decision_fold.py` (pure fold) and `decision_view.py` (view, fingerprint, ... | source.md:33-33 | unmatched (best task 18, 0.438) |
| INF-002 | The single function `build_view` that every consumer calls is unchanged. | source.md:33-33 | unmatched (best task 18, 0.5) |
| INF-008 | Every line enters a source through `decision_store.append` under that source's lock. The tick, `asks answer... | source.md:79-79 | unmatched (best task 2, 0.421) |
| INF-009 | Detection stays where it is. `sweep/asks.py` and `asks/relay.py` produce the same payload as today; the led... | source.md:80-80 | unmatched (best task 9, 0.583) |
| INF-010 | Nothing writes an answer into `asks.json`. | source.md:81-81 | task 20 (0.8) |
| INF-011 | The fold reads sources (live, else mirror) and builds one `decisions-view/1` that the coordinator command, ... | source.md:82-82 | unmatched (best task 18, 0.353) |
| INF-012 | `asks/decision_record.py` / Event names, the closed status set and the open annotation set; | source.md:90-90 | task 1 (1.0) |
| INF-013 | `MAX_EVENT_BYTES` (262,144), `MAX_SOURCE_BYTES` (67,108,864), `MAX_FOLDER_BYTES` (268,435,456), `RECORD_VER... | source.md:90-90 | unmatched (best task 1, 0.467) |
| INF-014 | `asks/decision_store.py` / Registered-source discovery (git worktree list, section 6.2 of the requirements)... | source.md:91-91 | task 3 (0.714) |
| INF-015 | `asks/decision_fold.py` / Fold events into question rows: status, closing-event order | source.md:92-92 | task 7 (0.909) |
| INF-016 | `asks/decision_match.py` / The one shared machine-marker constant and its refusal function; | source.md:93-93 | task 6 (0.778) |
| INF-017 | `asks/decision_ingest.py` / `record_scan(payload, now)` (the `asked` and flag events for one tick, before t... | source.md:94-94 | task 9 (0.769) |
| INF-018 | `asks/decision_view.py` / `decisions-view/1` read model, fingerprint, last-shown state file, | source.md:95-95 | task 18 (1.0) |
| INF-019 | `asks/decision_commands.py` / Click subcommands `outstanding`, `answer`, `decided`, `repair` registered on ... | source.md:96-96 | unmatched (best task 19, 0.583) |
| INF-020 | `observe/decision_adapter.py` / Read-only adapter from `decisions-view/1` to dashboard rows and the gated `... | source.md:97-97 | task 26 (1.0) |
| INF-021 | `decision_store` is the only module that opens a source for writing, so the static test "closing events are... | source.md:101-101 | task 8 (0.81) |
| INF-022 | `build_event_id(event: str, **parts) -> str`: the patterns of requirements 5.5; raises `ValueError` on a mi... | source.md:109-109 | task 1 (0.9) |
| INF-023 | `validate_line(raw: bytes) -> Event / Problem`: checks the six envelope keys, `v`, the event's required fie... | source.md:110-110 | task 1 (0.696) |
| INF-024 | `STATUS_EVENTS = ("asked", "answered", "withdrawn", "corrected")`, `ANNOTATIONS = ("flagged", "classified",... | source.md:111-111 | task 1 (0.818) |
| INF-025 | Git reads go through one fixed read-only runner template added to the asks module's git allowlist (the exis... | source.md:115-115 | task 3 (0.68) |
| INF-026 | Holds `decisions.lock` for scan, torn-tail repair line, write, flush, fsync (requirements 6.3). Never rewri... | source.md:116-116 | task 2 (0.8) |
| INF-027 | a bad line becomes a `Problem`, never an empty result. | source.md:117-117 | task 3 (1.0) |
| INF-028 | reads the source up to its last LF under the source lock, releases it, then takes the destination lock (no ... | source.md:118-118 | task 15 (0.765) |
| INF-029 | The function is deterministic: the same input files in any read order give a byte-identical `Fold` (check N). | source.md:123-123 | task 7 (0.833) |
| INF-030 | `(evidence_at or +inf, channel_rank, source_name, byte_offset)`; channel rank is selection, chat, relay, da... | source.md:124-124 | task 7 (0.727) |
| INF-031 | `refuse_machine_record(text, ask) -> reason / None` also refuses a record that contains `[ASK-RELAY]` or `[... | source.md:129-129 | task 6 (0.833) |
| INF-032 | empty spans, nudges and spans ending in `?` produce a `context_request` result that never closes. | source.md:130-130 | task 6 (0.889) |
| INF-033 | `short_code(ask_id, taken: set[str]) -> str`: `q-` plus 6 hex, lengthened to 8 on collision. | source.md:131-131 | task 6 (0.778) |
| INF-034 | never raises on a lock timeout (returns it in the summary). | source.md:135-135 | task 9 (1.0) |
| INF-035 | saves the cursor `(path, inode, byte offset of the last complete LF)` only after its events are durable. | source.md:136-136 | task 11 (0.917) |
| INF-036 | `LastShown` (read, write, rename-invalid) at `state_base()/superclaude/decisions-view/<root_key>.json` with... | source.md:141-141 | task 18 (1.0) |
| INF-037 | exit 0 only in the three cases of requirements 8.1; exit 3 with one `outstanding: failed <reason token>` li... | source.md:142-142 | task 19 (0.769) |
| INF-038 | reads the owner's record from the transcript itself, never from an argument; exit 0 applied or duplicate, 2... | source.md:143-143 | task 20 (1.0) |
| INF-039 | `--channel relay` and `--channel dashboard` parse and are always refused in v1 (`relay_deferred`, `dashboar... | source.md:143-143 | task 20 (0.667) |
| INF-040 | one idempotent `decided` annotation (requirements 10.1; exit 0, 2 `event_conflict` or `oversized`, 3). | source.md:144-144 | task 21 (0.75) |
| INF-041 | this design fixes only that it takes the source path and a directory for the evidence copy, and writes the ... | source.md:145-145 | task 17 (0.75) |
| INF-042 | A repeated observation has the same `event_id`, so it writes zero lines (FR-003). | source.md:155-155 | task 2 (0.778) |
| INF-043 | `relay.send(...)` (`module.py:117`): unchanged; it still owns delivery state in `asks.json`. | source.md:156-156 | task 12 (0.667) |
| INF-044 | They run after the relay so a slow disk cannot delay the owner's notice. | source.md:157-157 | unmatched (best task 6, 0.444) |
| INF-045 | if step 2.1 cannot append an ask (lock timeout, size limit, damage), the relay is still sent for it. | source.md:158-158 | unmatched (best task 12, 0.5) |
| INF-046 | The module output carries a reason token (`ledger_unwritten`) so the run is `degraded`, never silent. | source.md:158-158 | task 12 (0.9) |
| INF-047 | `asked` is durable before the relay for that ask is sent (FR-001). | source.md:158-158 | task 11 (0.625) |
| INF-048 | An error, rejection, interrupt or unreadable result appends `flagged selection_not_answered` and leaves the... | source.md:163-163 | task 10 (0.769) |
| INF-049 | it appends only `flagged unverified_source` with the verbatim words and the candidate list (requirements 7.... | source.md:164-164 | task 10 (0.9) |
| INF-050 | The cursor is saved after step 2 is durable. | source.md:165-165 | task 11 (0.6) |
| INF-051 | It refuses the record if `decision_match.refuse_machine_record` matches (exit 2 `machine_record`) | source.md:170-170 | task 6 (0.714) |
| INF-052 | the human answer never waits for Decide, scoring or the mirror copy (requirements 10.4). | source.md:171-171 | unmatched (best task 6, 0.5) |
| INF-053 | it also runs `superclaude asks outstanding --if-changed` (a contract edit, held, section 8). | source.md:176-176 | task 25 (0.889) |
| INF-054 | prints one `outstanding: unchanged <8 hex>` line (unchanged); prints one `outstanding: empty <8 hex>` line ... | source.md:177-177 | task 19 (0.889) |
| INF-055 | A person's own request runs the command without `--if-changed` and gets the full list in an ordinary reply. | source.md:178-178 | unmatched (best task 19, 0.583) |
| INF-056 | Each tick, after the relay, the module copies each grown worktree source to its byte mirror in the Coordina... | source.md:182-182 | task 15 (0.714) |
| INF-057 | the design adds a last copy there and a refusal to retire while source and mirror differ, then appends `sou... | source.md:183-183 | task 16 (0.812) |
| INF-058 | `decisions.lock` (new) / beside the files in each `.dev/decisions/` folder | source.md:193-193 | task 2 (0.714) |
| INF-059 | `decisions-view.lock` (new) / beside the last-shown state file | source.md:194-194 | task 18 (0.889) |
| INF-060 | Rule: apart from the tick lock that wraps the whole tick, no operation holds two locks. | source.md:196-196 | unmatched (best task 15, 0.556) |
| INF-061 | The decision-file lock is never held while the delivery-store lock is held, and the reverse (requirements 6... | source.md:196-196 | unmatched (best task 2, 0.556) |
| INF-062 | the next append writes LF, then a `flagged torn_tail` line naming the offset, then its event | source.md:202-202 | task 2 (0.8) |
| INF-063 | exit 3 `state_write_failed` (never silent) | source.md:207-207 | task 19 (0.75) |
| INF-064 | Every event has a deterministic `event_id` (requirements 5.5), checked under the lock, so every writer is s... | source.md:211-211 | unmatched (best task 2, 0.5) |
| INF-065 | The forward reader and the mirror copy check the remaining time before each transcript and each source and ... | source.md:215-215 | unmatched (best task 15, 0.5) |
| INF-066 | call `record_scan` before `relay.send`; call the forward reader and the mirror copy after it; add reason to... | source.md:223-223 | task 12 (0.75) |
| INF-067 | register `outstanding`, `answer`, `decided`, `repair` from `decision_commands.py`; leave the existing comma... | source.md:224-224 | task 19 (0.615) |
| INF-068 | before a write, rename an unreadable or wrong-version `asks.json` to `asks.json.invalid-<UTC time>` and mar... | source.md:225-225 | task 13 (0.962) |
| INF-069 | add the short code on the second line of the relay body; line 1 `[ASK-RELAY] <ask id>` stays | source.md:226-226 | task 14 (0.9) |
| INF-070 | expose both as public names (`MACHINE_PREFIXES` base list, `NUDGES`) with the private names kept as aliases... | source.md:227-227 | task 5 (0.75) |
| INF-071 | none: no new module (FR-013). `tests/engine/test_registry_modules.py` keeps pinning the three modules | source.md:228-228 | unmatched (best task 12, 0.538) |
| INF-072 | reused, not changed. `write_atomic` writes whole-file JSON, so it serves the last-shown state and the curso... | source.md:229-229 | unmatched (best task 11, 0.444) |
| INF-073 | re-read, then stop emitting decision kinds in wake output; keep non-decision kinds | source.md:230-230 | task 23 (0.8) |
| INF-074 | add the last copy and the refusal; read the script fully before editing | source.md:231-231 | task 16 (0.889) |
| INF-075 | add the decisions files, `decisions.lock`, the cursor file and the last-shown state | source.md:233-233 | task 24 (1.0) |
| INF-076 | the format reference holding the example records; `tests/asks/test_spec_examples.py` parses this file (deci... | source.md:234-234 | task 4 (0.857) |
| INF-077 | the new ledger modules import nothing from `coord_watch` at top level. | source.md:236-236 | task 5 (0.625) |
| INF-078 | the line-41 sentence, the fifth sub-bullet `Decision-view exception.`, the six renamed qualifiers, and the ... | source.md:240-240 | task 22 (0.895) |
| INF-079 | The sweep exception's eligibility sub-bullet stays byte-identical. | source.md:240-240 | task 22 (1.0) |
| INF-080 | Worker contract (HELD): the five edits of requirements 8.6 to `src/superclaude/core/WORKER-CONTRACT.md` cha... | source.md:241-241 | task 25 (0.864) |
| INF-081 | The implementation prepares the exact replacement text and its test as a patch in the work package report, ... | source.md:241-241 | task 25 (0.647) |
| INF-082 | Until the go, the command and the style exception exist but the coordinator is not told to run `--if-changed`. | source.md:241-241 | unmatched (best task 8, 0.5) |
| INF-083 | After either edit: `make sync-dev`, then `make verify-sync`; `.claude/` copies are never staged. | source.md:242-242 | task 22 (0.7) |
| INF-084 | The dashboard and the Decide scorer call `build_view`; neither folds files. | source.md:246-246 | unmatched (best task 8, 0.375) |
| INF-085 | `observe/decision_adapter.py` maps view items to dashboard rows and to the `ledger-answer/1` shape and adds... | source.md:246-246 | task 26 (0.938) |
| INF-086 | The answer path is gated: `DASHBOARD_ANSWERS_RELEASED` is False in v1 and `asks answer --channel dashboard`... | source.md:247-247 | task 20 (0.727) |
| INF-087 | Flipping it is the owner's call (open item O-5), not part of this work. | source.md:247-247 | unmatched (best task 8, 0.429) |
| INF-088 | `decided` never enters the fingerprint and never closes (FR-008). | source.md:248-248 | task 21 (0.714) |
| INF-089 | this design adds only the module (`decision_adapter.py`) and its test (`tests/observe/test_decision_adapter... | source.md:249-249 | unmatched (best task 8, 0.556) |
| INF-090 | `asks outstanding` exits 3 (`missing_source`, `coordinator_checkout_ambiguous`); local recording continues;... | source.md:257-257 | unmatched (best task 19, 0.538) |
| INF-091 | appends that do not depend on the fold continue; `asks outstanding` exits 3 `damaged_source`; `asks answer`... | source.md:256-256 | unmatched (best task 7, 0.5) |
| INF-092 | refused before append, never truncated; CLI exit 2 `oversized`; module reports identity and size | source.md:258-258 | unmatched (best task 2, 0.583) |
| INF-093 | not appended to; readers skip and count the line; exit 3 `newer_version` | source.md:259-259 | unmatched (best task 6, 0.429) |
| INF-094 | refused (`machine_record`); the tick writes a flag | source.md:261-261 | task 10 (0.8) |
| INF-095 | first in fold order wins, `double_close` shown until an owner `corrected` event | source.md:262-262 | task 7 (0.8) |
| INF-096 | renamed `.invalid-<UTC time>` and treated as first run, never as unchanged | source.md:263-263 | task 18 (1.0) |
| INF-097 | `outstanding: failed exception`, exit 3, ordinary reply; never a silent exempt turn | source.md:264-264 | unmatched (best task 19, 0.5) |
| INF-098 | Regression gate for every package and the last one: `make test`, `make lint`, `make verify-sync` (the comma... | source.md:268-268 | unmatched (best task 22, 0.538) |
| INF-099 | Tests use temporary worktrees and private state directories and never real owner approvals. | source.md:268-268 | unmatched (best task 6, 0.364) |
| INF-100 | `decision_record.py`; `decision_store.py` append, read, limits, torn tail, modes, symlink refusal; `docs/re... | source.md:272-272 | unmatched (best task 4, 0.556) |
| INF-101 | `test_decision_store.py`, `test_decision_append.py`, `test_decision_limits.py`, `test_spec_examples.py` | source.md:272-272 | task 2 (0.6) |
| INF-102 | `decision_fold.py`; `decision_match.py`; promote the two lists in `sweep/asks.py` | source.md:273-273 | unmatched (best task 5, 0.571) |
| INF-103 | `test_decision_matching.py`, `test_decision_authority.py`; extend `tests/sweep/test_asks.py` | source.md:273-273 | task 5 (0.714) |
| INF-104 | `decision_ingest.py` (`record_scan`, selection path, forward reader and cursor); hook in `asks/module.py`; ... | source.md:274-274 | task 11 (0.647) |
| INF-105 | `test_decision_cursor.py`; extend `tests/asks/test_asks.py`, `test_module_relay.py`, `tests/engine/test_all... | source.md:274-274 | task 12 (0.778) |
| INF-106 | registered-source discovery and Coordinator lookup (git allowlist entry), mirror copy, retire copy and refu... | source.md:275-275 | unmatched (best task 16, 0.562) |
| INF-107 | `test_decision_rollup.py` | source.md:275-275 | task 3 (1.0) |
| INF-108 | `decision_view.py`; `decision_commands.py`; registration in `commands.py`; last-shown state | source.md:276-276 | task 19 (0.75) |
| INF-109 | `test_decision_view.py`; extend `tests/engine/test_cli.py` | source.md:276-276 | task 19 (1.0) |
| INF-110 | `pragmatic.md` edits and pins; `coord_watch` decision-kind mute; `sweep-engine.md` table; `make sync-dev`, ... | source.md:277-277 | task 22 (0.6) |
| INF-111 | extend `tests/commands/test_sweep_command.py`, `tests/coord_watch/test_changes.py` | source.md:277-277 | task 23 (0.714) |
| INF-112 | `observe/decision_adapter.py`; Decide reader fixtures | source.md:278-278 | unmatched (best task 11, 0.5) |
| INF-113 | `tests/observe/test_decision_adapter.py`, `test_decision_consumers.py` | source.md:278-278 | task 26 (0.8) |
| INF-114 | `WORKER-CONTRACT.md` edits (FR-028); the live checks of requirements 14.4; the flags `DASHBOARD_ANSWERS_REL... | source.md:279-279 | unmatched (best task 25, 0.533) |
| INF-115 | Work packages that touch `asks/module.py` or `asks/commands.py` must not run in parallel. | source.md:281-281 | unmatched (best task 12, 0.556) |
| INF-116 | mitigation: keep the private names as aliases and run `tests/sweep/` and `tests/skills/test_turn_end_marker... | source.md:311-311 | task 5 (0.846) |
| INF-117 | O-1 host origin proof (blocks worker-session closure only); | source.md:316-316 | unmatched (best task 20, 0.429) |
| INF-118 | O-2 a real successful-selection fixture (blocks release of selection closure; the implementation uses a lab... | source.md:316-316 | unmatched (best task 10, 0.588) |
| INF-119 | O-4 the taxonomy contract (no `classified` events are written); | source.md:316-316 | unmatched (best task 9, 0.4) |
| INF-120 | O-6 whether `.dev/decisions/*.jsonl` is gitignored on feature branches; | source.md:316-316 | unmatched (best task 19, 0.286) |

POSTSCRIPT (dropped rows): 5 inferred rows were dropped at emission because their quote is not at the cited lines (the quote sits one line later, source.md:37 to 41, the rows cited 36 to 40): INF-003 (source.md:36-36), INF-004 (source.md:37-37), INF-005 (source.md:38-38), INF-006 (source.md:39-39), INF-007 (source.md:40-40). The spans they quote are 'No second store', 'No new engine module, timer or wake', 'Only the owner's own answer closes a decision', 'a flat six-key envelope' and 'Nothing in the ledger code stages, commits or pushes'; reviewer 2 checked each as delivered by the plan (Constraints and Tasks 1, 2, 13, 24). They count as 5 dropped citations. The union figures above were computed without them.

## Deviations

### Deviation D-M-1: Task 19 registration

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:265
- **Mapped tasklist item:** 19 (with Tasks 17, 20, 21)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Decision)
- **Evidence:** plan:265 'register it, plus the commands of Tasks 17, 20 and 21, on the existing asks_group'; plan:276 'Depends on: Task 19, Task 6, Task 7'; plan:289 'Depends on: Task 19'; tests/asks/test_asks.py:748 asserts the group holds exactly relay, retire-net, net-status. A second pin, tests/asks/test_asks.py:751-760 (`test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names`), asserts the `asks --help` list is exactly three names; the acceptance commands of Task 20 (plan:283) and Task 21 (plan:296) do not run `tests/asks/test_asks.py`, so the break would first show at the final `make test`; the `superclaude asks` table in docs/user-guide/cli-groups.md:129-136 lists only the old commands and no task edits it (probe INV-001). The retire fix of M-5 adds a further subcommand, which needs both pins changed again (probe INV-002). Round 2: BLOCKING by all three advocates; Variant B had marked the same sentence as delivered work (diff point X-001), Variants A and C as a defect. Round 3: all three advocates folded INV-001 and INV-002 into this finding.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-1, A:F1, probe INV-001, probe INV-002, debate points C-001, X-001
- **Default remediation:** Task 19 creates `decision_commands.py` and registers only `outstanding`, `repair` (M-2) and `retire-copy` (M-5); Task 20 registers `answer`; Task 21 registers `decided`. Each of these tasks edits both pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and the `superclaude asks` table in `docs/user-guide/cli-groups.md` (lines 129 to 136), and adds `tests/asks/test_asks.py` to its acceptance command. The final list holds eight names: relay, retire-net, net-status, outstanding, repair, retire-copy, answer, decided.

### Deviation D-M-2: `asks repair` command has no owner task

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:96
- **Mapped tasklist item:** 17 / 19
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Missing)
- **Evidence:** source.md:96 "Click subcommands `outstanding`, `answer`, `decided`, `repair`"; source.md:145 "`superclaude asks repair`: ... takes the source path and a directory for the evidence copy"; plan:237 "The command wrapper `asks repair` is registered in Task 19"; plan:265 defines only `outstanding [--if-changed] [--json] [--all] [--with-decide]`. Task 17's checks test `repair()`, none runs the CLI command. The base card (C:R3-1) only says Task 17 lies outside Task 19's chain. Round 2: BLOCKING by all three advocates, winner A.
- **Classification:** drift
- **Classification rationale:** Drift; merged from A:F2, debate point C-002
- **Default remediation:** Task 19 creates `repair` as a Click command over Task 17's `repair()` (source path plus evidence-copy directory, decision D-1), registers it, and gains an acceptance check that `superclaude asks repair <source> <dir>` exits 0, 2 or 3.

### Deviation D-M-3: Task 15 has no time check and no `mirror_pending`

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:215
- **Mapped tasklist item:** 15 (with Task 12)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Missing)
- **Evidence:** source.md:215 "The forward reader and the mirror copy check the remaining time before each transcript and each source and stop with `cursor_behind` or a `mirror_pending` reason rather than exceed it". Plan Task 12 mentions the time check only for the forward reader; Task 15 acceptance lists no budget check; `mirror_pending` appears only in source.md. Task 11 covers reader exhaustion; Task 15 has neither. Probe INV-006: `ModuleOutput` has one `reason` slot, filled by a fixed order (no Run, send failed, coverage, deferred), and the plan gives no order for the new tokens (src/superclaude/cli/asks/module.py:60-67, 128-146; plan:172, 178, 211; source.md:215, 223), so a `mirror_pending` added to Task 15 alone can be hidden forever. Probe INV-015: a time check before each source bounds how many sources start, not one copy; one source near `MAX_SOURCE_BYTES` (64 MiB) is read whole after the check passes (plan:29, 211). Round 2: BLOCKING by all three advocates. Round 3: all three advocates folded INV-006 and INV-015 into this finding.
- **Classification:** drift
- **Classification rationale:** Drift; merged from A:F3, B:INF-065, probe INV-006, probe INV-015, debate point C-003
- **Default remediation:** Task 15 checks the remaining module time before each source and copies a source only when at least a fixed reserve is left (value stated in the task; the NFR-006 figure of 5 seconds is the floor); otherwise it records `mirror_pending`. Task 12 states one reason order: the four relay reasons keep their order and win; then `ledger_unwritten`, `lock_timeout`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `mirror_diverged`, `mirror_pending` and the stopped-forward-read token; every ledger token also goes in a `ledger_reasons` list in the module payload. Tests: a controlled clock that expires before a source and one that expires during a near-cap source.

### Deviation D-M-4: Task 22 and every gate: `make sync-dev` before `make verify-sync`

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:306
- **Mapped tasklist item:** 22 (and every plan or package gate that runs `make verify-sync`)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Missing)
- **Evidence:** plan:306 'Run make verify-sync'; plan:23 'never edit or stage anything under .claude/'; Makefile:328 diff -q of the style against .claude/output-styles; source.md:277 WP6 names make sync-dev (and source.md:242 'make sync-dev, then make verify-sync'); Makefile:322-330 compares source with the generated copies (B:ACCEPTANCE-01). Probe INV-008: `make verify-sync` run in this worktree exits 1 at Makefile:178 because `.claude/output-styles` is absent (Makefile:110, 176-178, 322-330; plan:20, 306, 313, 330), so a per-package gate (M-10) that runs it would fail at the first package unless every gate runs `make sync-dev` first. Probe INV-009 (ADDRESSED): `make sync-dev` itself passes after Task 22's edits, which lie outside every `helper:begin/end` block of pragmatic.md (Makefile:159-162; src/superclaude/output-styles/pragmatic.md:32-48, 105-109, 123, 182-193). Round 2: BLOCKING by all three advocates. Round 3: all three advocates folded INV-008 into this finding.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-4, B:ACCEPTANCE-01, probe INV-008, probe INV-009, debate point C-005
- **Default remediation:** wherever the plan or a gate runs `make verify-sync` (plan lines 20, 306, 313 and 330, and every package gate of M-10) it reads `make sync-dev` then `make verify-sync`; plan line 23 reads "never hand-edit or stage anything under `.claude/`; `make sync-dev` regenerates the gitignored copies".

### Deviation D-M-5: Task 16 retire hook

- **Location:** scripts/worktree_cleanup.py:32
- **Mapped tasklist item:** 16
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Decision)
- **Evidence:** worktree_cleanup.py:32 'uv run --no-project python scripts/worktree_cleanup.py <verb> [--apply] [--out DIR]'; imports at 37-56 are standard library; src/superclaude/commands/worktrees.md:53 runs the same command; tests/worktree_cleanup/test_automation_definition.py:60; tests/worktree_cleanup/conftest.py:27 loads it with spec_from_file_location; plan:224. Probe INV-003: a CLI-command fix calls whatever `superclaude` is installed, not the checkout's code, so an older installed CLI would refuse every retire, while copying the `flock` lock and hash-suffix mirror naming into the script would break the design's one-writer rule (src/superclaude/cli/engine/state.py:33-62; plan:211, 224; source.md:79). Round 3, advocate C run: from /tmp with `VIRTUAL_ENV` unset the installed `superclaude` is 6.1.0 and `uv run --no-project python` cannot import the package, while `env -u VIRTUAL_ENV uv run --project <checkout> --no-sync superclaude --version` prints 6.4.1. Probe INV-002: the new subcommand needs an entry in the script's own command allowlist (`check_allowed` at scripts/worktree_cleanup.py:427-455; the citation scripts/worktree_cleanup.py:134 was dropped by the evidence validator) and both pins of M-1. Probe INV-004: `prune --apply` removes worktrees through the same `_apply_removal` and `remove_worktree` path as `retire` (scripts/worktree_cleanup.py:4843-4870, 4943-4964; src/superclaude/commands/worktrees.md:39; req:190-193, 414-415), so a fix on `retire` alone leaves pruned worktrees without the last copy or refusal. Round 2: BLOCKING by all three advocates, winner C. Round 3: all three advocates folded INV-002, INV-003 and INV-004 in; advocate C holds MEDIUM for the `prune` part alone (the requirements accept one tick of loss for a removal without retire; the citation req:192 was dropped by the evidence validator), while A and B fold it into this finding.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-2, probe INV-002, probe INV-003, probe INV-004, debate point C-006
- **Default remediation:** Task 16 adds the subcommand `asks retire-copy <worktree> [--annotate]` (registered by Task 19, M-1) and one entry in the script's `check_allowed`; the script runs it as `uv run --project <the script's own checkout> --no-sync superclaude asks retire-copy ...`, refuses the removal on any nonzero exit, and keeps the lock and mirror-naming rules in the one package writer. The hook goes once into `_apply_removal`, before `remove_worktree`, so `retire` and `prune --apply` both get the copy and the refusal; `--annotate` (source_retired) runs only after a confirmed removal. Task 16 must run after the task that creates `decision_commands.py` (move it behind Task 19 or let it create the module). Acceptance adds a test that launches the script by absolute path under `--no-project` from an empty directory outside the checkout, a `prune --apply` test, and a failed-removal test. A design note amends source.md:96 from four new subcommands (`outstanding`, `answer`, `decided`, `repair`) to five (adding `retire-copy`), which makes eight `asks` command names in total.
- **[INFERRED] notes:** [INFERRED] advocate C's run that the installed `superclaude` is 6.1.0 and the checkout's is 6.4.1 under `uv run --project`, and the probe's `make verify-sync` exit 1 in M-4: both are command results reported by agents, not re-run by the validator (the files they depend on were re-read).

### Deviation D-M-6: Task 20 answer under unrelated ledger damage

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:256
- **Mapped tasklist item:** 20
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Missing)
- **Evidence:** source.md:256 'asks answer exits 3 only when the damage hides the ask's asked line'. Task 20 says only '3 failure' and has no damage-case test. Probe INV-017 (ADDRESSED): the no-code fallback ("the only open entry in the whole fold") cannot be proven when damage hides lines, so the fallback must refuse; advocate B narrowed the fix to require the full open set for that fallback only (source.md:256; plan:278; req:455). Round 2: BLOCKING by all three advocates after the point was put to A and C.
- **Classification:** drift
- **Classification rationale:** Drift; merged from B:INF-091, probe INV-017, debate point C-008
- **Default remediation:** Task 20 acceptance adds: an answer succeeds when the damage is elsewhere in the ledger; it exits 3 and appends nothing when the `asked` line or the open set cannot be read; the no-code fallback ("only open entry in the whole fold") refuses when damage could hide an open entry.

### Deviation D-M-7: Test-isolation rule absent

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268
- **Mapped tasklist item:** none (plan-wide constraint); Task 12 fixture
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Missing)
- **Evidence:** source.md:268 'Tests use temporary worktrees and private state directories and never real owner approvals.' No plan constraint or acceptance line carries it. Probe INV-007: the existing module tests build the context with `root=env.tmp`, a folder that is not a git checkout, and assert the exact `reason` (for example `(False, "success", None)`); after Tasks 12 and 15, `output` runs the git worktree lookup, which fails in that folder, so a ledger or coordinator token replaces the expected reason (tests/asks/test_module_relay.py:71-76, 150-239; plan:172, 177, 211). Round 2: BLOCKING by two of three advocates (a safety boundary: tests must never touch real owner approvals); advocate A held MEDIUM and that dissent stands, recorded here. Round 3: all three advocates folded INV-007 into this finding.
- **Classification:** drift
- **Classification rationale:** Drift; merged from B:INF-099, probe INV-007, debate point C-010
- **Default remediation:** add a shared constraint: tests use temporary worktree roots, temporary private state directories and synthetic approval records, and fixtures assert every writable root is temporary. Task 12 extends the existing module fixture (`tests/asks/test_module_relay.py`) with a fake git answer and a healthy temporary Coordinator source so the old reason assertions stay as written.

### Deviation D-M-8: `asks answer` does not check the transcript is the coordinator's own

- **Location:** .dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:454-455
- **Mapped tasklist item:** 20
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Missing)
- **Evidence:** req:454-455 limits the chat closer to "the owner's record in the coordinator's own transcript"; plan:278 takes `--transcript <path>`; Task 20's acceptance asserts the refusal (plan:284) but neither the task nor its tests carry the check; source.md:143, 169. Not raised in any of the three cards or in Rounds 1 and 2 (probe INV-005, HIGH). A live transcript record carries `"cwd"` and `"sessionId"` (Round 3, advocate C run). Round 3: all three advocates closed it as BLOCKING and as a separate finding, not part of M-6 (that one is about damage, this one about authority). Advocate C notes the new refusal token is not listed in requirements section 8.1 (req:522), so the fix pass needs a one-line requirements note as well as a plan edit.
- **Classification:** necessary
- **Classification rationale:** Necessary deviation; merged from probe INV-005 (Round 2.5, HIGH), Round 3 closures of advocates A, B and C
- **Default remediation:** before reading the record, Task 20 resolves `coordinator_checkout()` and exits 2 `not_coordinator_transcript` unless the command runs in that checkout, the transcript is a regular non-symlink `.jsonl` whose record `cwd` resolves to that checkout, and the record's `sessionId` equals the transcript file name. Acceptance adds a paired fixture: identical valid answer text, bound code and question hash in a coordinator transcript (applied) and a worker transcript (exit 2, nothing written). A one-line note is added to requirements section 8.1 for the new token.

### Deviation D-M-9: Task 3 pin tests

- **Location:** tests/engine/test_callsite_static.py:101
- **Mapped tasklist item:** 3
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** test_callsite_static.py:29 and :108-111 assert the git calls are exactly relay.py and target.py; test_callsite_inventory.py:38 reads ask_module.ASK_READ_GIT; test_registry_modules.py:56-59 asserts spec.allowlist.git equals ASK_READ_GIT.templates plus ASK_ROOT_GIT.templates; policy.py:24-26 'a tick runs in /, so the checkout is named with -C'; plan:55 names only test_allowlist_asks.py and test_allowlist_isolation.py. Probe INV-010 (ADDRESSED): the static check fits git literals in `asks/*.py` only against `ASK_READ_GIT` (the plain form), so the plain `worktree list` form turns the tests green while failing at tick time (tests/engine/test_callsite_static.py:29, 61-62, 101-111; src/superclaude/cli/asks/policy.py:23-30). Round 2 settled MEDIUM by all three advocates: Task 3's own acceptance line (`uv run pytest tests/engine -q` passes) already forces the executor to fix the pins, so the named tests are a naming gap.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-3, probe INV-010, debate point C-007
- **Default remediation:** Task 3 names `tests/engine/test_callsite_static.py` (lines 101 to 111), `tests/engine/test_callsite_inventory.py` (line 38) and `tests/engine/test_registry_modules.py` (lines 56 to 59) and states the template form `("-C", "<root>", "worktree", "list", "--porcelain")` in a new Policy, leaving `ASK_ROOT_GIT` alone.

### Deviation D-M-10: Per-package regression gate

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268
- **Mapped tasklist item:** none
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** source.md:268 'Regression gate for every package and the last one'; plan line 20 says 'for the whole change' and requires only task-specific tests and make lint per task. Round 2 settled MEDIUM (advocates A and C: MEDIUM, advocate B: BLOCKING); a per-package gate changes timing only. The gate must include `make sync-dev` first (M-4, probe INV-008).
- **Classification:** drift
- **Classification rationale:** Drift; merged from B:INF-098, debate point C-009
- **Default remediation:** the plan names the design's package boundaries and runs `make test`, `make lint` and `make sync-dev` then `make verify-sync` after each package and at the end.

### Deviation D-M-11: Task 25 artifact versus plan scope line

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:346
- **Mapped tasklist item:** 25
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** plan:23 'Edit only src/superclaude/, tests/, docs/ and scripts/'; plan:341-346 requires the artifact in the package. Round 2 settled MEDIUM (advocates A and C: MEDIUM, advocate B: BLOCKING): the artifact is allowed by plan line 22 and only clashes with the wording of line 23.
- **Classification:** drift
- **Classification rationale:** Drift; merged from B:ACCEPTANCE-02, debate point C-011
- **Default remediation:** plan line 23 gains one clause allowing the package artifact `./artifacts/worker-contract-patch.md`; the worker contract itself stays unchanged.

### Deviation D-N-1: Missing Depends-on lines

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:244
- **Mapped tasklist item:** 8, 10, 11, 14, 15, 17, 20, 21
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** Task 17 (Depends on Task 3) cites the mirror rules of Task 15 and both edit decision_store.py; Task 20 adds a site to Task 8's list without depending on 8 or 10; Task 21 tests byte-identical mirrors (Task 15) and shares decision_commands.py with Task 20; Task 14 edits decision_ingest.py that Tasks 10 and 11 also edit. Variant A (F4) cites plan:144 for the same pattern. The executor numbers tasks in document order, ignores Depends-on lines and runs in sequence unless a set is marked `independent` (`~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115`, read by all three advocates), so every missing line points backwards in document order and is latent (probe INV-013 and INV-018, ADDRESSED; plan:114, 142, 155, 192, 207, 233, 261, 274, 287, 315). Round 2: NOTE by all three advocates; Variant B's BLOCKING grade (INF-115, a shared-file edit order, source.md:281) was not adopted.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-5, A:F4, B:INF-115, probe INV-013, probe INV-018, debate points C-004, X-002, A-002
- **Default remediation:** add the Depends-on lines (Task 8 to Tasks 10 and 20, Task 15 to Task 17, Task 11 to Task 14, Tasks 15 and 20 to Task 21) for readers.

### Deviation D-N-2: Task 23 depends on Task 19

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:277
- **Mapped tasklist item:** 23
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** source.md:277 WP6 row lists WP5 as its dependency; Task 23 has no 'Depends on'. Task 19 (plan:261) comes before Task 23 (plan:315) in document order, so the missing line is latent (probe INV-013). Round 2: NOTE by all three advocates.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-6, debate point C-012
- **Default remediation:** Task 23 depends on Task 19: add 'Depends on: Task 19' to Task 23.

### Deviation D-N-3: Task 26 read-first list

- **Location:** src/superclaude/cli/observe/questions.py:1
- **Mapped tasklist item:** 26
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** questions.py:1-4 'Question retention for the R2 coordinator-questions panel ... no closure source exists, so nothing is ever closed'; plan:356 names only parse.py, commands.py, collector.py. Round 2: NOTE by all three advocates (a judgment call).
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-7, debate point C-013
- **Default remediation:** Task 26 reads `observe/questions.py` and `observe/adapter.py` first.

### Deviation D-N-4: Policy objects line range in Task 3

- **Location:** src/superclaude/cli/asks/policy.py:51
- **Mapped tasklist item:** 3
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:55 'Policy objects at lines 22 to 36'; ASK_CONTROL runs 36-42 and ASK_SEND 51-70. Round 2: NOTE by all three advocates, winner C.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-8, debate point C-014
- **Default remediation:** change the policy.py range to lines 22 to 70.

### Deviation D-N-5: Task 22 style-test heading map

- **Location:** tests/commands/test_sweep_command.py:42-47
- **Mapped tasklist item:** 22
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** `set(_style_parts()) == set(_STYLE_LEADS)` still passes, and the new assertions can pass without separating the sub-bullet (tests/commands/test_sweep_command.py:42-47, 72-85, 552-556; plan:306). Round 3: advocates A and C closed it as NOTE; advocate B graded it MEDIUM, a real correction to the style parser rather than a docstring change. The merged grade is Note.
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-011
- **Default remediation:** Task 22 adds a fifth key to `_STYLE_LEADS` in `tests/commands/test_sweep_command.py` (lines 42 to 47) and changes the count assertions.

### Deviation D-N-6: Task 2 private folder order

- **Location:** src/superclaude/cli/engine/state.py:45-46
- **Mapped tasklist item:** 2
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** `locked()` makes the lock file's parent with `mkdir(parents=True)` under the process umask (src/superclaude/cli/engine/state.py:45-46; plan:42, 48). Round 3: all three advocates closed it as NOTE; Task 2's own mode test already catches the wrong order.
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-014
- **Default remediation:** Task 2 enters `private_umask` before `locked(...)`.

## Findings considered and rejected

- X-003: rejected by all three advocates in Round 2; the cause (Variant B's severity column against its own text) was not in the saved card.
- X-004: rejected by all three advocates in Round 2; the wrong `source.md:117` citation in Variant C was fixed before the debate.
- A-001: Round 2 result REJECT; the premise is false, because the executor runs tasks in document order and ignores Depends-on lines (`~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115`).
- INV-012: rejected by advocates A and B in Round 3; U-007 is Variant B's own statement that its eight dropped spans are all delivered by the plan, so no defect is claimed.
- S-001: form only; Variant B's split into `gaps` and `acceptance_issues` is not adopted, because the merged document needs one list of findings with one grade each; B's per-row statuses survive only as a count (33 delivered rows, 5 gaps, 2 acceptance issues).
- S-002: form only; the merged document uses one classification vocabulary (Authorized expansion, Necessary deviation, Drift) with the merged grade, not Variant B's `gap` or `delivered` status.

## How the verdict was reached

- Tier 1 card calibrated C 0.75 (blind calibrator, opus). Tier decision: rule 4 fired (S_domains 3); rules 5 (S_dev_density 0.314) and 6 (C below 0.85) would also escalate; the `parsed-sparse` pre-filter forbids a Tier 1 stop (`artifacts/tier_decision.yaml`).
- Engine: the gateway environment is rule D4 of the T2 engine selection, so the legacy reviewer rotation ran (`t2_engine_effective: legacy`, `panel_fallback_reason: gateway`): sonnet analyzer, haiku qa, opus refactorer.
- Reviewer cards calibrated blind (`artifacts/card-calibration.yaml`): reviewer 1 C 0.78, reviewer 2 C 0.74, reviewer 3 C 0.82; calibrator diversity degraded (no class disjoint from the reviewers).
- Debate (`adversarial/debate-transcript.md`): Round 1 convergence 0.955, Round 2 1.000 on 22 diff points; the Round 2.5 invariant probe found 18 items (12 not handled, 2 HIGH: INV-003 and INV-005); a forced Round 3 closed all 12, added M-8 and reshaped the fixes of M-1, M-3, M-5 and M-7. Base variant C (reviewer 3), combined score 0.8606 against A 0.8273 and B 0.8194, tiebreaker on debate points.
- Dissent kept: M-7 (test isolation) was graded Blocking by two advocates and Medium by one; the `prune` part of M-5 was Medium for one advocate; N-5 was Medium for one advocate.
- Not blind and not vendor-diverse: reviewer 1 reported `claude-gw-tier1b`, reviewer 3 `claude-gw-tier1a` and reviewer 2 an OpenAI model on a haiku launch; `identity_source: requested-pinned`, `t2_vendor_diversity: single`. No claim of verified independence is made.

## Procedure notes (deviations from the written protocol, stated plainly)

- Convergence is measured on the disposition each advocate gave (BLOCKING, MEDIUM, NOTE, REJECT), because on a findings list a point raised by one card has two TIE votes by construction; the winner-vote figure after Round 2 was 0.591 and is kept in the transcript.
- The forced Round 3 ran its three advocates in parallel, not in sequence.
- The saved reviewer-2 card keeps only its gap rows and acceptance issues; the 33 delivered rows are counted, not listed. This lowers that card's quantitative requirement-coverage proxy; no finding depends on it.
- The quantitative layer uses documented proxies for finding cards (`adversarial/scoring-quant.md`).
- Codegraph readiness was `fresh` at the start of the run (checked 2026-12-17T20:41:19Z); the reviewers used Read and Grep on the plan, spec and code.

## Inferred-claim audit

- `citations_inferred: 2`
- Inferred-fraction: `2 / 258` = 0.01

## Recommendations

### Recommendation R-001: Fix M-1: Task 19 registration

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 19 creates `decision_commands.py` and registers only `outstanding`, `repair` (M-2) and `retire-copy` (M-5); Task 20 registers `answer`; Task 21 registers `decided`. Each of these tasks edits both pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and the `superclaude asks` table in `docs/user-guide/cli-groups.md` (lines 129 to 136), and adds `tests/asks/test_asks.py` to its acceptance command. The final list holds eight names: relay, retire-net, net-status, outstanding, repair, retire-copy, answer, decided.
- **Verifier:** re-review of the regenerated plan: Task 19 registers only `outstanding`, `repair` and `retire-copy`; Tasks 20 and 21 each register their own command and update both pins; `uv run pytest tests/asks/test_asks.py -v` is in the acceptance command of Tasks 19, 20 and 21
- **Linked deviation(s):** D-M-1
- **Priority:** P0

### Recommendation R-002: Fix M-2: `asks repair` command has no owner task

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 19 creates `repair` as a Click command over Task 17's `repair()` (source path plus evidence-copy directory, decision D-1), registers it, and gains an acceptance check that `superclaude asks repair <source> <dir>` exits 0, 2 or 3.
- **Verifier:** re-review: Task 19 (or the task that owns `decision_commands.py`) creates the `repair` Click command and its acceptance check runs `superclaude asks repair <source> <dir>`
- **Linked deviation(s):** D-M-2
- **Priority:** P0

### Recommendation R-003: Fix M-3: Task 15 has no time check and no `mirror_pending`

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 15 checks the remaining module time before each source and copies a source only when at least a fixed reserve is left (value stated in the task; the NFR-006 figure of 5 seconds is the floor); otherwise it records `mirror_pending`. Task 12 states one reason order: the four relay reasons keep their order and win; then `ledger_unwritten`, `lock_timeout`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `mirror_diverged`, `mirror_pending` and the stopped-forward-read token; every ledger token also goes in a `ledger_reasons` list in the module payload. Tests: a controlled clock that expires before a source and one that expires during a near-cap source.
- **Verifier:** re-review: Task 15 names the time reserve, the `mirror_pending` token and a controlled-clock test; Task 12 states the one reason order and the `ledger_reasons` payload list
- **Linked deviation(s):** D-M-3
- **Priority:** P0

### Recommendation R-004: Fix M-4: Task 22 and every gate: `make sync-dev` before `make verify-sync`

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** wherever the plan or a gate runs `make verify-sync` (plan lines 20, 306, 313 and 330, and every package gate of M-10) it reads `make sync-dev` then `make verify-sync`; plan line 23 reads "never hand-edit or stage anything under `.claude/`; `make sync-dev` regenerates the gitignored copies".
- **Verifier:** re-review: every plan line that runs `make verify-sync` is preceded by `make sync-dev`; plan line 23 forbids hand edits only
- **Linked deviation(s):** D-M-4
- **Priority:** P0

### Recommendation R-005: Fix M-5: Task 16 retire hook

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 16 adds the subcommand `asks retire-copy <worktree> [--annotate]` (registered by Task 19, M-1) and one entry in the script's `check_allowed`; the script runs it as `uv run --project <the script's own checkout> --no-sync superclaude asks retire-copy ...`, refuses the removal on any nonzero exit, and keeps the lock and mirror-naming rules in the one package writer. The hook goes once into `_apply_removal`, before `remove_worktree`, so `retire` and `prune --apply` both get the copy and the refusal; `--annotate` (source_retired) runs only after a confirmed removal. Task 16 must run after the task that creates `decision_commands.py` (move it behind Task 19 or let it create the module). Acceptance adds a test that launches the script by absolute path under `--no-project` from an empty directory outside the checkout, a `prune --apply` test, and a failed-removal test. A design note amends source.md:96 from four new subcommands (`outstanding`, `answer`, `decided`, `repair`) to five (adding `retire-copy`), which makes eight `asks` command names in total.
- **Verifier:** re-review: Task 16 names the `asks retire-copy` subcommand, the script allowlist entry, the single hook in `_apply_removal`, and an acceptance test that runs the script outside the project
- **Linked deviation(s):** D-M-5
- **Priority:** P0

### Recommendation R-006: Fix M-6: Task 20 answer under unrelated ledger damage

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 20 acceptance adds: an answer succeeds when the damage is elsewhere in the ledger; it exits 3 and appends nothing when the `asked` line or the open set cannot be read; the no-code fallback ("only open entry in the whole fold") refuses when damage could hide an open entry.
- **Verifier:** re-review: Task 20 acceptance holds the unrelated-damage case and the exit 3 case with nothing appended
- **Linked deviation(s):** D-M-6
- **Priority:** P0

### Recommendation R-007: Fix M-7: Test-isolation rule absent

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** add a shared constraint: tests use temporary worktree roots, temporary private state directories and synthetic approval records, and fixtures assert every writable root is temporary. Task 12 extends the existing module fixture (`tests/asks/test_module_relay.py`) with a fake git answer and a healthy temporary Coordinator source so the old reason assertions stay as written.
- **Verifier:** re-review: the Constraints carry the test-isolation rule and Task 12 extends the existing module fixture
- **Linked deviation(s):** D-M-7
- **Priority:** P0

### Recommendation R-008: Fix M-8: `asks answer` does not check the transcript is the coordinator's own

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** before reading the record, Task 20 resolves `coordinator_checkout()` and exits 2 `not_coordinator_transcript` unless the command runs in that checkout, the transcript is a regular non-symlink `.jsonl` whose record `cwd` resolves to that checkout, and the record's `sessionId` equals the transcript file name. Acceptance adds a paired fixture: identical valid answer text, bound code and question hash in a coordinator transcript (applied) and a worker transcript (exit 2, nothing written). A one-line note is added to requirements section 8.1 for the new token.
- **Verifier:** re-review: Task 20 names the `not_coordinator_transcript` check and a paired coordinator and worker transcript fixture
- **Linked deviation(s):** D-M-8
- **Priority:** P0

### Recommendation R-009: Fix M-9: Task 3 pin tests

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 3 names `tests/engine/test_callsite_static.py` (lines 101 to 111), `tests/engine/test_callsite_inventory.py` (line 38) and `tests/engine/test_registry_modules.py` (lines 56 to 59) and states the template form `("-C", "<root>", "worktree", "list", "--porcelain")` in a new Policy, leaving `ASK_ROOT_GIT` alone.
- **Verifier:** re-review: Task 3 names the three engine test files and the `-C <root>` template form
- **Linked deviation(s):** D-M-9
- **Priority:** P1

### Recommendation R-010: Fix M-10: Per-package regression gate

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** the plan names the design's package boundaries and runs `make test`, `make lint` and `make sync-dev` then `make verify-sync` after each package and at the end.
- **Verifier:** re-review: the plan names package boundaries and runs `make test`, `make lint`, `make sync-dev` then `make verify-sync` at each
- **Linked deviation(s):** D-M-10
- **Priority:** P1

### Recommendation R-011: Fix M-11: Task 25 artifact versus plan scope line

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** plan line 23 gains one clause allowing the package artifact `./artifacts/worker-contract-patch.md`; the worker contract itself stays unchanged.
- **Verifier:** re-review: plan line 23 allows `./artifacts/worker-contract-patch.md`
- **Linked deviation(s):** D-M-11
- **Priority:** P1

### Recommendation R-012: Fix N-1: Missing Depends-on lines

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** add the Depends-on lines (Task 8 to Tasks 10 and 20, Task 15 to Task 17, Task 11 to Task 14, Tasks 15 and 20 to Task 21) for readers.
- **Verifier:** re-read: the listed Depends-on lines exist
- **Linked deviation(s):** D-N-1
- **Priority:** P2

### Recommendation R-013: Fix N-2: Task 23 depends on Task 19

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 23 depends on Task 19: add 'Depends on: Task 19' to Task 23.
- **Verifier:** re-read: Task 23 has `Depends on: Task 19`
- **Linked deviation(s):** D-N-2
- **Priority:** P2

### Recommendation R-014: Fix N-3: Task 26 read-first list

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 26 reads `observe/questions.py` and `observe/adapter.py` first.
- **Verifier:** re-read: Task 26 names `observe/questions.py` and `observe/adapter.py` as read-first files
- **Linked deviation(s):** D-N-3
- **Priority:** P2

### Recommendation R-015: Fix N-4: Policy objects line range in Task 3

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** change the policy.py range to lines 22 to 70.
- **Verifier:** re-read: Task 3 says policy.py lines 22 to 70
- **Linked deviation(s):** D-N-4
- **Priority:** P2

### Recommendation R-016: Fix N-5: Task 22 style-test heading map

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 22 adds a fifth key to `_STYLE_LEADS` in `tests/commands/test_sweep_command.py` (lines 42 to 47) and changes the count assertions.
- **Verifier:** re-read: Task 22 names the fifth `_STYLE_LEADS` key and the changed count assertions
- **Linked deviation(s):** D-N-5
- **Priority:** P2

### Recommendation R-017: Fix N-6: Task 2 private folder order

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
- **Change:** Task 2 enters `private_umask` before `locked(...)`.
- **Verifier:** re-read: Task 2 enters `private_umask` before `locked(...)`
- **Linked deviation(s):** D-N-6
- **Priority:** P2

