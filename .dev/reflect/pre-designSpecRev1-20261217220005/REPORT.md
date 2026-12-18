```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.78
citations_total: 202
citations_revalidated: 202
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): outstanding-decision ledger plan, issue 989, second review (regenerated plan)

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`
- Spec: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md` (byte copy of the revised design source, section 14 is Revision 1)
- Verdict: **refactor**. 4 blocking findings, 9 medium, 11 notes. `status: success`: the evidence validator dropped no citation.
- Tier 2 (rule 4: the plan touches three domains, code, tests and docs). Three reviewers (analyzer, qa, refactorer), blind calibration of every card, adversarial merge by `sc-adversarial-protocol` (Mode A), disposition convergence 1.000, evidence validation of 202 citations.
- Earlier review: the first review (`.dev/reflect/pre-designSpec-20261217205647/REPORT.md`) found 8 blocking findings in the superseded plan; all 17 of its fixes (M-1 to M-11, N-1 to N-6) are present in this plan (all three cards confirm it).
- Routing for the caller: 4 blocking findings is more than 3, so `surgical` does not apply; with a regeneration already run (`--regenerated-already`) `remediate.py route` prints `escalate`.

## Summary of what must change

| Id | Grade | Task | One-line headline |
|---|---|---|---|
| M-1 | Blocking (Safety, Decision) | 17 (with Tasks 3 and 15 for the equality definition) | Task 17 retire compare position and equality |
| M-2 | Blocking (Decision) | 17 | Task 17 repair acceptance names the three exits as alternatives |
| M-3 | Blocking (Decision) | 20 | Task 20 acceptance "no Orca call, no git call" cannot pass |
| M-4 | Blocking (Decision) | 2 | Task 2 torn_tail acceptance covers first and interior lines |
| M-5 | Medium | 17 (with Task 15) | Task 17 `retire_copy` has no owner task, and the retire surface must be built together |
| M-6 | Medium | 17 | Task 17 `--annotate` runs after the removal and must read the open set from the whole fold |
| M-7 | Medium | 15 (with Task 12) | Task 15 mirror tokens reach `reason` and `ledger_reasons` untested |
| M-8 | Medium | 20 | Task 20 no acceptance line checks `not_coordinator_transcript` in the help and the reference doc |
| M-9 | Medium | 25 (with Task 20) | Task 25 the coordinator step of sending the waiting Dispatch reply is not carried |
| M-10 | Medium | 2 | Task 2 crash between the LF write and the torn_tail flag |
| M-11 | Medium | 15 (with Task 16) | Task 15 first-line damage against the mirror binding after a repair |
| M-12 | Medium | 20 (using Tasks 7, 9 and 12) | Task 20 the no-code answer fallback must prove that the fold is complete |
| M-13 | Medium | 3 (with Tasks 2, 16, 18, 19 and 20) | Task 3 damage fixtures must be raw bytes ending in LF |
| N-1 | Note | 15 | Task 15 reserve constant not stated |
| N-2 | Note | 14 | Task 14 possible import cycle between `relay.send` and `decision_ingest` |
| N-3 | Note | 3 | Task 3 test list misses the misfit check at `test_callsite_static.py:61-62` |
| N-4 | Note | 17 | Task 17 is large |
| N-5 | Note | 10 / 14 / 16 / 20 / 21 / 23 / 26 | Finding labels missing from tasks |
| N-6 | Note | 20 | Task 20 an unmatched answer next to damage |
| N-7 | Note | 17 | Task 17 unbounded `prune --apply` hook |
| N-8 | Note | 9 / 12 | Task 9 and Task 12 the 2,000-entry time check can pass on a single-event path |
| N-9 | Note | 19 | Task 19 acceptance has no damage cases |
| N-10 | Note | 2 | Task 2 an fsync failure is not refused on a retry |
| N-11 | Note | 14 | Task 14 the lookup has no input that locates a source |

Finding counts: blocking 4, label_high 0, medium 9, note 11.

## Inferred requirements (Pass 2)

Pass 1 parsed 6 labeled requirements (REQ-989001 to REQ-989006), all matched by the `Covers:` lines of the tasks (`coverage_pct` 1.00). Pass 2 inferred 131 rows; 131 passed the verbatim-quote check, 101 matched a task at containment 0.6 or more, 30 did not. `coverage_pct_union` 0.781, `S_dev_density` 0.219, `coverage_degraded: parsed-sparse`.

Reviewer 2 (qa) examined every unmatched row: 28 are delivered by named tasks, INF-049 is a real gap (M-9) and INF-096 is a label-only gap (N-5); seven further spec details with no coverage row are delivered by the plan (counted, not listed).

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Rule for any conflict: the requirements document wins on behavior; this document wins on code structure. | source.md:35 | unmatched (best task 4, 0.375) |
| INF-002 | this design splits that job into `decision_fold.py` (pure fold) and `decision_view.py` (view, fingerprint, ... | source.md:35 | unmatched (best task 18, 0.438) |
| INF-003 | The single function `build_view` that every consumer calls is unchanged. | source.md:35 | unmatched (best task 18, 0.5) |
| INF-004 | No second store: `asks.json` gains no key; no Decide store; no dashboard store. | source.md:39 | task 13 (0.625) |
| INF-005 | No new engine module, timer or wake (FR-013, NFR-008): the ledger work runs inside the existing asks engine... | source.md:40 | task 12 (0.684) |
| INF-006 | Only the owner's own answer closes a decision; automated events never do (FR-008). | source.md:41 | task 6 (0.6) |
| INF-007 | Data files carry minimal syntax: a flat six-key envelope, no header block (requirements 5.1). | source.md:42 | unmatched (best task 1, 0.417) |
| INF-008 | Nothing in the ledger code stages, commits or pushes (requirements 6.9). | source.md:43 | task 24 (0.857) |
| INF-009 | Every line enters a source through `decision_store.append` under that source's lock. | source.md:81 | task 2 (0.75) |
| INF-010 | none opens a source for writing on its own. | source.md:81 | unmatched (best task 2, 0.4) |
| INF-011 | `sweep/asks.py` and `asks/relay.py` produce the same payload as today; the ledger consumes it. | source.md:82 | task 2 (0.6) |
| INF-012 | `asks.json` records relay attempts and receipts; the sources record questions, answers and flags. Nothing w... | source.md:83 | unmatched (best task 9, 0.5) |
| INF-013 | The fold reads sources (live, else mirror) and builds one `decisions-view/1` that the coordinator command, ... | source.md:84 | unmatched (best task 18, 0.353) |
| INF-014 | All new files live in `src/superclaude/cli/asks/` (the package that already holds `commands.py`, `module.py... | source.md:88 | task 17 (0.65) |
| INF-015 | Event names, the closed status set and the open annotation set; `event_id` builders (requirements 5.5); env... | source.md:92 | task 1 (0.917) |
| INF-016 | the locked append transaction; streaming read with problem reporting; torn-tail handling; size limits; mirr... | source.md:93 | unmatched (best task 2, 0.476) |
| INF-017 | Fold events into question rows: status, closing-event order (`evidence_at`, channel rank, source name, byte... | source.md:94 | task 7 (0.955) |
| INF-018 | The one shared machine-marker constant and its refusal function; the bound-code parser; short code assignme... | source.md:95 | task 6 (0.611) |
| INF-019 | `record_scan(payload, now)` (the `asked` and flag events for one tick, before the relay send); the selectio... | source.md:96 | task 11 (0.611) |
| INF-020 | `decisions-view/1` read model, fingerprint, last-shown state file, rendering of the outstanding list and th... | source.md:97 | task 18 (0.722) |
| INF-021 | Click subcommands `outstanding`, `answer`, `decided`, `repair` registered on the existing `asks` group | source.md:98 | task 17 (0.8) |
| INF-022 | `asks/relay.py` (one added code line in the relay body), `asks/store.py` (rename a damaged `asks.json`), `s... | source.md:101 | unmatched (best task 5, 0.429) |
| INF-023 | `decision_store` is the only module that opens a source for writing | source.md:103 | task 2 (0.6) |
| INF-024 | `decision_match` is separate so the detector and every closer import the same marker constant (FR-023, INV-... | source.md:103 | unmatched (best task 6, 0.25) |
| INF-025 | checks the six envelope keys, `v`, the event's required fields and types, UTF-8, the 262,144-byte limit (eq... | source.md:112 | task 1 (0.632) |
| INF-026 | reason tokens `coordinator_checkout_missing` and `coordinator_checkout_ambiguous`. | source.md:117 | task 12 (1.0) |
| INF-027 | Git reads go through one fixed read-only runner template added to the asks module's git allowlist | source.md:117 | task 3 (0.667) |
| INF-028 | Holds `decisions.lock` for scan, torn-tail repair line, write, flush, fsync (requirements 6.3). Never rewri... | source.md:118 | task 2 (0.8) |
| INF-029 | reasons `event_conflict`, `payload_conflict`, `oversized`, `newer_version`, `lock_timeout`, `symlink`, `not... | source.md:118 | task 2 (0.625) |
| INF-030 | reads the source up to its last LF under the source lock, releases it, then takes the destination lock (no ... | source.md:120 | task 15 (0.824) |
| INF-031 | The function is deterministic: the same input files in any read order give a byte-identical `Fold` (check N). | source.md:125 | task 7 (0.833) |
| INF-032 | also refuses a record that contains `[ASK-RELAY]` or `[SWEEP-CHANGE]` anywhere or that holds the ask's stor... | source.md:131 | task 6 (1.0) |
| INF-033 | a code is bound when it starts a line or is followed by `:`, `=` or ` -`; its answer span runs to the next ... | source.md:132 | task 6 (0.947) |
| INF-034 | for every own-project ask in the scan writes `asked` (verbatim question and options, `asked_at` from the as... | source.md:137 | task 9 (0.909) |
| INF-035 | saves the cursor `(path, inode, byte offset of the last complete LF)` only after its events are durable. | source.md:138 | task 11 (0.917) |
| INF-036 | exit 0 only in the three cases of requirements 8.1; exit 3 with one `outstanding: failed <reason token>` li... | source.md:144 | task 19 (0.769) |
| INF-037 | reads the owner's record from the transcript itself, never from an argument; exit 0 applied or duplicate, 2... | source.md:145 | task 20 (1.0) |
| INF-038 | one idempotent `decided` annotation (requirements 10.1; exit 0, 2 `event_conflict` or `oversized`, 3). | source.md:146 | task 21 (0.875) |
| INF-039 | this design fixes only that it takes the source path and a directory for the evidence copy, and writes the ... | source.md:147 | task 16 (0.75) |
| INF-040 | A repeated observation has the same `event_id`, so it writes zero lines (FR-003). | source.md:157 | task 2 (0.778) |
| INF-041 | if step 2.1 cannot append an ask (lock timeout, size limit, damage), the relay is still sent for it. | source.md:160 | unmatched (best task 12, 0.5) |
| INF-042 | The module output carries a reason token (`ledger_unwritten`) so the run is `degraded`, never silent. | source.md:160 | task 12 (0.9) |
| INF-043 | On the success path the order the requirements state holds: `asked` is durable before the relay for that as... | source.md:160 | unmatched (best task 2, 0.571) |
| INF-044 | An error, rejection, interrupt or unreadable result appends `flagged selection_not_answered` and leaves the... | source.md:165 | task 10 (0.769) |
| INF-045 | it appends `answered` (`channel: selection`, `match: tool_result`, `by: engine:asks`) in the same lock hold. | source.md:165 | task 10 (0.636) |
| INF-046 | it appends only `flagged unverified_source` with the verbatim words and the candidate list (requirements 7.... | source.md:166 | task 10 (0.9) |
| INF-047 | The coordinator runs `superclaude asks answer <code or ask id> --channel chat --transcript <the coordinator... | source.md:171 | task 20 (1.0) |
| INF-048 | It refuses the record if `decision_match.refuse_machine_record` matches (exit 2 `machine_record`) | source.md:172 | task 6 (0.714) |
| INF-049 | The coordinator then sends any Dispatch reply the worker waits for; the human answer never waits for Decide... | source.md:173 | unmatched (best task 8, 0.533) |
| INF-050 | it also runs `superclaude asks outstanding --if-changed` (a contract edit, held, section 8). | source.md:178 | task 25 (0.889) |
| INF-051 | prints the list and stores the new fingerprint (changed, nonempty); prints one `outstanding: unchanged <8 h... | source.md:179 | task 19 (0.944) |
| INF-052 | The output-style exception makes the turn silent only for exit 0 with a lone sentinel line. | source.md:180 | task 22 (0.7) |
| INF-053 | the design adds a last copy there and a refusal to retire while source and mirror differ, then appends `sou... | source.md:185 | task 17 (0.833) |
| INF-054 | `decisions.lock` (new) / beside the files in each `.dev/decisions/` folder | source.md:195 | task 2 (0.857) |
| INF-055 | apart from the tick lock that wraps the whole tick, no operation holds two locks. | source.md:198 | task 15 (0.625) |
| INF-056 | The decision-file lock is never held while the delivery-store lock is held, and the reverse (requirements 6... | source.md:198 | unmatched (best task 2, 0.556) |
| INF-057 | the next append writes LF, then a `flagged torn_tail` line naming the offset, then its event; the determini... | source.md:204 | task 2 (0.625) |
| INF-058 | Every event has a deterministic `event_id` (requirements 5.5), checked under the lock, so every writer is s... | source.md:213 | unmatched (best task 2, 0.5) |
| INF-059 | The ledger work is bounded by NFR-006 (5 seconds for 2,000 entries). | source.md:217 | task 12 (0.875) |
| INF-060 | The forward reader and the mirror copy check the remaining time before each transcript and each source and ... | source.md:217 | task 15 (0.632) |
| INF-061 | call `record_scan` before `relay.send`; call the forward reader and the mirror copy after it; add reason to... | source.md:225 | task 12 (0.9) |
| INF-062 | before a write, rename an unreadable or wrong-version `asks.json` to `asks.json.invalid-<UTC time>` and mar... | source.md:227 | task 13 (0.962) |
| INF-063 | expose both as public names (`MACHINE_PREFIXES` base list, `NUDGES`) with the private names kept as aliases... | source.md:229 | task 5 (0.75) |
| INF-064 | re-read, then stop emitting decision kinds in wake output; keep non-decision kinds | source.md:232 | task 23 (0.8) |
| INF-065 | add the last copy and the refusal; read the script fully before editing | source.md:233 | task 17 (0.778) |
| INF-066 | the format reference holding the example records; `tests/asks/test_spec_examples.py` parses this file (deci... | source.md:236 | task 4 (0.857) |
| INF-067 | all word for word as requirements 9.1 to 9.4. The sweep exception's eligibility sub-bullet stays byte-ident... | source.md:242 | task 22 (0.9) |
| INF-068 | The implementation prepares the exact replacement text and its test as a patch in the work package report, ... | source.md:243 | task 25 (0.647) |
| INF-069 | the five edits of requirements 8.6 to `src/superclaude/core/WORKER-CONTRACT.md` change an owner-set rule (t... | source.md:243 | task 25 (0.857) |
| INF-070 | Until the go, the command and the style exception exist but the coordinator is not told to run `--if-changed`. | source.md:243 | unmatched (best task 8, 0.5) |
| INF-071 | After either edit: `make sync-dev`, then `make verify-sync`; `.claude/` copies are never staged. | source.md:244 | task 22 (0.8) |
| INF-072 | The dashboard and the Decide scorer call `build_view`; neither folds files. | source.md:248 | unmatched (best task 8, 0.375) |
| INF-073 | `DASHBOARD_ANSWERS_RELEASED` is False in v1 and `asks answer --channel dashboard` exits 2 `dashboard_not_re... | source.md:249 | task 20 (0.778) |
| INF-074 | `decided` never enters the fingerprint and never closes (FR-008). | source.md:250 | task 21 (0.714) |
| INF-075 | the ask is relayed anyway; module `degraded`, reason `ledger_unwritten`; retried next tick | source.md:257 | task 12 (0.8) |
| INF-076 | appends that do not depend on the fold continue; `asks outstanding` exits 3 `damaged_source`; `asks answer`... | source.md:258 | task 20 (0.714) |
| INF-077 | refused before append, never truncated; CLI exit 2 `oversized`; module reports identity and size | source.md:260 | unmatched (best task 2, 0.583) |
| INF-078 | first in fold order wins, `double_close` shown until an owner `corrected` event | source.md:264 | task 7 (0.8) |
| INF-079 | Regression gate for every package and the last one: `make test`, `make lint`, `make verify-sync` (the comma... | source.md:270 | unmatched (best task 17, 0.583) |
| INF-080 | `decision_record.py`; `decision_store.py` append, read, limits, torn tail, modes, symlink refusal; `docs/re... | source.md:274 | unmatched (best task 4, 0.556) |
| INF-081 | `decision_fold.py`; `decision_match.py`; promote the two lists in `sweep/asks.py` | source.md:275 | unmatched (best task 5, 0.571) |
| INF-082 | `decision_ingest.py` (`record_scan`, selection path, forward reader and cursor); hook in `asks/module.py`; ... | source.md:276 | task 11 (0.647) |
| INF-083 | registered-source discovery and Coordinator lookup (git allowlist entry), mirror copy, retire copy and refu... | source.md:277 | task 17 (0.688) |
| INF-084 | `decision_view.py`; `decision_commands.py`; registration in `commands.py`; last-shown state | source.md:278 | task 19 (0.75) |
| INF-085 | `pragmatic.md` edits and pins; `coord_watch` decision-kind mute; `sweep-engine.md` table; `make sync-dev`, ... | source.md:279 | task 22 (0.667) |
| INF-086 | `observe/decision_adapter.py`; Decide reader fixtures | source.md:280 | unmatched (best task 11, 0.5) |
| INF-087 | the flags `DASHBOARD_ANSWERS_RELEASED` and `WORKER_SESSION_CLOSURE_RELEASED` stay False | source.md:281 | task 1 (0.6) |
| INF-088 | Work packages that touch `asks/module.py` or `asks/commands.py` must not run in parallel. | source.md:283 | task 17 (0.667) |
| INF-089 | WP3 and WP4 both touch `asks/module.py`, so they run one after the other | source.md:283 | task 17 (0.778) |
| INF-090 | `asks repair` takes the source path and an evidence-copy directory and writes `repaired` last; no other fla... | source.md:304 | task 16 (0.714) |
| INF-091 | A failed ledger append never blocks the relay of that ask; the run is `degraded` and the append is retried ... | source.md:305 | task 12 (1.0) |
| INF-092 | The example records live in a repository document, `docs/reference/decision-ledger.md`, and the examples te... | source.md:306 | task 4 (0.857) |
| INF-093 | `decision_fold.py` and `decision_view.py` replace the single `ledger.py` of requirements 10.2 | source.md:307 | task 4 (0.625) |
| INF-094 | O-2 a real successful-selection fixture (blocks release of selection closure; the implementation uses a lab... | source.md:318 | unmatched (best task 10, 0.588) |
| INF-095 | O-4 the taxonomy contract (no `classified` events are written) | source.md:318 | unmatched (best task 9, 0.4) |
| INF-096 | Where this section and sections 1 to 13 disagree, this section wins. Every plan task that follows from it c... | source.md:328 | unmatched (best task 1, 0.417) |
| INF-097 | Registration of the new `asks` commands is split across the tasks that create them. | source.md:332 | task 17 (0.625) |
| INF-098 | The task that creates `decision_commands.py` registers only the commands it creates; later tasks register `... | source.md:332 | task 17 (0.818) |
| INF-099 | are edited in the same task as each registration, and each registering task adds `tests/asks/test_asks.py` ... | source.md:332 | task 17 (0.75) |
| INF-100 | The final list holds eight names: relay, retire-net, net-status, outstanding, repair, retire-copy, answer, ... | source.md:332 | task 17 (0.929) |
| INF-101 | A task creates the `repair` Click command over the function (source path plus evidence-copy directory, open... | source.md:333 | task 17 (0.739) |
| INF-102 | The mirror copy checks the remaining module time before each source and copies a source only when at least ... | source.md:334 | task 15 (0.909) |
| INF-103 | the four relay reasons keep their order and win; then `ledger_unwritten`, `lock_timeout`, `coordinator_chec... | source.md:334 | task 12 (1.0) |
| INF-104 | every ledger token also goes in a `ledger_reasons` list in the module payload so none is hidden. | source.md:334 | task 12 (1.0) |
| INF-105 | Tests use a controlled clock that expires before a source and one that expires during a source near the siz... | source.md:334 | task 15 (0.818) |
| INF-106 | Everywhere the plan or a gate runs `make verify-sync` it runs `make sync-dev` first. | source.md:335 | task 17 (0.889) |
| INF-107 | The scope rule reads: never hand-edit or stage anything under `.claude/`; `make sync-dev` regenerates the g... | source.md:335 | unmatched (best task 8, 0.375) |
| INF-108 | The retire copy is a new subcommand `superclaude asks retire-copy <worktree> [--annotate]` that keeps the l... | source.md:336 | task 17 (0.6) |
| INF-109 | runs it as `uv run --project <the script's own checkout> --no-sync superclaude asks retire-copy ...`, so an... | source.md:336 | task 17 (1.0) |
| INF-110 | The hook goes once into `_apply_removal` (script line 4843), before `remove_worktree`, so `retire --apply` ... | source.md:336 | task 17 (0.913) |
| INF-111 | `--annotate` (the `source_retired` events) runs only after a confirmed removal. | source.md:336 | task 17 (0.857) |
| INF-112 | The task that adds the hook runs after the task that creates `decision_commands.py`. | source.md:336 | task 17 (0.875) |
| INF-113 | Acceptance adds a test that launches the script by absolute path under `--no-project` from an empty directo... | source.md:336 | task 17 (1.0) |
| INF-114 | Sections 3 and 4 gain one note: the new `asks` subcommands are five (`outstanding`, `answer`, `decided`, `r... | source.md:336 | task 17 (0.688) |
| INF-115 | `asks answer` succeeds when the damage in the ledger is elsewhere; it exits 3 and appends nothing when the ... | source.md:337 | task 20 (0.933) |
| INF-116 | the no-code fallback (the only open entry in the whole fold) refuses when damage could hide an open entry. | source.md:337 | task 20 (1.0) |
| INF-117 | tests use temporary worktree roots, temporary private state directories and synthetic approval records, and... | source.md:338 | unmatched (best task 12, 0.467) |
| INF-118 | The task that hooks the ledger into `asks/module.py` extends the existing module fixture in `tests/asks/tes... | source.md:338 | task 12 (0.913) |
| INF-119 | `asks answer` exits 2 with the new token `not_coordinator_transcript` unless the command runs in the checko... | source.md:339 | task 20 (0.917) |
| INF-120 | Acceptance adds a paired fixture: identical valid answer text, bound code and question hash in a coordinato... | source.md:339 | task 20 (0.947) |
| INF-121 | The new token is listed in `docs/reference/decision-ledger.md` and in the command help; the requirements fi... | source.md:339 | task 20 (0.846) |
| INF-122 | it must name `tests/engine/test_callsite_static.py` (lines 101 to 111), `tests/engine/test_callsite_invento... | source.md:343 | task 3 (0.929) |
| INF-123 | in a new Policy, leaving `ASK_ROOT_GIT` alone. | source.md:343 | task 3 (0.8) |
| INF-124 | section 11 requires it for every package and the last one, so the plan names package boundaries and gates e... | source.md:344 | unmatched (best task 17, 0.556) |
| INF-125 | the scope rule allows that one file. | source.md:345 | unmatched (best task 20, 0.5) |
| INF-126 | Add the Depends-on lines for readers: Task 8 for the tasks that extend its allowed-site list, the mirror ta... | source.md:349 | task 17 (0.765) |
| INF-127 | The watcher-mute task depends on the outstanding-command task. | source.md:350 | task 23 (1.0) |
| INF-128 | The dashboard adapter task reads `src/superclaude/cli/observe/questions.py` and `src/superclaude/cli/observ... | source.md:351 | task 26 (0.909) |
| INF-129 | The style-test task adds a fifth key to `_STYLE_LEADS` in `tests/commands/test_sweep_command.py` (lines 42 ... | source.md:353 | task 22 (0.882) |
| INF-130 | The append task enters `private_umask` before `locked(...)`, because `locked` creates the lock folder under... | source.md:354 | task 2 (0.923) |
| INF-131 | tasks run in document order and Depends-on lines are not used for ordering, so every dependency must point ... | source.md:355 | unmatched (best task 17, 0.538) |

POSTSCRIPT (dropped rows): none. Every inferred row's quote was found at its cited lines at emission, and the validator re-checked INF-049 and INF-096.

## Deviations

### Deviation D-M-1: Task 17 retire compare position and equality

- **Location:** scripts/worktree_cleanup.py:4352-4379
- **Mapped tasklist item:** 17 (with Tasks 3 and 15 for the equality definition)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Safety, Decision)
- **Evidence:** plan:244 'put one hook into `_apply_removal`, before `remove_worktree`'. In `remove_worktree` the save is step 1 ('# 1. save', script:4143-4158; the saved set is the untracked and ignored `.dev` files, script:1282-1289, 2014-2015, 3772-3781, so `.dev/decisions/<name>.jsonl` is in it), the re-check compares the live files with the save digests (`_safe_sha(...) != digests[p]`, script:4214-4221) and ends at `steps.append("checked again")` (script:4278), the clear is step 4 ('clear exactly the saved files', `git clean`, script:4352-4368) and the removal is step 5 (script:4370-4379). At script:4370 the source is already deleted, so a compare there fails on a missing source or proves nothing (Round 3 probe INV-001: ACCEPT and BLOCKING from all three advocates; the Round 2 text 'a second compare just before step 5' of A and C cannot work). Two gaps are open: hook to save (the save digests the new bytes and the re-check passes them) and re-check to clear (the clear deletes bytes that exist only in an older save). Probe INV-005 (Round 3: MEDIUM; A QUALIFY, B and C ACCEPT): the copy reads only up to the last LF (plan:217, req:412), so a source that ends in a fragment never equals its mirror byte for byte, and the retire would be refused for ever because `repair` refuses an undamaged source (plan:237). Probe INV-011 (ADDRESSED): `prune --apply` and `retire --apply` both go through `_apply_removal` (script:4962, 5094; 4843-4870), so one wiring point serves both. Round 2: BLOCKING by B and C, MEDIUM by A (raised as Medium by C).
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-3, A:R1-2 (partly), probe INV-001, probe INV-005, Round 3 stance tables of A, B and C, debate point C-003
- **Default remediation:** Task 17: (1) keep the first `retire-copy` call in `_apply_removal` before `remove_worktree` as a pre-check, because a refusal there comes before the save and before the Orca terminals are closed (script:4143-4188). (2) Add a second call inside `remove_worktree`: `_apply_removal` passes an optional `before_removal` callable (`remove_worktree` has one production caller, script:4862), which `remove_worktree` runs right after `steps.append("checked again")` (script:4278), before the restore of tracked edits (script:4280) and before the clear (script:4352-4368); it runs `retire-copy` again (copy, then compare), and a nonzero exit returns `kept` and removes nothing, the result the other re-check refusals give (script:4256-4262). (3) Keep writers out until the removal: once that `retire-copy` has exited (never while it runs, because each open of the lock file takes its own `flock`, `src/superclaude/cli/engine/state.py:45-51`), the callable takes an exclusive `fcntl.flock` on each `<worktree>/.dev/decisions/decisions.lock` without holding a source and a destination lock together, refuses (`kept`) unless each source's `digest_of` equals its save digest (`digests`, script:4158; compared at script:4218), and holds the lock through the clear and the removal (script:4352-4379); a source only grows, so a digest equal to the save digest proves that the bytes found equal to the mirror are the saved bytes. (4) Define equality as committed bytes: the mirror equals every source byte through the source's last LF, and an unterminated final fragment is not compared and stays in the verified save (req:408, 412, 414); Task 3 states that the reader does not count an unflagged unterminated final fragment as damage, and Task 15 (plan:217) carries the same definition for the compare. (5) Record the placement as a necessary deviation from design section 14.1 M-5, 'before `remove_worktree`' (source.md:336), under req:193 and req:414 (the requirements win on behavior, plan:19). (6) Acceptance (add to plan:249-250): a canned `uv` handler appends a line to the source after the first call (the recording runner answers 127 to a program with no canned reply, `tests/worktree_cleanup/conftest.py:78-88`) and the second call carries it into the mirror; an append between the re-check and the clear, a waiting writer and an attempted source recreation each give refusal before any deletion, or a final mirror and verified save that hold every byte; an exit 2 on the second call leaves the worktree, the source and the saved files untouched; a source that ends in a fragment retires with exit 0 and the fragment is in the save; a removal refused at step 5 after the clear leaves a registered worktree with no source and a mirror, which req:416 reports as `missing_source`, and the failed-removal test asserts that result. (7) State the residual in the task: the last moments between the lock check and `git worktree remove` are covered only by the lock; no plan wording can freeze a file that a writer outside the lock still writes.

### Deviation D-M-2: Task 17 repair acceptance names the three exits as alternatives

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:251
- **Mapped tasklist item:** 17
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Decision)
- **Evidence:** plan:251 '`superclaude asks repair <source> <dir>` runs and exits 0, 2 or 3'; source.md:333 'its acceptance check runs `superclaude asks repair <source> <dir>` and checks exit 0, 2 and 3'. One observed allowed exit passes the plan line, so an implementation that always exits 0 passes. Probe INV-010 (ADDRESSED) found that the three cases match the spec and Task 16 ('A repair never runs on a source that is not damaged', plan:237) and warned that the exit-2 case must come from a refusal of `repair()`, not from a Click usage error (also exit 2). Round 2 and Round 3: BLOCKING by all three advocates, winner B (A had raised it as Medium and noted that a strict reading is Blocking).
- **Classification:** drift
- **Classification rationale:** Drift; merged from B:A02, A:R1-4, probe INV-010, debate points C-004, X-001
- **Default remediation:** Task 17, plan:251 and the command sentence at plan:244: replace 'runs and exits 0, 2 or 3' with three isolated command tests. (a) Exit 0: a source with a damaged line, built as raw bytes ending in LF (M-13), is repaired; the source bytes are the valid prefix plus the `repaired` event and the evidence copy holds the original bytes. (b) Exit 2: a source that is not damaged is refused by `repair()` with the source and the evidence directory unchanged; the test gets its exit 2 from that refusal, not from a Click usage error. (c) Exit 3: an unwritable evidence directory, and separately a lock held past its timeout, each give exit 3 without acknowledging success and leave the source byte-identical. Task 17 states what each exit means for `repair` (0 repaired, 2 refused, 3 failure); 'damaged' is the reader's own definition, an unacknowledged problem (M-4).

### Deviation D-M-3: Task 20 acceptance "no Orca call, no git call" cannot pass

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:294
- **Mapped tasklist item:** 20
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Decision)
- **Evidence:** plan:294 ends '(no Orca call, no git call)'; plan:287 'the command runs in the checkout `coordinator_checkout()` returns (Task 3)'; plan:57 'the Coordinator checkout is the one registered checkout on branch `Coordinator` with the same canonical origin identity as `origin_repo_name`' (sources and the checkout come from `git worktree list`), and plan:62 requires the wrong-project case. The replacement wording of A fails too: `origin_repo_name` runs `git remote get-url origin` through `subprocess.run`, not through a runner (`src/superclaude/cli/asks/relay.py:214-221`), and the explicit-root origin read is the `ASK_ROOT_GIT` shape (`src/superclaude/cli/asks/policy.py:27-30`). Round 2: BLOCKING by all three advocates, winner A. Round 3 probe INV-002: ACCEPT and BLOCKING from all three. Sub-point from probe INV-013 (LOW, folded in): the pin test `test_the_git_call_is_seen_here_and_is_the_only_one` reads every `asks/*.py` git literal (`tests/engine/test_callsite_static.py:101-111`) and the misfit check fits them against `GIT` (lines 61-62), so a `git rev-parse --show-toplevel` in `decision_commands.py` (named by req:382) would add a third literal and fail; Task 20's acceptance runs three asks test files and no `tests/engine` file (plan:292), so the first red would show at Task 21's package gate (plan:310).
- **Classification:** drift
- **Classification rationale:** Drift; merged from A:R1-1, probe INV-002, probe INV-013, Round 3 stance tables of A, B and C, debate point C-007
- **Default remediation:** Task 20, replace the last clause of plan:294 with: 'no Orca call and no git stage, commit, push, stash or fetch; its only git calls are the three read-only shapes of Task 3's lookup: `git remote get-url origin`, `git -C <absolute checkout> remote get-url origin` and `git -C <absolute checkout> worktree list --porcelain`.' The test records argv by patching both the git runner given to `coordinator_checkout()` and `subprocess.run` as `relay.py` uses it, asserts that every recorded git argv has one of these shapes, and that no Orca argv appears. The command finds the checkout it runs in by comparing `Path.cwd().resolve()` with the path `coordinator_checkout()` returns, never with `git rev-parse --show-toplevel` (req:382 names that call, but a third git literal fails the pin test); add `tests/engine/test_callsite_static.py` to Task 20's acceptance command (plan:292).

### Deviation D-M-4: Task 2 torn_tail acceptance covers first and interior lines

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:48
- **Mapped tasklist item:** 2
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Blocking (Decision)
- **Evidence:** plan:48 'a torn first, interior and final line each produce the `torn_tail` flag with the right byte offset'; plan:43 limits the handling to a file that 'does not end with LF' (write LF, then a `flagged torn_tail` line naming the fragment), as does source.md:204 ('a torn final fragment'); req:404 makes a malformed terminated line damage (`asks outstanding` exit 3 `damaged_source` until repaired) and req:408 calls only a trailing fragment without LF uncommitted. Flagging a terminated first or interior line as `torn_tail` would acknowledge real damage, so the damaged-source check could stop failing without operator repair; a correct implementation cannot satisfy the acceptance line as written. The line was carried unchanged from the superseded plan (diff point A-001 was accepted as scope). Round 2: BLOCKING by all three advocates, winner B.
- **Classification:** drift
- **Classification rationale:** Drift; merged from B:A01, debate point C-014, req:404, req:408
- **Default remediation:** Task 2, plan:48: replace the clause with two cases. (a) A final fragment without LF is followed by LF and a `flagged torn_tail` line naming the fragment's original byte offset, then the event; a one-line file's first fragment counts as a tail only when it is also the final fragment. (b) A malformed LF-terminated first or interior line gets no flag: it stays an unacknowledged reader problem and `asks outstanding` fails (exit 3 `damaged_source`) until operator repair; appends that do not depend on the fold still work.

### Deviation D-M-5: Task 17 `retire_copy` has no owner task, and the retire surface must be built together

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244
- **Mapped tasklist item:** 17 (with Task 15)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** plan:244 '`retire-copy <worktree> [--annotate]` (calls `retire_copy` from `decision_store.py`, which Task 15's `copy_mirror` supports'; source.md:121 lists `retire_copy(source, coordinator) -> CopyResult`; Task 15 adds only `copy_mirror` (plan:217) and Task 16 only `repair` (plan:231). Probe INV-003 (the combined retire surface; ACCEPT by A and C, QUALIFY by B; MEDIUM by all three): `retire_copy` must pass no time reserve, or Task 15's skip gives `mirror_pending` and exit 2 for ever (plan:217; A R1-2); the hash-suffixed mirror name (plan:217) cannot be rebuilt once the source is gone, so the first call must print it; the `--annotate` call must not need the worktree path; the 'allowing exactly' sentence (plan:244) must name two shapes; and Click usage errors also exit 2, the code of 'differ'. The existing refuse list `UNLISTED` has no `uv` shape (`tests/worktree_cleanup/test_runner.py:126-141`), `Runner.check_allowed` ends in a refusal for an unlisted program (`scripts/worktree_cleanup.py:427-454`), and the recording runner answers 127 to a program with no canned reply (`tests/worktree_cleanup/conftest.py:78-88`). Round 2: MEDIUM by all three advocates, winners A and C. Round 3, B: the combined packaging is not another blocking defect.
- **Classification:** drift
- **Classification rationale:** Drift; merged from A:R1-2, C:R3-1, probe INV-003, probe INV-022 (ADDRESSED; supplies the Task 7 dependency), Round 3 stance tables of A, B and C, debate point C-001
- **Default remediation:** Task 17: create `retire_copy(source, coordinator) -> CopyResult` in `src/superclaude/cli/asks/decision_store.py` in this task and add the file to the files the task edits. It copies with no time reserve (it never returns `mirror_pending`), compares under the source lock, and maps equal, differ and failure to exits 0, 2 and 3; one acceptance line tests those three results. `retire-copy <worktree>` takes the worktree as a plain string (not `click.Path(exists=True)`) and prints `mirror: <file name>` for the mirror it used. `retire-copy <worktree> --annotate --mirror <name>` makes no copy (M-6). Replace the 'allowing exactly' sentence (plan:244): `Runner.check_allowed` (script:427-454) allows exactly these two argv shapes after `uv run --project <the script's own checkout> --no-sync superclaude asks`, with the `--mirror` name matching `[A-Za-z0-9._-]+\.jsonl` and holding no path separator; tests accept each shape and refuse an altered project path, a mirror name with a separator or traversal, and extra arguments; the recording runner needs a canned `uv` reply. The exit-2 test uses a real differing mirror, not a usage error. Add Task 7 to Task 17's `Depends on` line (plan:242), because the annotate step needs the fold.

### Deviation D-M-6: Task 17 `--annotate` runs after the removal and must read the open set from the whole fold

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244
- **Mapped tasklist item:** 17
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** plan:244 '`--annotate` runs only after a confirmed removal' and 'for each still-open ask of that source'; plan:63 'a source whose mirror exists but whose source file is gone is reported as missing evidence'; req:416 reports a gone source with a mirror as `missing_source`; req:415 requires one `source_retired` 'for each still-open ask of that source'. A and C proposed to read the open asks 'from the mirror', which probe INV-004 (ACCEPT by all three; B asked for BLOCKING, A and C held MEDIUM; result MEDIUM) shows is too narrow: an ask opened in the retired worktree can already be closed by an `answered` line in `Coordinator.jsonl` (the `answer` command appends there, plan:287) and the mirror holds only its `asked` line, so a mirror-only read writes `source_retired` for answered asks. C R3-2: a removal whose read-back fails returns `failed` after the worktree is gone (script:4394-4396), so 'confirmed removal' must mean that the step `removed the worktree` was reached (script:4387), not only status `removed`. The event id is `source_retired:<ask_id>:<source name>` (req:302), so a rerun adds nothing. Round 2: MEDIUM by all three advocates, winner C.
- **Classification:** drift
- **Classification rationale:** Drift; merged from A:R1-3, C:R3-2, probe INV-004, Round 3 stance tables of A, B and C, debate point C-002
- **Default remediation:** Task 17: '`retire-copy <worktree> --annotate --mirror <name>` runs only after a confirmed removal, meaning the result's steps include `removed the worktree` (script:4387), not only status `removed`. It copies nothing, needs no worktree path, and does not report the retired source as `missing_source`. It takes the open set from the fold of all sources (every registered worktree source, `Coordinator.jsonl` and all mirrors), keeps the asks whose `asked` line is in the named mirror, and writes one `source_retired` for each (id `source_retired:<ask_id>:<source name>`, req:302), so a rerun adds nothing; an ask already closed in `Coordinator.jsonl` gets none.' Acceptance adds one ask answered in `Coordinator.jsonl` before the retire (no annotation) beside one still-open ask (exactly one annotation), a rerun that adds nothing, and the existing 'a failed removal annotates nothing' case (plan:249).

### Deviation D-M-7: Task 15 mirror tokens reach `reason` and `ledger_reasons` untested

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:225
- **Mapped tasklist item:** 15 (with Task 12)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** plan:176 lists `mirror_pending` as '(produced by Task 15)' and Task 12 tests only a relay reason and `ledger_unwritten` (plan:184); Task 15 wires the tokens into `AsksRelayModule.output` (plan:217) but its acceptance runs only `tests/asks/test_decision_rollup.py` (plan:222-225). `output` holds one `reason` slot (`src/superclaude/cli/asks/module.py:128-146`), so nothing proves that the tokens reach `ledger_reasons` or keep the stated order. Probe INV-023 (ADDRESSED) confirms that the fix does not disturb the order (Task 15 runs after Task 12 extended the fixture). Round 2: MEDIUM by all three advocates in both rounds, no unique winner.
- **Classification:** drift
- **Classification rationale:** Drift; merged from A:R1-5, C:R3-5, probe INV-023, debate point C-005
- **Default remediation:** Task 15: extend `tests/asks/test_module_relay.py` with two cases: a tick whose mirror copy is skipped for time gives `ledger_reasons` containing `mirror_pending`, and `reason` is `mirror_pending` when the relay is healthy; a relay reason plus `mirror_diverged` keeps the relay reason in `reason` and lists `mirror_diverged` in `ledger_reasons`. Add `tests/asks tests/engine -q` to the Task 15 acceptance command (plan:222).

### Deviation D-M-8: Task 20 no acceptance line checks `not_coordinator_transcript` in the help and the reference doc

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:287
- **Mapped tasklist item:** 20
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** source.md:339 (design M-8) 'The new token is listed in `docs/reference/decision-ledger.md` and in the command help'; plan:287 orders it ('list it in `docs/reference/decision-ledger.md` in a short section on the exit tokens of the commands, and in the command help'), but the criteria at plan:292-296 hold only the transcript pair (plan:295) and the damage cases (plan:296). Round 2: MEDIUM by all three advocates, winner A. The no-code guard extension of probe INV-008 is a separate finding (M-12).
- **Classification:** drift
- **Classification rationale:** Drift; merged from A:R1-6, debate point C-008
- **Default remediation:** Task 20 acceptance: add one criterion: `superclaude asks answer --help` names `not_coordinator_transcript`; `docs/reference/decision-ledger.md` (created by Task 4) has the short section on the exit tokens naming it; a test greps both; `make lint` accepts the document and `tests/asks/test_spec_examples.py` still passes.

### Deviation D-M-9: Task 25 the coordinator step of sending the waiting Dispatch reply is not carried

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:173
- **Mapped tasklist item:** 25 (with Task 20)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** source.md:173 'The coordinator then sends any Dispatch reply the worker waits for; the human answer never waits for Decide, scoring or the mirror copy (requirements 10.4)'. Task 20 forbids Orca calls in the command (plan:294) and Task 25 lists the five held contract edits without this sequence (plan:355); req:495 says the coordinator records the owner's chat words 'before it sends the Dispatch reply'. Probe INV-020 (ADDRESSED): one sentence in edit 5 keeps the patch inside the five edits of req:548-556. Round 1: UNRESOLVED; Round 2: MEDIUM by A and C, BLOCKING by B. The grade is Medium because the fix lands in the held Task 25 patch, not in code (settled; not regraded; the base card had Blocking (Missing)).
- **Classification:** drift
- **Classification rationale:** Drift; merged from B:C13, A and C Round 2 dispositions, probe INV-020, debate points C-012, X-003
- **Default remediation:** Task 25, plan:355: add to the patch artifact, inside edit 5 (the closing table and binding rules, req:556), one sentence: after `superclaude asks answer` exits 0 the coordinator sends any Dispatch reply the worker waits for through the existing authorized route, and the human answer never waits for Decide, scoring or the mirror copy; give it a pin text as each edit has one, and list it in the artifact's edit list (plan:360). Task 20 acceptance adds one check: the recording command completes with exit 0 while Decide and the mirror copy are unavailable (no Decide or mirror call in the answer path).

### Deviation D-M-10: Task 2 crash between the LF write and the torn_tail flag

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:43
- **Mapped tasklist item:** 2
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** plan:43 'write LF first when the file does not end with LF and then a `flagged torn_tail` line ... write one UTF-8 line plus LF handling short writes, flush and fsync', and req:392 (step 3: LF first, then the `flagged torn_tail` annotation, then the event) make the LF and the flag separate writes. A crash between them leaves `<fragment>LF` with no flag, which reads as damage (req:404) and makes `asks outstanding` exit 3 `damaged_source` until a repair. The outcome fails closed (no lost or wrong answer), so this is a missing crash test, not a wrong behavior. Probe INV-006: Round 3 QUALIFY by all three (A NOTE, B and C MEDIUM; result MEDIUM). C rejected the probe's second remedy ('also flag a bad last line that ends in LF'): it would acknowledge real damage as a torn tail, the error M-4 removes.
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-006, Round 3 stance tables of A, B and C
- **Default remediation:** Task 2: write the LF, the `flagged torn_tail` line and the event as one buffer through the short-write loop, then fsync once; never flag a terminated line. State that a single write is not an atomicity guarantee: a write cut after the LF leaves a malformed terminated line that the reader reports as `damaged_source` (exit 3) and that `repair` restores. Acceptance adds: a write cut after the LF byte, and one cut inside the flag line, each leave a source for which `read_source` reports an unacknowledged problem and `repair` restores the source; a retry preserves every byte and never acknowledges a malformed terminated line without a valid flag naming its offset.

### Deviation D-M-11: Task 15 first-line damage against the mirror binding after a repair

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217
- **Mapped tasklist item:** 15 (with Task 16)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** M-4 routes a damaged first line to `repair`. plan:217 'A mirror is bound to its source by the hash of the source's first line; a reused worktree name with a different first line gets the mirror name `<worktree-name>.<first 8 hex of that hash>.jsonl`', which req:380 says is 'never treated as `mirror_diverged`'. A repaired source with a damaged first line has an empty valid prefix (plan:231 'a replacement holding the valid prefix'), so after repair and replay its first line differs: the `.diverged-` rename (req:413) is never reached, the old mirror, which still holds the bad line, is read as retired history (req:416), and `damaged_source` survives the repair. A second gap (A, C): a renamed `<name>.diverged-<UTC>.jsonl` also ends in `.jsonl` and nothing says that the fold skips it. B's caution: a blanket 'any repair overrides identity' is too broad, because a genuinely reused name may also be repaired. Probe INV-007: Round 3 ACCEPT by A and C, QUALIFY by B (A and C MEDIUM, B BLOCKING; result MEDIUM).
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-007, Round 3 stance tables of A, B and C
- **Default remediation:** Task 15, with the Task 16 acceptance: a `repaired` event in the source takes precedence over the first-line binding. The source's own old mirror is identified by the preserved original (the evidence copy that the `repaired` event names): the mirror under the plain name whose first-line hash equals the first-line hash of that evidence copy is renamed `<name>.diverged-<UTC time>.jsonl` and a fresh copy is written under the plain name; no hash-suffixed mirror is created for the repaired source; a different retired mirror of a genuinely reused worktree name keeps its own history. The fold never reads a `*.diverged-*.jsonl` file as a source or as retired history. Task 16 acceptance adds: a source with a damaged first line is repaired, copied and folded, and then `asks outstanding` no longer exits 3 for it, its questions are back and no hash-suffixed mirror exists; and a reused worktree name still gets its own hash-suffixed mirror.

### Deviation D-M-12: Task 20 the no-code answer fallback must prove that the fold is complete

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:287
- **Mapped tasklist item:** 20 (using Tasks 7, 9 and 12)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** design M-6 narrowed the fallback to refuse 'when damage could hide an open entry' (source.md:337; plan:287; req:484). Damage is not the only way that the fold can miss an open entry. When the ledger append fails, the relay is still sent (plan:182) and then without a code, because plan:201 says that 'when the ledger has no `asked` line for the ask (ledger unwritten), omit the code'; the owner cannot name a code, the no-code path is used, and the only recorded open entry is another ask, so the fallback would close the named entry the owner did not mean (C: the harm is the wrong entry, not an unknown one; an ask id absent from the fold is `unmatched`). `Fold.complete` exists (plan:108). `mirror_pending` hides nothing (the fold reads registered sources directly, plan:57) and `coordinator_checkout_*` already stops the command (plan:287), so neither goes in the guard (A, C). Probe INV-008: Round 3 QUALIFY by all three (A and C MEDIUM, B BLOCKING for the no-code extension; result MEDIUM).
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-008, Round 3 stance tables of A, B and C
- **Default remediation:** Task 20: the no-code fallback applies only when the open set is proven complete: it refuses with exit 3 and appends nothing (the open set cannot be read, as design M-6 states) when `Fold.complete` is false (plan:108), when the view carries `cursor_behind`, or when a pending row of the delivery store `asks.json` has no `asked` line in the fold (this covers a relayed ask whose ledger append failed, plan:182). Acceptance adds: one recorded open ask beside one relayed ask whose `asked` line was never written gives exit 3 with nothing appended; a bound-code answer under unrelated damage still succeeds; the no-code answer succeeds again once the fold is complete. A proposed exit 2 `ambiguous` (A) is not used; this text takes exit 3 because the open set cannot be proven (B and C); a reviser who prefers exit 2 must keep one code in the task and the tests.

### Deviation D-M-13: Task 3 damage fixtures must be raw bytes ending in LF

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:62
- **Mapped tasklist item:** 3 (with Tasks 2, 16, 18, 19 and 20)
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Medium
- **Evidence:** after M-4 a fragment that is written and then followed by `append` is flagged `torn_tail` and acknowledged (plan:43; req:404, 408). A test of Task 16, 18, 19 or 20 that builds damage that way sees no damage: the repair refuses 'A repair never runs on a source that is not damaged' (plan:237), the fingerprint test ('a damaged source never advances it', plan:266) never meets a damaged source, and 'An answer succeeds when unrelated lines of the ledger are damaged' (plan:296) passes with no damage at all. plan:62 already says 'a malformed terminated line is a problem that makes the reader report damage', which the old Task 2 line (plan:48) contradicted. Probe INV-009: Round 3 ACCEPT by A and C, QUALIFY by B (A NOTE, B and C MEDIUM; result MEDIUM).
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-009, Round 3 stance tables of A, B and C
- **Default remediation:** Task 3 acceptance, one sentence, applying to Tasks 2, 16, 18, 19 and 20: 'A damage fixture is written as raw bytes ending in LF directly, never through `append`, and each damage test first asserts that `read_source(...)` reports at least one unacknowledged problem; a separate fragment-then-`append` fixture proves the acknowledged `torn_tail` behavior and is never the only damage fixture of a failure or repair test.'

### Deviation D-N-1: Task 15 reserve constant not stated

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217
- **Mapped tasklist item:** 15
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:217 'starts a source only when at least a named reserve is left (a constant stated in the task, no less than 5 seconds, the NFR-006 figure; M-3)'; source.md:334 allows this ('the NFR-006 figure of 5 seconds is the floor'). Round 2: NOTE by all three advocates (diff points C-006 and X-002), winner A. The executor runs tasks in document order and ignores Depends-on lines (`~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115`), so none of the notes N-1 to N-5 breaks a run.
- **Classification:** necessary
- **Classification rationale:** Necessary deviation; merged from A:R1-7, C:R3-4, debate points C-006, X-002
- **Default remediation:** Task 15 names the reserve, for example `MIRROR_RESERVE_S = 10.0` in `decision_store.py` (A proposed 5.0, C 10.0; any value of at least the 5-second NFR-006 floor), and adds one acceptance line that a remaining time just under the reserve skips the source.

### Deviation D-N-2: Task 14 possible import cycle between `relay.send` and `decision_ingest`

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:201
- **Mapped tasklist item:** 14
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:201 'read the code from the ledger `asked` event of that ask through a small lookup function of `decision_ingest.py`'; plan:137 (`decision_ingest.py` is the module that reads the sweep payload shape `relay.own_project_asks` and `relay.own_project_keys`); `src/superclaude/cli/asks/module.py:101-103` imports `coord_watch.target` inside the function because 'a top-level import would make the two packages import each other'. Round 2: NOTE by A and C, REJECT by B (result NOTE). The one REJECT vote (B, Rounds 1 and 2) is kept here as a dissent, not as a rejection of the note.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-6, debate point C-009
- **Default remediation:** Task 14 puts the code lookup in `decision_store.py`, which imports nothing from `relay` (for example `asked_code(source, ask_id)`), or has `relay.send` import it inside the function with a one-line comment, as `module.py:101-103` does for `coord_watch.target`; the task states which.

### Deviation D-N-3: Task 3 test list misses the misfit check at `test_callsite_static.py:61-62`

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:57
- **Mapped tasklist item:** 3
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:57 names `tests/engine/test_callsite_static.py` ('lines 101 to 111 pin the git literals of `asks/*.py` to two calls'), `test_callsite_inventory.py` (line 38) and `test_registry_modules.py` (lines 56 to 59); `tests/engine/test_callsite_static.py:61-62` fits every `asks/*.py` git literal against `GIT` (`elif argv[0] == "git": fits = shape_ok(GIT, argv[1:])`), checked by the test at line 70, and `GIT` is `ask_module.ASK_READ_GIT` (`tests/engine/test_callsite_inventory.py:38`). Probe INV-024 (ADDRESSED): the gap is caught anyway by the `tests/engine -q` acceptance (plan:64). Round 2: NOTE by all three advocates, winner C.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-7, probe INV-024, debate point C-010
- **Default remediation:** Task 3 adds that the asks branch of `misfits` (`tests/engine/test_callsite_static.py:61-62`, checked by the test at line 70) must also accept the new `-C <root> worktree list --porcelain` policy, without widening `GIT` in `tests/engine/test_callsite_inventory.py`.

### Deviation D-N-4: Task 17 is large

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244
- **Mapped tasklist item:** 17
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:244 is one paragraph naming `decision_commands.py`, `retire-copy`, `repair`, both pins, `docs/user-guide/cli-groups.md`, the `Runner.check_allowed` entry, the `_apply_removal` hook and four existing test files; plan:253 puts the package 4 gate on this task. Round 2: NOTE by all three advocates, winner C (diff point C-011); C's mandatory split was not adopted.
- **Classification:** drift
- **Classification rationale:** Drift; merged from C:R3-8, debate point C-011
- **Default remediation:** Task 17 may be split into 17a (`retire_copy`, `decision_commands.py` with `repair` and `retire-copy`, both pins, the docs table, `tests/asks`) and 17b (the script allowlist entry, both hook calls of M-1, `tests/worktree_cleanup/test_retire_copy.py`), keeping the package 4 gate (plan:253) on 17b.

### Deviation D-N-5: Finding labels missing from tasks

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:328
- **Mapped tasklist item:** 10 / 14 / 16 / 20 / 21 / 23 / 26
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** source.md:328 'Every plan task that follows from it carries the finding id in its text'; source.md:349-351 list the Depends-on lines, the watcher-mute dependency and the dashboard read list; plan:229 (Task 16 Depends line), plan:329 (Task 23 dependency, no label) and plan:371 (Task 26 read list, no label). Round 2: NOTE by all three advocates, winner B (diff point C-013); B's card graded it Note (INF-096).
- **Classification:** drift
- **Classification rationale:** Drift; merged from B:C25, debate point C-013
- **Default remediation:** Append the labels of the previous review's notes (design section 14.3; N-1 Depends-on lines, N-2 Task 23, N-3 Task 26): N-1 to Tasks 10, 14, 16, 20 and 21 (B listed 10, 14, 20 and 21; Task 16's Depends line at plan:229 follows from N-1 too), N-2 to Task 23 (plan:329) and N-3 to Task 26 (plan:371). Form only, no behavior change.

### Deviation D-N-6: Task 20 an unmatched answer next to damage

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:296
- **Mapped tasklist item:** 20
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:296 'it exits 3 and appends nothing when the `asked` line or the open set cannot be read'; plan:287; req:522 lists `unmatched` ('no open ask has that code or ask id; nothing is written') among the exit 2 tokens. A destroyed `asked` line cannot be tied to an ask id, so the named ask looks absent and the command exits 2. Probe INV-012 (LOW, UNADDRESSED; put straight into the merged output as a note).
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-012
- **Default remediation:** Task 20 states that an `unmatched` result (no open ask has the code) while unacknowledged damage exists anywhere in the ledger is exit 3, not exit 2, because a destroyed `asked` line cannot be tied to an ask id.

### Deviation D-N-7: Task 17 unbounded `prune --apply` hook

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244
- **Mapped tasklist item:** 17
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** a search for `timeout` in `scripts/worktree_cleanup.py` finds no match, so one hung `uv run` in the retire hook blocks the run and keeps the repo lock held (`_apply_removal` takes the lock, script:4857-4870), and the weekly automation is planned to add `--apply`. plan:244 states no timeout. Probe INV-014 (LOW, UNADDRESSED).
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-014
- **Default remediation:** Task 17 gives the hook call a stated timeout, treats expiry as a nonzero exit (refuses the removal), and tests it with a stub that hangs.

### Deviation D-N-8: Task 9 and Task 12 the 2,000-entry time check can pass on a single-event path

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:183
- **Mapped tasklist item:** 9 / 12
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:183 'The ledger work for 2,000 open entries finishes within 5 seconds in a test (NFR-006)'; plan:43 (`append` scans for the `event_id`, then 'flush and fsync'); plan:137 (`record_scan` appends for each own-project ask). Probe INV-015 (LOW, UNADDRESSED).
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-015
- **Default remediation:** Task 9 states a batch form (read the ids once, append the missing ones in one lock hold and one fsync), and Task 12's time test covers 2,000 new asks on the first tick.

### Deviation D-N-9: Task 19 acceptance has no damage cases

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:279
- **Mapped tasklist item:** 19
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:274 names `damaged_source` and the first line `ledger damaged: <n> unreadable lines in <path>`; plan:279 tests 'a fold patched to raise `RuntimeError`, a lock held past its timeout, a deleted `Coordinator.jsonl` and zero Coordinator checkouts'. Probe INV-016 (LOW, UNADDRESSED).
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-016
- **Default remediation:** Task 19 acceptance adds: a damaged first line and a damaged interior line (raw bytes ending in LF, M-13) each give exit 3 `damaged_source` with `ledger damaged: <n> unreadable lines in <path>` printed first, and a flagged final fragment (M-4) does not give exit 3.

### Deviation D-N-10: Task 2 an fsync failure is not refused on a retry

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:48
- **Mapped tasklist item:** 2
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:48 'an fsync failure is not acknowledged'; plan:43 'same id and body returns `duplicate` with zero lines written'; req:393 requires the file to be synchronized before success is returned. Probe INV-017 (LOW, UNADDRESSED).
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-017
- **Default remediation:** Task 2 states that the duplicate path fsyncs before it answers (or stays refused until an fsync succeeds) and adds a retry-after-fsync-failure case.

### Deviation D-N-11: Task 14 the lookup has no input that locates a source

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:201
- **Mapped tasklist item:** 14
- **Spec section:** source.md (see the citations in the evidence)
- **Grade:** Note
- **Evidence:** plan:201 'read the code from the ledger `asked` event of that ask through a small lookup function of `decision_ingest.py`'; plan:206-208 test the body; `send` takes the time, the delivery-store path, the Run-ledger path, the sweep, the sender, the Run id and the time check (`src/superclaude/cli/asks/relay.py:424-432`) and formats the body from `store.read_store(ledger_file)["asks"][ask_id]` (relay.py:477-479); `AsksRelayModule.output` calls it at `src/superclaude/cli/asks/module.py:117-124`; the code is lengthened to 8 on collision (plan:95). Probe INV-018 (LOW, UNADDRESSED).
- **Classification:** drift
- **Classification rationale:** Drift; merged from probe INV-018
- **Default remediation:** Task 14 states one way: an optional `code_for` argument of `send` (ask id to code or None) passed from `AsksRelayModule.output` (module.py:117-124), with the default None leaving the CLI body unchanged; the N-2 import choice then no longer matters for `send`.

## Findings considered and rejected

- S-001: form only; Variant B's split into `gaps` and `acceptance_issues` lists, its `C-delivered` row and its `omitted_spans_note` are not adopted, because the merged document needs one list of findings with one grade each; B's per-row statuses survive only as a count in the Summary (28 delivered, 1 gap, 1 label-only).
- S-002: form only; the merged document uses one classification field with the merged grade (Drift unless stated), not Variant A's Drift and Necessary deviation vocabulary or Variant B's `gap` and `delivered` status.
- A-001: accepted as scope, so no finding is created; all three cards audit the whole plan, so a defect carried unchanged from the superseded plan counts (diff points C-007 and C-014 are in M-3 and M-4).
- C-009 REJECT vote (advocate B, Rounds 1 and 2): not a rejection of the note; it is kept as a dissent in N-2 (result NOTE by A and C).
- Probe rows INV-010, INV-011, INV-019, INV-020, INV-021, INV-022, INV-023 and INV-024 (all ADDRESSED): no finding; they support M-2, M-1, M-5, M-9, M-7 and N-3 as stated in those blocks, and INV-011 (one hook in `_apply_removal` covers `retire` and `prune`, script:4843-4870) is the reason M-1 keeps the single wiring point.
- Wording and grades not used (superseded by Round 3): the Round 2 compare position 'a second compare just before step 5' or 'after the save and before the re-check' (INV-001); the Round 2 git wording 'the only git use is the read-only `worktree list`' (INV-002); B's BLOCKING for INV-004, INV-005, INV-007 and INV-008 (result MEDIUM; INV-005 is folded into M-1 as the equality definition); A's NOTE for INV-006 and INV-009 (result MEDIUM); A's exit 2 `ambiguous`, C's `ledger_unwritten` state read and the probe's `mirror_pending` and `coordinator_checkout_*` guard terms for INV-008; the probe's second remedy for INV-006 ('also flag a bad last line that ends in LF'); B's Blocking (Missing) grade and its home in Task 20's documentation for C-012 and X-003; C's mandatory split of Task 17 (kept as N-4).

## How the verdict was reached

- Tier 1 card calibrated C 0.78 (blind calibrator, opus). Tier decision: rule 4 fired (S_domains 3); rules 5 (S_dev_density 0.219) and 6 (C below 0.85) would also escalate; the `parsed-sparse` pre-filter forbids a Tier 1 stop (`artifacts/tier_decision.yaml`).
- Engine: the gateway environment is rule D4 of the T2 engine selection, so the legacy reviewer rotation ran (`t2_engine_effective: legacy`, `panel_fallback_reason: gateway`): sonnet analyzer, haiku qa, opus refactorer.
- Reviewer cards calibrated blind (`artifacts/card-calibration.yaml`): reviewer 1 C 0.81, reviewer 2 C 0.81, reviewer 3 C 0.86; calibrator diversity degraded (no class disjoint from the reviewers).
- Debate (`adversarial/debate-transcript.md`): Round 1 convergence 0.900, Round 2 1.000 on 20 diff points; the Round 2.5 invariant probe found 24 items (16 not handled, 2 HIGH: INV-001 and INV-002, both saying that the agreed fix wording for a blocking finding fails as written); a forced Round 3 closed all 9 forced rows and reshaped the fixes of M-1 and M-3. Base variant B (reviewer 2), combined score 0.8872 against A 0.8329 and C 0.8087 (margin 5.43 points, no tiebreaker).
- Dissent kept: advocate B graded the retire annotate open-set (M-6), the fragment equality (part of M-1), the first-line mirror binding (M-11) and the no-code guard (M-12) Blocking in Round 3, advocates A and C Medium; the coordinator reply step (M-9) was Blocking for B and Medium for A and C; the import cycle (N-2) was Reject for B and Note for A and C. Merged grades follow the two-of-three disposition.
- Not blind and not vendor-diverse: reviewer 1 reported `claude-gw-tier1b`, reviewer 3 `claude-gw-tier1a` and reviewer 2 an OpenAI model on a haiku launch; `identity_source: requested-pinned`, `t2_vendor_diversity: single`. No claim of verified independence is made.

## Procedure notes (deviations from the written protocol, stated plainly)

- Convergence is measured on the disposition each advocate gave (BLOCKING, MEDIUM, NOTE, REJECT), because on a findings list a point raised by one card has two TIE votes by construction; the winner-vote figure after Round 2 was 0.750 and is kept in the transcript.
- The forced Round 3 ran its three advocates in parallel, not in sequence.
- Base B was selected on the quantitative layer: its card names 18 of the 26 tasks because it lists delivered rows (the requirement-coverage proxy rewards that), while the qualitative layer ranked A first (27 of 30 against 26 and 26). The merge took the findings from all three cards.
- The quantitative layer uses documented proxies for finding cards (`adversarial/scoring-quant.md`).
- Open point left in M-1: the lock that keeps writers out through the removal must outlive the compare call; the plan reviser has to choose the form.
- Codegraph readiness was `fresh` at the start of the workflow run; the reviewers used Read and Grep on the plan, spec and code.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 202` = 0.00

## Recommendations

### Recommendation R-001: Fix M-1: Task 17 retire compare position and equality

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 17: (1) keep the first `retire-copy` call in `_apply_removal` before `remove_worktree` as a pre-check, because a refusal there comes before the save and before the Orca terminals are closed (script:4143-4188). (2) Add a second call inside `remove_worktree`: `_apply_removal` passes an optional `before_removal` callable (`remove_worktree` has one production caller, script:4862), which `remove_worktree` runs right after `steps.append("checked again")` (script:4278), before the restore of tracked edits (script:4280) and before the clear (script:4352-4368); it runs `retire-copy` again (copy, then compare), and a nonzero exit returns `kept` and removes nothing, the result the other re-check refusals give (script:4256-4262). (3) Keep writers out until the removal: once that `retire-copy` has exited (never while it runs, because each open of the lock file takes its own `flock`, `src/superclaude/cli/engine/state.py:45-51`), the callable takes an exclusive `fcntl.flock` on each `<worktree>/.dev/decisions/decisions.lock` without holding a source and a destination lock together, refuses (`kept`) unless each source's `digest_of` equals its save digest (`digests`, script:4158; compared at script:4218), and holds the lock through the clear and the removal (script:4352-4379); a source only grows, so a digest equal to the save digest proves that the bytes found equal to the mirror are the saved bytes. (4) Define equality as committed bytes: the mirror equals every source byte through the source's last LF, and an unterminated final fragment is not compared and stays in the verified save (req:408, 412, 414); Task 3 states that the reader does not count an unflagged unterminated final fragment as damage, and Task 15 (plan:217) carries the same definition for the compare. (5) Record the placement as a necessary deviation from design section 14.1 M-5, 'before `remove_worktree`' (source.md:336), under req:193 and req:414 (the requirements win on behavior, plan:19). (6) Acceptance (add to plan:249-250): a canned `uv` handler appends a line to the source after the first call (the recording runner answers 127 to a program with no canned reply, `tests/worktree_cleanup/conftest.py:78-88`) and the second call carries it into the mirror; an append between the re-check and the clear, a waiting writer and an attempted source recreation each give refusal before any deletion, or a final mirror and verified save that hold every byte; an exit 2 on the second call leaves the worktree, the source and the saved files untouched; a source that ends in a fragment retires with exit 0 and the fragment is in the save; a removal refused at step 5 after the clear leaves a registered worktree with no source and a mirror, which req:416 reports as `missing_source`, and the failed-removal test asserts that result. (7) State the residual in the task: the last moments between the lock check and `git worktree remove` are covered only by the lock; no plan wording can freeze a file that a writer outside the lock still writes.
- **Verifier:** re-review: Task 17 places the final source, saved-copy and mirror compare after the re-check and before the clear inside `remove_worktree`, defines equality through the last LF, keeps writers out until the removal, and tests an append between the first copy and the save and between the re-check and the clear
- **Linked deviation(s):** D-M-1
- **Priority:** P0

### Recommendation R-002: Fix M-2: Task 17 repair acceptance names the three exits as alternatives

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 17, plan:251 and the command sentence at plan:244: replace 'runs and exits 0, 2 or 3' with three isolated command tests. (a) Exit 0: a source with a damaged line, built as raw bytes ending in LF (M-13), is repaired; the source bytes are the valid prefix plus the `repaired` event and the evidence copy holds the original bytes. (b) Exit 2: a source that is not damaged is refused by `repair()` with the source and the evidence directory unchanged; the test gets its exit 2 from that refusal, not from a Click usage error. (c) Exit 3: an unwritable evidence directory, and separately a lock held past its timeout, each give exit 3 without acknowledging success and leave the source byte-identical. Task 17 states what each exit means for `repair` (0 repaired, 2 refused, 3 failure); 'damaged' is the reader's own definition, an unacknowledged problem (M-4).
- **Verifier:** re-review: Task 17 runs three isolated `superclaude asks repair` cases (exit 0 for a damaged source, 2 for a source that is not damaged, 3 for an unwritable evidence folder or a held lock) and the acceptance no longer accepts any one of the three
- **Linked deviation(s):** D-M-2
- **Priority:** P0

### Recommendation R-003: Fix M-3: Task 20 acceptance "no Orca call, no git call" cannot pass

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 20, replace the last clause of plan:294 with: 'no Orca call and no git stage, commit, push, stash or fetch; its only git calls are the three read-only shapes of Task 3's lookup: `git remote get-url origin`, `git -C <absolute checkout> remote get-url origin` and `git -C <absolute checkout> worktree list --porcelain`.' The test records argv by patching both the git runner given to `coordinator_checkout()` and `subprocess.run` as `relay.py` uses it, asserts that every recorded git argv has one of these shapes, and that no Orca argv appears. The command finds the checkout it runs in by comparing `Path.cwd().resolve()` with the path `coordinator_checkout()` returns, never with `git rev-parse --show-toplevel` (req:382 names that call, but a third git literal fails the pin test); add `tests/engine/test_callsite_static.py` to Task 20's acceptance command (plan:292).
- **Verifier:** re-review: Task 20 acceptance names the allowed git calls (`worktree list --porcelain` and the origin reads), forbids stage, commit and push, and records both runner and direct subprocess calls
- **Linked deviation(s):** D-M-3
- **Priority:** P0

### Recommendation R-004: Fix M-4: Task 2 torn_tail acceptance covers first and interior lines

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 2, plan:48: replace the clause with two cases. (a) A final fragment without LF is followed by LF and a `flagged torn_tail` line naming the fragment's original byte offset, then the event; a one-line file's first fragment counts as a tail only when it is also the final fragment. (b) A malformed LF-terminated first or interior line gets no flag: it stays an unacknowledged reader problem and `asks outstanding` fails (exit 3 `damaged_source`) until operator repair; appends that do not depend on the fold still work.
- **Verifier:** re-review: Task 2 asserts `torn_tail` only for a final fragment without LF, and a malformed terminated first or interior line stays an unacknowledged problem
- **Linked deviation(s):** D-M-4
- **Priority:** P0

### Recommendation R-005: Fix M-5: Task 17 `retire_copy` has no owner task, and the retire surface must be built together

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 17: create `retire_copy(source, coordinator) -> CopyResult` in `src/superclaude/cli/asks/decision_store.py` in this task and add the file to the files the task edits. It copies with no time reserve (it never returns `mirror_pending`), compares under the source lock, and maps equal, differ and failure to exits 0, 2 and 3; one acceptance line tests those three results. `retire-copy <worktree>` takes the worktree as a plain string (not `click.Path(exists=True)`) and prints `mirror: <file name>` for the mirror it used. `retire-copy <worktree> --annotate --mirror <name>` makes no copy (M-6). Replace the 'allowing exactly' sentence (plan:244): `Runner.check_allowed` (script:427-454) allows exactly these two argv shapes after `uv run --project <the script's own checkout> --no-sync superclaude asks`, with the `--mirror` name matching `[A-Za-z0-9._-]+\.jsonl` and holding no path separator; tests accept each shape and refuse an altered project path, a mirror name with a separator or traversal, and extra arguments; the recording runner needs a canned `uv` reply. The exit-2 test uses a real differing mirror, not a usage error. Add Task 7 to Task 17's `Depends on` line (plan:242), because the annotate step needs the fold.
- **Verifier:** re-review: one task creates `retire_copy` with no time reserve, equal/differ/failed mapped to exit 0/2/3, the mirror name printed, and the allowlist shapes with accept and refuse tests
- **Linked deviation(s):** D-M-5
- **Priority:** P1

### Recommendation R-006: Fix M-6: Task 17 `--annotate` runs after the removal and must read the open set from the whole fold

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 17: '`retire-copy <worktree> --annotate --mirror <name>` runs only after a confirmed removal, meaning the result's steps include `removed the worktree` (script:4387), not only status `removed`. It copies nothing, needs no worktree path, and does not report the retired source as `missing_source`. It takes the open set from the fold of all sources (every registered worktree source, `Coordinator.jsonl` and all mirrors), keeps the asks whose `asked` line is in the named mirror, and writes one `source_retired` for each (id `source_retired:<ask_id>:<source name>`, req:302), so a rerun adds nothing; an ask already closed in `Coordinator.jsonl` gets none.' Acceptance adds one ask answered in `Coordinator.jsonl` before the retire (no annotation) beside one still-open ask (exactly one annotation), a rerun that adds nothing, and the existing 'a failed removal annotates nothing' case (plan:249).
- **Verifier:** re-review: Task 17 `--annotate` accepts an absent worktree, takes the open set from the whole fold, and a test with one answered and one open ask writes exactly one `source_retired`
- **Linked deviation(s):** D-M-6
- **Priority:** P1

### Recommendation R-007: Fix M-7: Task 15 mirror tokens reach `reason` and `ledger_reasons` untested

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 15: extend `tests/asks/test_module_relay.py` with two cases: a tick whose mirror copy is skipped for time gives `ledger_reasons` containing `mirror_pending`, and `reason` is `mirror_pending` when the relay is healthy; a relay reason plus `mirror_diverged` keeps the relay reason in `reason` and lists `mirror_diverged` in `ledger_reasons`. Add `tests/asks tests/engine -q` to the Task 15 acceptance command (plan:222).
- **Verifier:** re-review: Task 15 acceptance runs a module test that `mirror_pending` and `mirror_diverged` reach `reason` and `ledger_reasons` in the stated order
- **Linked deviation(s):** D-M-7
- **Priority:** P1

### Recommendation R-008: Fix M-8: Task 20 no acceptance line checks `not_coordinator_transcript` in the help and the reference doc

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 20 acceptance: add one criterion: `superclaude asks answer --help` names `not_coordinator_transcript`; `docs/reference/decision-ledger.md` (created by Task 4) has the short section on the exit tokens naming it; a test greps both; `make lint` accepts the document and `tests/asks/test_spec_examples.py` still passes.
- **Verifier:** re-review: Task 20 acceptance asserts `not_coordinator_transcript` in the command help and in `docs/reference/decision-ledger.md`
- **Linked deviation(s):** D-M-8
- **Priority:** P1

### Recommendation R-009: Fix M-9: Task 25 the coordinator step of sending the waiting Dispatch reply is not carried

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 25, plan:355: add to the patch artifact, inside edit 5 (the closing table and binding rules, req:556), one sentence: after `superclaude asks answer` exits 0 the coordinator sends any Dispatch reply the worker waits for through the existing authorized route, and the human answer never waits for Decide, scoring or the mirror copy; give it a pin text as each edit has one, and list it in the artifact's edit list (plan:360). Task 20 acceptance adds one check: the recording command completes with exit 0 while Decide and the mirror copy are unavailable (no Decide or mirror call in the answer path).
- **Verifier:** re-review: the held Task 25 patch carries the sentence that the coordinator sends any waiting Dispatch reply after recording, without waiting for Decide, scoring or the mirror copy
- **Linked deviation(s):** D-M-9
- **Priority:** P1

### Recommendation R-010: Fix M-10: Task 2 crash between the LF write and the torn_tail flag

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 2: write the LF, the `flagged torn_tail` line and the event as one buffer through the short-write loop, then fsync once; never flag a terminated line. State that a single write is not an atomicity guarantee: a write cut after the LF leaves a malformed terminated line that the reader reports as `damaged_source` (exit 3) and that `repair` restores. Acceptance adds: a write cut after the LF byte, and one cut inside the flag line, each leave a source for which `read_source` reports an unacknowledged problem and `repair` restores the source; a retry preserves every byte and never acknowledges a malformed terminated line without a valid flag naming its offset.
- **Verifier:** re-review: Task 2 tests an interruption after the LF and before the flag, and states that recovery needs `repair`
- **Linked deviation(s):** D-M-10
- **Priority:** P1

### Recommendation R-011: Fix M-11: Task 15 first-line damage against the mirror binding after a repair

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 15, with the Task 16 acceptance: a `repaired` event in the source takes precedence over the first-line binding. The source's own old mirror is identified by the preserved original (the evidence copy that the `repaired` event names): the mirror under the plain name whose first-line hash equals the first-line hash of that evidence copy is renamed `<name>.diverged-<UTC time>.jsonl` and a fresh copy is written under the plain name; no hash-suffixed mirror is created for the repaired source; a different retired mirror of a genuinely reused worktree name keeps its own history. The fold never reads a `*.diverged-*.jsonl` file as a source or as retired history. Task 16 acceptance adds: a source with a damaged first line is repaired, copied and folded, and then `asks outstanding` no longer exits 3 for it, its questions are back and no hash-suffixed mirror exists; and a reused worktree name still gets its own hash-suffixed mirror.
- **Verifier:** re-review: Tasks 15 and 16 state that a `repaired` event overrides the first-line binding and test first-line damage, repair, copy and fold
- **Linked deviation(s):** D-M-11
- **Priority:** P1

### Recommendation R-012: Fix M-12: Task 20 the no-code answer fallback must prove that the fold is complete

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 20: the no-code fallback applies only when the open set is proven complete: it refuses with exit 3 and appends nothing (the open set cannot be read, as design M-6 states) when `Fold.complete` is false (plan:108), when the view carries `cursor_behind`, or when a pending row of the delivery store `asks.json` has no `asked` line in the fold (this covers a relayed ask whose ledger append failed, plan:182). Acceptance adds: one recorded open ask beside one relayed ask whose `asked` line was never written gives exit 3 with nothing appended; a bound-code answer under unrelated damage still succeeds; the no-code answer succeeds again once the fold is complete. A proposed exit 2 `ambiguous` (A) is not used; this text takes exit 3 because the open set cannot be proven (B and C); a reviser who prefers exit 2 must keep one code in the task and the tests.
- **Verifier:** re-review: Task 20 refuses the no-code fallback unless the fold is complete and no pending delivery-store row lacks its `asked` line, with a test
- **Linked deviation(s):** D-M-12
- **Priority:** P1

### Recommendation R-013: Fix M-13: Task 3 damage fixtures must be raw bytes ending in LF

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 3 acceptance, one sentence, applying to Tasks 2, 16, 18, 19 and 20: 'A damage fixture is written as raw bytes ending in LF directly, never through `append`, and each damage test first asserts that `read_source(...)` reports at least one unacknowledged problem; a separate fragment-then-`append` fixture proves the acknowledged `torn_tail` behavior and is never the only damage fixture of a failure or repair test.'
- **Verifier:** re-review: Tasks 3, 16, 18, 19 and 20 build damage as raw bytes ending in LF and assert the reader's unacknowledged-problem count first
- **Linked deviation(s):** D-M-13
- **Priority:** P1

### Recommendation R-014: Fix N-1: Task 15 reserve constant not stated

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 15 names the reserve, for example `MIRROR_RESERVE_S = 10.0` in `decision_store.py` (A proposed 5.0, C 10.0; any value of at least the 5-second NFR-006 floor), and adds one acceptance line that a remaining time just under the reserve skips the source.
- **Verifier:** re-read: Task 15 states the reserve value
- **Linked deviation(s):** D-N-1
- **Priority:** P2

### Recommendation R-015: Fix N-2: Task 14 possible import cycle between `relay.send` and `decision_ingest`

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 14 puts the code lookup in `decision_store.py`, which imports nothing from `relay` (for example `asked_code(source, ask_id)`), or has `relay.send` import it inside the function with a one-line comment, as `module.py:101-103` does for `coord_watch.target`; the task states which.
- **Verifier:** re-read: Task 14 imports the lookup inside `send` or states how the cycle is avoided
- **Linked deviation(s):** D-N-2
- **Priority:** P2

### Recommendation R-016: Fix N-3: Task 3 test list misses the misfit check at `test_callsite_static.py:61-62`

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 3 adds that the asks branch of `misfits` (`tests/engine/test_callsite_static.py:61-62`, checked by the test at line 70) must also accept the new `-C <root> worktree list --porcelain` policy, without widening `GIT` in `tests/engine/test_callsite_inventory.py`.
- **Verifier:** re-read: Task 3 names `tests/engine/test_callsite_static.py:61-62`
- **Linked deviation(s):** D-N-3
- **Priority:** P2

### Recommendation R-017: Fix N-4: Task 17 is large

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 17 may be split into 17a (`retire_copy`, `decision_commands.py` with `repair` and `retire-copy`, both pins, the docs table, `tests/asks`) and 17b (the script allowlist entry, both hook calls of M-1, `tests/worktree_cleanup/test_retire_copy.py`), keeping the package 4 gate (plan:253) on 17b.
- **Verifier:** re-read: Task 17 is split or its acceptance names each part
- **Linked deviation(s):** D-N-4
- **Priority:** P2

### Recommendation R-018: Fix N-5: Finding labels missing from tasks

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Append the labels of the previous review's notes (design section 14.3; N-1 Depends-on lines, N-2 Task 23, N-3 Task 26): N-1 to Tasks 10, 14, 16, 20 and 21 (B listed 10, 14, 20 and 21; Task 16's Depends line at plan:229 follows from N-1 too), N-2 to Task 23 (plan:329) and N-3 to Task 26 (plan:371). Form only, no behavior change.
- **Verifier:** re-read: the listed tasks carry the finding labels of the earlier review's notes
- **Linked deviation(s):** D-N-5
- **Priority:** P2

### Recommendation R-019: Fix N-6: Task 20 an unmatched answer next to damage

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 20 states that an `unmatched` result (no open ask has the code) while unacknowledged damage exists anywhere in the ledger is exit 3, not exit 2, because a destroyed `asked` line cannot be tied to an ask id.
- **Verifier:** re-read: Task 20 states that an unmatched answer next to unacknowledged damage exits 3
- **Linked deviation(s):** D-N-6
- **Priority:** P2

### Recommendation R-020: Fix N-7: Task 17 unbounded `prune --apply` hook

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 17 gives the hook call a stated timeout, treats expiry as a nonzero exit (refuses the removal), and tests it with a stub that hangs.
- **Verifier:** re-read: Task 17 states a time bound for the hook in `prune --apply`
- **Linked deviation(s):** D-N-7
- **Priority:** P2

### Recommendation R-021: Fix N-8: Task 9 and Task 12 the 2,000-entry time check can pass on a single-event path

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 9 states a batch form (read the ids once, append the missing ones in one lock hold and one fsync), and Task 12's time test covers 2,000 new asks on the first tick.
- **Verifier:** re-read: Tasks 9 and 12 state a batch form for the 2,000-entry check
- **Linked deviation(s):** D-N-8
- **Priority:** P2

### Recommendation R-022: Fix N-9: Task 19 acceptance has no damage cases

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 19 acceptance adds: a damaged first line and a damaged interior line (raw bytes ending in LF, M-13) each give exit 3 `damaged_source` with `ledger damaged: <n> unreadable lines in <path>` printed first, and a flagged final fragment (M-4) does not give exit 3.
- **Verifier:** re-read: Task 19 acceptance holds a damaged-source case and a flagged final-fragment case
- **Linked deviation(s):** D-N-9
- **Priority:** P2

### Recommendation R-023: Fix N-10: Task 2 an fsync failure is not refused on a retry

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 2 states that the duplicate path fsyncs before it answers (or stays refused until an fsync succeeds) and adds a retry-after-fsync-failure case.
- **Verifier:** re-read: Task 2 states that the duplicate path fsyncs before it answers
- **Linked deviation(s):** D-N-10
- **Priority:** P2

### Recommendation R-024: Fix N-11: Task 14 the lookup has no input that locates a source

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md
- **Change:** Task 14 states one way: an optional `code_for` argument of `send` (ask id to code or None) passed from `AsksRelayModule.output` (module.py:117-124), with the default None leaving the CLI body unchanged; the N-2 import choice then no longer matters for `send`.
- **Verifier:** re-read: Task 14 names the input that locates a source
- **Linked deviation(s):** D-N-11
- **Priority:** P2

