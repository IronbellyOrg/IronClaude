### Variant 2 Advocate (sonnet:qa-card advocate), Round 1

**Position**: Variant-2 is thinner. It misses everything wrong with Task 12 and its severity labels are inconsistent. Even so, it found the one defect no other card caught, and that defect makes an acceptance check impossible to pass (C-005). It is also the only card that audited the coverage matrix (C-010), and it correctly marks the Task 5 write-free promise as blocking (X-001). The advocate ran nothing and only read files.

**Steelman of Variant 1**:
Variant-1 read all of the plan from line 60 on and all of `source.md`, then checked the repo to see how the plan's instructions collide with the code and tests that exist today. Verified: `create_args` hard-codes `"--enabled"` (net.py:52); `FakeOrca` makes every created row `enabled: True` (test_asks.py:552); the plan says a recreated job must stay disabled (plan:173, :192) and nothing handles that, so C-001 is real. The existing tests compare the whole dict (`{"status":"exists","enabled":True}` at test_asks.py:563-566, `{... False}` at :596) on fake rows with no `reuseSession` key, while plan:193 requires them to pass unchanged and never says what a missing key means, so C-002 is real. The harness test (tests/engine/test_callsite_inventory.py:496-502) requires that no policy except `control` admits a harness argv and that `control` admits only `automations list --json`; a `control` entry for `automations remove` would break it, and tests/engine/test_allowlist_asks.py:123 explicitly requires `CONTROL` to refuse `["automations","remove",...]`, which variant-1 did not cite, so C-003 is real and stronger than stated. C-006 and C-007 are real gaps. It listed what it checked, what held up and what it skipped (S-003), and gave a fix per finding (S-002).

**Key strengths claimed**:
1. C-005 is real, unique and hard to pass. Plan:173 requires asserting `--fresh-session` is absent, and plan:180 requires a repo search that finds nothing for `fresh-session` in `src/` or `tests/`. A direct negative assertion contains that text, so it would fail the search. Grep of `src` and `tests`: the only hits today are net.py:44 and test_asks.py:573; any new assertion adds a hit. Variant-1 cited these exact lines and still missed the conflict. Variant-2 also offered two ways out: separate production uses from test references, or assert the complete expected argv.
2. C-004 and X-001: the Task 5 write-free promise is blocking. Plan:87 says "A pure function: it writes nothing"; plan:95 asserts no file write; plan:72 and :77 have the same function write the record; plan:101-107 add `waiting_since` and `last_alert` writes for `wait` and `ambiguous`, which are the idle-branch answers; plan:106 tests persistence for an `ambiguous` host. Task 9 runs the whole `tests/cli/` folder (plan:150), so Task 5's check would be re-run after Task 6 lands. Variant-1's own F4 says "Task 5's check can fail once Task 6 lands" yet marks it non-blocking, which is the definition of an unpassable check. Plan:101 allows a `waiting.py` that decide.py imports, which is the fix both cards want, but the plan never says the write-free function stays separate.
3. C-010: the coverage matrix is checked, and it is thin. artifacts/coverage-matrix.json reports `coverage_pct: 1.0` but also `coverage_degraded: "parsed-sparse"` and `coverage_pct_union: 0.8718`. Five inferred rows (INF-002, 003, 004, 012, 031) are unmapped. No row has a `line` in 133-160; in 175-199 the only rows are 203 and 208-209 neighbours; lines 323, 324, 326 and 328 have no row, while 325 and 327 do. Variant-2's F3 says plainly that this is a matrix accounting defect, not proof the plan lacks those behaviours. Variant-1 never looked at the matrix.
4. X-005: variant-2 avoids an overclaim. tests/engine/test_allowlist_asks.py:119-122 calls `net.create_args("--enabled")` as a bad workspace value; it is a malformed-input test, not a pin of the flag. `test_sentinel_pins.py:155` does pin `"--enabled" in create`, and so does test_asks.py:573. So variant-1's "three tests pin it" is really two. F1 still stands.
5. C-012 and C-008 are handled calmly. Both cards verified the gate rules. On the Task 9 to Task 10 `--help` deferral, variant-2 read plan:149 ("until then the check covers the four of this phase") and judged it explicit, not a failure.

**Weaknesses identified in Variant 1**:
1. It missed C-005. Its "What held up" section lists the exact `fresh-session` lines it should have tested against plan:180.
2. F4 is graded non-blocking while its own claim is that a check "can fail" (X-001).
3. F1 overstates: one of the three claimed pins (test_allowlist_asks.py:120) is not a pin (X-005). F3 is also partly inferred, and the card says it did not read `harness_orca_argvs` or `shape_ok`.
4. It read the plan from line 60 only and skipped Tasks 1 and 2 (C-011). It also says the T1 card's line numbers don't match, then uses the same numbers itself (X-003).
5. F8 may misread `source.md:196`: "listed as a follow-up in the report" most likely means this review's report, not the Task 14 interface document. F7 is a residual gap of low value.
6. All three blocking findings sit in Task 12; nothing else in the plan is graded blocking, so its confidence in the rest is thin.

