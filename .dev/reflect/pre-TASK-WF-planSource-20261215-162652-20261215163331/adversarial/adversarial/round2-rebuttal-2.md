### Variant 2 Rebuttal (Round 2, final)

**1. Answer on C-004 and X-001.** Conceded: X-001 is not blocking, MAJOR. A careful implementer can pass every check (plan lines 68-110 and 141-170 re-read).

- The contradiction in the plan's text is real. Task 4 (plan:72, :77) has the "same answer function" write the record on a first-seen `keep`. Task 5 (plan:87) calls that same function "A pure function: it writes nothing". Task 5's test asserts "no file write" (plan:95).
- Task 5's own cases are satisfiable. The first-seen record write needs a connected terminal, and Task 5 covers only the branch with no connected terminal, where the answer function writes nothing today.
- Task 6 is where the trouble starts. It says "Extend the decision step in decide.py (or a small waiting.py it imports)" (plan:101). If the `waiting_since` and `last_alert` writes go inside the answer function, most Task 5 cases fail (they end in `wait` or `ambiguous`, which write state under Task 6), and Task 9 re-runs all of `tests/cli/` (plan:150), so the Task 5 test would fail then. If the writes sit in a wrapper or in `waiting.py`, every check passes.
- So there is a way out, and the plan names it as an option. "Unpassable" was wrong. The right description: the plan's literal path ("extend the decision step") breaks Task 5's test, and an unstated design choice rescues it. The fix is one sentence in Task 5 or 6: the answer function stays write-free except the first-seen record, and the waiting state is written by a separate step.
- The same-function wording in Task 4 is still a plain contradiction. C-004 as a defect stands: both-valid.

**2. The 7 disputed points.**

| Point | Position | Decisive evidence |
|---|---|---|
| C-004 | both-valid | The wording contradicts itself (plan:72, :87, :95, :101). Variant-1 had the severity wording wrong in F4's phrasing; variant-2 had it wrong in grading it blocking. |
| X-001 | variant-1 | Task 5's idle-branch test is passable, and plan:101 names `waiting.py` as the escape. MAJOR, not blocking. |
| C-008 | variant-1 | Plan:149 says "Task 10 extends it", but Task 10's acceptance (plan:163-167) has no `--help` check. "Explicit, not a failure" was too generous: the promise is unbacked. Minor. |
| X-002 | variant-1 | Same evidence as C-008. Only plan:220 checks `--help`, and only for `decide`. |
| C-009 | variant-1 | No report section in source.md. The Coder-side follow-ups at :75-76 are routed to Task 14 (plan:215). The `COORD-Ironclaude-2` title follow-up is not in Task 14's line 215. Real but low value. (Line 196 itself was truncated in the advocate's grep and not re-read.) |
| X-003 | variant-2 | Variant-1 already conceded this. Its statement that the T1 card's line numbers don't match was false. |
| X-006 | both-valid | F3 is a coverage-accounting point, not a claim that behaviours are missing. A matrix row pointing to Task 14 would not edit the Coder repo, so source.md:3 is not breached. The wording "upstream launch safeguards" overreached. |

**3. Concessions about variant-2.**

- X-004: the grading is inconsistent. The table says MEDIUM while the findings block says MAJOR with blocking true. F2 was marked blocking on the unpassable-check reasoning now withdrawn.
- Per-task evidence is thin: no per-task files read, nothing under "not checked", and F3 has no next action.
- Variant-2 missed all of Task 12. C-001, C-002 and C-003 are real, and variant-1 found them.
- Two blocking findings is too few. After this round only C-005 survives as blocking from variant-2.
- X-005 stands in variant-2's favour: test_allowlist_asks.py:119-121 feeds `--enabled` as a bad workspace value, so it is not a pin. Variant-1 accepted this.
- Variant-1's F3 point about test_allowlist_asks.py:123 refusing `automations remove --id` matches variant-2's own earlier reading. It strengthens F3 and is not a variant-2 error.

**4. Final blocking grades.**

Variant-1 findings:

| id | Blocking | Reason |
|---|---|---|
| F1 | yes | The `--enabled` hard-code (net.py:52) conflicts with the plan's "stays disabled" rule (plan:173, :192). It still stands on test_asks.py:573 and test_sentinel_pins.py:155. |
| F2 | yes | Existing tests compare whole dicts with no `reuseSession` key (test_asks.py:563-566, :596). Plan:193 says they must pass unchanged and never defines a missing key. |
| F3 | no (MAJOR) | A control-policy entry with a strict id pattern can satisfy both instructions. The conflict depends on the command's real shape, which source.md:208 says is unverified. Task 12 should name test_allowlist_asks.py:123. |
| F4 | no (MAJOR) | The Task 5 write-free contradiction. A single implementer can pass every check. |
| F5 | no | Task 8 lists fewer options than `decide` (C-006) (carried). |
| F6 | no | No order is given for the two overlapping no-record rules (C-007) (carried). |
| F7 | no | Residual gap of low value (carried). |
| F8 | no | The `COORD-Ironclaude-2` follow-up is missing from Task 14. Real, low value. |

Variant-2 findings:

| id | Blocking | Reason |
|---|---|---|
| F1 | yes | C-005. Plan:173 asks to assert `--fresh-session` is absent. Plan:180 requires a search of `src/` and `tests/` to find no such text. The obvious assertion fails the search. |
| F2 | no (MAJOR) | The Task 5 write-free contradiction, downgraded from blocking as explained in section 1. |
| F3 | no | Coverage-matrix accounting (`parsed-sparse`, five unmapped inferred rows). Not evidence of missing behaviour. |

Not checked by this advocate: source.md line 196, the two card files themselves in this round, and the repo test files. Nothing was run.
