## Why D1-a carries a condition (2026-12-01)

**Owner answer on card D1:** `D1-a`, "D1-a and add a note" (settled row S9). **Owner's condition, the same day:** "D1-a with the caveat that the recommendations and findings are pursued": the engine converges on one end-state core finding format and a file-aware ledger, so it can later serve code review, Decide and adversarial debate. This comment records the findings behind that condition, because the evidence note (`.dev/issues/review-panel-unify/findings-v1-v2-cycles.md` in the coordinator's checkout) is not in the repo. All code facts below were read on `origin/integration` at `51fc62701`; no code was run.

### 1. The two finding formats

- **findings-v1** (`src/superclaude/cli/review/findings.py`, added 2026-11-11 by PR #498) is spec-panel's format. It is the only one with memory from one review round to the next: "prior" lines (a later review can say "finding F3 is now resolved"), the ledger `review-ledger/1` (`ledger.py`) and the fix map. The 3-review cap depends on that memory.
- **findings-v2** (`findings_v2.py`, added 2026-11-12 by PR #519) is reflect's format for its Tier 2 shadow panel, a one-pass review that decides nothing yet. It is built on v1: it imports v1's private helpers `_HEAD_FINDINGS`, `_ID`, `_blocks_after` and `_check_flat` (`findings_v2.py:15-22`). Neither file has changed since it was added.
- Neither format is the "legacy" engine. Legacy is reflect's original Tier 2: YAML reviewer cards and the `/sc:adversarial` debate.

### 2. What v2 adds: seven fields

| Field | What it is | Read by today |
|---|---|---|
| `citations` | where the evidence is, as file, line range and optional quote | `verify-citations`, `review cluster` (matches the same defect by file and nearby lines), the card converter |
| `lens` | which review produced the finding: spec, reflect-pre or reflect-post | clustering (chooses the primary citation) |
| `deviation_class` | reflect's after-the-work taxonomy (authorized, necessary, drift, regression) | clustering, the card converter |
| `reflect_category` | reflect's plan-defect vocabulary, mapped onto v1's categories | the card converter |
| `coverage_rows` | which assigned parts of the plan the finding belongs to | clustering, `verify-citations` |
| `self_confidence` | the reviewer's own confidence | nothing outside `findings_v2.py` and its tests |
| `channel` | defect, evidence gap or advice | nothing outside `findings_v2.py` and its tests |

### 3. Four rules differ, not just fields

1. v1 needs an exact quote (`anchor`); v2 makes it optional when citations exist.
2. v1 accepts prior lines; v2 refuses them, so v2 has no round-to-round memory.
3. v1 accepts an empty block as "no findings"; v2 needs proof of what the reviewer checked.
4. v1 lets a MAJOR finding be non-blocking (consequence grading, PR #582); with `reflect_category` set, v2 makes every MAJOR blocking.

### 4. Why D1-a, and the debt it keeps

- D1-a keeps the only format with round memory as the core. Making v2 the core (D1-b) would first have needed prior lines, a ledger and a fix map added to v2, and would have moved reflect's legacy vocabulary (`reflect_category`, `deviation_class` and rule 4 above) into spec-panel's loop.
- The debt D1-a keeps is that v1's machinery is path-blind: a ledger row stores a line span with no file (`ledger.py:196-197`), `review merge` reads one document (`merge_cmd.py:29-35`), and two findings on line 10 of two different files can count as the same defect, because the match compares lines and requirement ids but never the file (`findings.py:367-378`). That blocks any multi-file caller such as code review. The 2026-11-11 design already named the fix: a path-aware ledger, `ledger/2` (its open item O-5).
- Two parsers that share private helpers can drift silently; v2's best parts (checkable citations, path-aware matching, coverage proof) are the newest parts of the engine and should become optional parts of the core, not stay reflect-only.

### 5. Where the condition is carried

| Where | What it now requires |
|---|---|
| RP-4 (#1001) | A Convergence section in the plan naming the end-state core format, the fate of each of the 7 fields, the 4 rule differences, `ledger/2` and parser consolidation with their owners; Gate P fails without it |
| RP-5 (#1002) | Citation checking in the core with one shared function, and one grading statement that places each of the 4 rule differences, with a test each |
| RP-9 (#1006) | Telemetry records which finding format, parser and ledger schema a run used; old records still validate |
| RP-12 (#1009) | The cross-caller test asserts both callers parse through the core model and obey the grading statement |
| {{F1}} | Code review (pr-submit, implement QA, auggie-review) on the shared core, with `ledger/2` |
| {{F2}} | Decide's two engine edits (a `decide` lens and a shared hard-fail citation check); it asks you whether they wait for RP-5 |
| {{F3}} | Adversarial debate as an engine merge strategy |
| {{F4}} | One findings parser; reflect's fields become an extension of the core format |

The four follow-ups are linked, not sub-issues, and do not change this issue's close rule. Their blocked-by links ({{F1}} and {{F3}} blocked by #1009, {{F2}} and {{F4}} blocked by #1002) are the agents' proposal (INFERRED). Nothing here is a new owner decision; the open choices sit as cards in {{F1}}, {{F2}} and {{F3}}.