**Concessions**:
- It missed Task 12 entirely. C-001, C-002 and C-003 are all real. Its "12 of 14 adherent" count treats Task 12 as fine.
- X-004 is confirmed. The table grades F1, F2 and F3 MEDIUM (card lines 18-20); the findings block grades them MAJOR, with blocking true for F1 and F2 (lines 41-43). The table cells also say "Blocking" next to a MEDIUM label.
- X-006 overreaches in wording. Variant-2's F3 lists "upstream launch safeguards" as omitted. Task 14 (plan:215) covers them and `source.md:3` bars Coder-repo edits. Its hedge keeps this from being a true conflict.
- Per-task evidence is thin: no per-task files read, no "not checked" list (S-003). F3 gives no next action and there is no recommendations section (S-002). The `plan` role on a coverage-matrix citation is also loose.
- Two blocking findings is too few. Variant-1 has three blocking findings variant-2 never saw.

**Shared assumptions**:
- A-001: QUALIFY. Every plan, net.py and test_asks line checked matched the cards. But the worktree is dirty (plan and artifacts are untracked), and variant-1 itself says the T1 card's plan line numbers do not match the file. Treat citations as valid only if re-read before any edit.
- A-002: QUALIFY. A forward reference is a defect only when no later check ever closes it. Task 9's "until then" scoping is fine on its face; the real gap is that Task 10 never re-checks (C-008). Order does matter for X-001, because earlier tasks' tests are re-run in later tasks (plan:150).
- A-003: ACCEPT. Plan:193 and :186 explicitly say "keep passing" and "keeping ... true". That makes test_asks.py:563-566, test_callsite_inventory.py:496-502 and test_allowlist_asks.py:123 binding. The exception is a test the plan itself orders changed (test_asks.py:573).

| Point | Superior | Evidence |
|---|---|---|
| S-001 | both-valid | Prose vs table; both end in the findings block. |
| S-002 | variant-1 | Recommendations per finding; variant-2's F3 has no next action. |
| S-003 | variant-1 | Checked / held up / not checked list vs a bare 12-of-14 count. |
| C-001 | variant-1 | net.py:52 `--enabled`, test_asks.py:552, plan:173 and :192. |
| C-002 | variant-1 | test_asks.py:563-566 and :596 exact dicts, no `reuseSession` key. |
| C-003 | variant-1 | test_callsite_inventory.py:496-502; test_allowlist_asks.py:123 makes it stronger. |
| C-004 | variant-2 | Plan:72, :87, :95, :101 and :150; unpassable once Task 6 lands, so blocking. |
| C-005 | variant-2 | Plan:173 and :180 conflict; grep shows only net.py:44 and test_asks.py:573 today. |
| C-006 | variant-1 | Plan:131 lists fewer options than `decide`. |
| C-007 | variant-1 | Plan:72 and :94 give no order for the two overlapping no-record rules. |
| C-008 | both-valid | Plan:149 scopes the check explicitly; Task 10's acceptance still has no re-check. |
| C-009 | both-valid | `source.md:196` "the report" is ambiguous; low value. |
| C-010 | variant-2 | The matrix is `parsed-sparse` with 5 unmapped rows; spans 133-160 and 175-199 have no rows. |
| C-011 | variant-1 | It disclosed that Tasks 1-2 were not read; variant-2 gives counts without evidence. |
| C-012 | both-valid | Both verified; no defect. |
| X-001 | variant-2 | Variant-1's F4 says the check "can fail" yet marks it non-blocking. |
| X-002 | both-valid | Plan:149 scoping is explicit; Task 10 gap is minor. |
| X-003 | both-valid | A card-internal wording quirk; no effect on the plan. |
| X-004 | variant-1 | Table says MEDIUM, findings block says MAJOR and blocking; variant-2 is inconsistent. |
| X-005 | variant-2 | test_allowlist_asks.py:119-122 tests a malformed workspace, not a pin; variant-1 overcounts. |
| X-006 | both-valid | Task 14 (plan:215) covers the safeguards; variant-2's point is only about matrix accounting. |
| A-001 | both-valid | QUALIFY: re-read lines before relying on them. |
| A-002 | both-valid | QUALIFY: a forward reference is a defect only when never closed. |
| A-003 | both-valid | ACCEPT: existing tests bind, except where the plan orders an edit. |

Not checked: `harness_orca_argvs` and `shape_ok` (so C-003's exact admit/refuse behaviour rests on the test asserts, not the matcher), Tasks 1 and 2, and whether Task 13's contract text mentions `fresh-session` in a way that would hit the plan:180 search.
