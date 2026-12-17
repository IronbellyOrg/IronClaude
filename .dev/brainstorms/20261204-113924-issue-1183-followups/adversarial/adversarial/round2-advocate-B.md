# Round 2 rebuttal: advocate for variant B (refactorer persona)

## Responses to criticism

Paths are relative to the repository root; `SK` is `src/superclaude/skills/sc-issue-protocol`, `LK` is `SK/scripts/estimate_lookup.py`, `ET` is `src/superclaude/cli/estimate/estimate_table.py`.

**From A, Round 1**

1. *B's header-match test couples every owner edit to a table rebuild, against `SK/refs/estimate.md:71` ("Clay changes one by editing the block, with no code change").* **Conceded.** The header can honestly claim only "the owner values at build time", which needs no CI test against the shipped file. Replaced by B's build-from-fixture test (`test_header_policies_follow_the_constants_block_of_the_definitions_file`: 300 and `close` in a copied block give 300 and `close` in the header, hash unchanged) and a one-time acceptance line in the pull request (C-009). No existing test compares shipped header policies (`tests/estimate/test_estimate_table.py:225` and `tests/skills/test_issue_estimate_apply.py:593` compare only `definitions_sha256`), so no coupling remains. B's Q3 is withdrawn.
2. *B and C would write the owner range `["p25","p75"]` over the stored set p25, p50, p75.* **Rebutted, and A has withdrawn it** (A Round 2, B-1): `.dev/estimation/policy.json` marks `range_quantiles` as owner value O-6 with p25, p50, p75 only as an illustration, and the stored set is visible in every `families` record. The header key is the owner range.
3. *The raise inside `_headline` changes the output of `.dev/estimation/tools/launch_before_after.py:132`.* Conceded in Round 1; A's separate function is the placement (part d below).

**From C, Round 1**

1. *B's guard keeps arbitrary route text for `simple`/`medium` and leaves duplicates writable.* **Rebutted for `simple`/`medium`; duplicates stay a named residual.** A non-complex result cannot make a `design` route stale, and the script cannot choose `design` (it needs the acceptance-criterion judgment of `SK/refs/claim.md:61`). An unknown word on a non-complex issue is a broken worker line that `brief.py:174-175` refuses with `bad-route`: it fails closed. Refusing two route lines would go through the only refusal path (`LK:1347-1355`) and drop the whole estimate block, a bigger loss.
2. *The header-match check forces regeneration on every owner edit unless scoped to release acceptance.* **Conceded**; it is now one acceptance line in the pull request.
3. *A and B leave the failure path unresolved (X-002).* **Rebutted**, with A: on an unusable estimate `_apply` returns at `LK:1544-1548`, before `_headline`, so `Complexity:` is still the worker's word and nothing went stale. A worker `complex` with `design` there breaches `SK/refs/claim.md:61`. Rule f (`SK/refs/claim.md:82`) and its pin (`tests/skills/test_issue_estimate_claim_wiring.py:595-596`) stay. C itself marks this as an owner decision.
4. *Copying three values leaves the build's refusal rule underdefined (C-008).* **Partly conceded.** The rule is now exact (Final positions, C-008): refuse, before anything is written, a missing or duplicated block (existing behaviour), JSON that does not parse, a missing `estimate_constants` object, or a missing one of the three keys; copy an explicit `null` as `null`; no value-membership check, because the lookup already checks the same block at claim time (`LK:862-901`) and the build only copies.

**From A, Round 2, aimed at B**

A adopts B's unknown-word guard, B's shared block finder and `schema_version` "1", and rejects a second membership validator: agreed on all four. A's "zero or two lines left byte-equal, never refused" is B's mapping unchanged. A's only open ask of B was the header-match test; it is dropped (A-1 above).

## Inventory check

Read-only `rg` over `src/`, `docs/`, `tests/`, `plugins/`, `.dev/estimation/` with phrasings A did not use: `spec-route|spec_route|spec route` (case-insensitive), literal `design|brainstorm`, `complex` and `brainstorm` on one line, `route` with `worker|derive|estimate|stays|judg`, `stays as|as the (accuracy )?worker wrote`, `derives it|no step deriv|judges it|stays with the worker`. Off-subject hits (review-loop notes, sweep, observe, dataset rows, fixtures) were read and dropped.

**Result: A's CHANGE list (rows 1 to 8, plus test rows 19, 20, 23, 24) is complete.** No further line states the old rule. Hits A's table lacks, all STAY:

| File:line | Text (shortened) | Verdict | Why |
|---|---|---|---|
| `docs/designs/issue-watcher-status-pipelines.md:20` | Spec row: "`/sc:design` when the issue is well defined, else `/sc:brainstorm` with a handoff to `/sc:design` for high complexity or scope" | STAY | describes the command choice, not who writes the line |
| `src/superclaude/cli/issue_pipeline/brief.py:101` | comment "the spec route is already inside launch-prompt.md" | STAY | reader, governed levels |
| `tests/issue_pipeline/test_brief.py:108`, `:111` | asserts `SK/refs/claim.md` contains "`spec-route: design\|brainstorm — <reason>`" and "every Complex issue, is `brainstorm`" | PIN, STAY | inside A's row 24 range, but worth naming: they pin row 9 byte-wise, so `SK/refs/claim.md:61` must not be reworded |
| `SK/refs/claim.md:106` | route-floor guarantee for a medium or complex feature without `--stage` | STAY | about `next-steps.md`, not the route line |
| `.dev/estimation/evidence/estimator-plan-source.md:40`, `.dev/estimation/evidence/proposal.md:245` | "every restated copy of the rule changes together" | STAY | historical plan text about the 16-hour cutoff |

Negative evidence: `plugins/` has no hit for any phrasing; `.dev/estimation/tools/` has no hit (so `launch_before_after.py` builds no route line, confirming the raise is inert there); no test greps `docs/designs/issue-watcher-status-pipelines.md:77` or `.dev/estimation/evidence/estimator-status.md:7`. Not searched: the copies that `make sync-dev` regenerates, which are never staged.

One correction to A's row 20 and to B's own Round 1 claim: the idempotence test `tests/skills/test_issue_estimate_claim_wiring.py:551` calls `_claim(tmp_path)`, whose default is `phase: int = 1` (`:325`). At phase 1 `_headline` returns before any rewrite (`LK:1474-1475`), so that test never exercises the raise. B's T-06 (two `apply` runs at phase 3) is therefore required, not optional.

**The end-to-end test after the raise** (`tests/skills/test_issue_estimate_claim_wiring.py:520-531`). The fixture route is `- spec-route: design — it states an acceptance criterion` (`:296`); this run is phase 3 and writes `complex` (`:490-494`). Replace lines 520 to 528 with:

```python
    # FR-26, FR-46: outside the block only the two headline lines and the raised route changed
    raised = (
        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
        " every Complex issue goes to brainstorm (the worker wrote: design — it states"
        " an acceptance criterion)"
    )
    expected = (
        outside_before.replace(
            _line(before, "Effort estimate"), "- Effort estimate: 6 hours"
        )
        .replace(_line(before, "Complexity"), "- Complexity: complex")
        .replace(_line(before, "spec-route"), raised)
    )
    assert outside_after == expected
    assert _others(c.d) == others
    # FR-15, FR-16: the headline lines, once each; Type untouched, the route raised in place
    assert _line(after, "Type") == _line(before, "Type")
    assert _line(after, "spec-route") == raised
```

`_line` already asserts exactly one match, so the count check comes free. Lines 529 to 548 (headline and record) stay: the record holds no route field (`_headline_lines`, `LK:1586`).

## The raise, exactly

### (a) The regex

One module-level constant in `LK`, beside `_COMPLEXITY_LINE` (`LK:706`) and in the style of `_TYPE_LINE` (`LK:707`):

```python
_ROUTE_LINE = re.compile(
    r"^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t]*$",
    re.MULTILINE,
)
```

- The line count uses `len(_ROUTE_LINE.findall(text))`, the same count rule as `_set_line` (`LK:1317`); `- spec-routeX:` never matches because the colon must follow `spec-route` directly.
- `word` is the first token (letters, digits, underscores, inner hyphens without spaces); the test is `word == "brainstorm"` on the whole token, so `designer` and `brainstormer` never pass as a route word.
- Run on sample values (in memory): `design — it states ...` and `design - a reason` (fixture `tests/skills/test_issue_estimate_apply.py:92`) give `design`; `designer — x` gives `designer`; `brainstorm — r`, `brainstorm - r`, `brainstorm—r` give `brainstorm`; `brainstorm-ish - r` gives `brainstorm-ish`; `Brainstorm — r` gives `Brainstorm`; `— no word` and an empty value give no word.
- Case-sensitive on purpose: `brief.py:25` (`ROUTES = ("design", "brainstorm")`) and `:174-175` refuse any other spelling, so raising `Brainstorm` writes the one spelling every reader accepts.

### (b) The raised line: B's form, with A's verb

```text
- spec-route: brainstorm — raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: <value>)
```

`<value>` is the `value` group: the worker's whole old text after `- spec-route:`, spaces and tabs at both ends removed, copied verbatim; an empty value gives `(the worker wrote: )`. B's tail wins over A's `the accuracy worker wrote design: <reason>`: A's form must split the value into word and reason, which depends on the separator (em dash, hyphen, or none in `brainstorm—r`) and is undefined for `— no word` or an empty value; copying the whole value needs no parsing. One word comes from A: "raised" instead of "set", since the script only raises.

A second `apply` sees `brainstorm` as the first word and leaves the line byte-equal, so the worker text is never nested; B's T-06 (two phase 3 runs, equal bytes, one `(the worker wrote:`) pins it. `_set_line` replaces through a lambda (`LK:1319`), so a backslash in the reason is copied literally.

### (c) When it fires

`W` is the Complexity word this `apply` call wrote (`headline["complexity"]`, non-null only when the line was actually written, `LK:1496-1500`).

| Case | Phase | `W` | Route lines | First word | Result |
|---|---|---|---|---|---|
| 1 | 2 or 3 | `complex` | one | `design` | raised |
| 2 | 2 or 3 | `complex` | one | anything other than `brainstorm` (`designer`, `Brainstorm`, `brainstorm-ish`) or no word | raised |
| 3 | 2 or 3 | `complex` | one | `brainstorm` | byte-equal |
| 4 | 2 or 3 | `complex` | none | n/a | byte-equal, no line inserted |
| 5 | 2 or 3 | `complex` | two or more | n/a | byte-equal (residual R-dup) |
| 6 | 2 or 3 | `simple` or `medium` | any | any | byte-equal (never lowered) |
| 7 | 2 or 3 | none: null word, band null with not-complex, or no `- Complexity:` line | any | any | byte-equal |
| 8 | 1 | none (`_headline` returns at `LK:1474-1475`) | any | any | byte-equal |
| 9 | any | estimate job failed or breakdown unusable (`LK:1544-1548`) | any | any | byte-equal (rule f) |
| 10 | any | summary refused for two `Complexity:` or two `Effort estimate:` lines (`LK:1536-1538`) | any | any | byte-equal, nothing written |
| 11 | any | summary unreadable (`LK:1528-1535`) | n/a | n/a | nothing written |

It fires in cases 1 and 2 only. Named residuals: R-dup (case 5) and A's Q-2 (worker `complex` plus `design` with a failed job, case 9).

### (d) Where it is called from

A's placement, confirmed: a pure function `_raise_route(text: str, written: str | None) -> str`, called in `_apply` on the line right after `text, headline = _headline(phase, text, total, word, state)` (`LK:1552`):

```python
    text = _raise_route(text, headline["complexity"])
```

`headline["complexity"]` carries the written word, so the raise fires only on the event that makes the route stale, with no second parse and no flag; `_headline` and its outside caller stay untouched. Body: return `text` unless `written == "complex"`; unless `_ROUTE_LINE` has exactly one hit; or if that hit's `word` is `brainstorm`; else return `_set_line(text, _ROUTE_LINE, raised)[0]`. No output key; `RESULT_KEYS`, the `headline` dict and the record are unchanged. The existing `_finish` (`LK:1568-1583`) writes the raised text with the block in one scratch-and-replace write.

## Updated assessment

The merged spec is A's skeleton carrying B's rule, line and block finder, C's explicit-null copy and consumer test, and A's inventory. B gives up the CI header-match test and the `.dev/issues/` carrier. B keeps one writer per fact, no output key, no new refusal, rule f unchanged, no figures in the hashed `SK/refs/estimate.md`, the source commit, and an exact regeneration command with a stricter acceptance check. The only open disagreement with C (X-002, duplicate lines) concerns worker breaches, not the staleness item 2 names; both are named residuals.

## New evidence

1. **The regeneration command reproduces the shipped table byte for byte today.** Read-only, in memory (no file written): `estimate_table.build(".dev/estimation/dataset/941292874988", "bc5a7a435d86c50389796119ee8adba282dd540e", adopted_arm="class-median")`, serialized with `build_dataset.dumps(..., order=("header", "families")) + "\n"` exactly as `ET:141` does, equals the bytes of `SK/data/estimate-table.json`. So A-001 holds for the state before any edit: policy, registry and snapshot `table.json` all still match. After the edits, the only header bytes that may change are `definitions_sha256` and the three policy values.
2. **Compare serialized output, never the in-memory dict.** In the same run, `build(...)["families"] == shipped["families"]` was `False` while the serialized bytes were equal: the dict holds number types that `dumps` normalizes. An acceptance check written in Python against `build()` would report a false difference; the check must compare the written JSON (with `jq`, below).
3. **The idempotence test does not cover the raise** (Inventory check, last paragraph).
4. **The block finder has a twin.** The lookup script keeps its own copy of the hash rule (it cannot import the package); `tests/skills/test_issue_estimate_apply.py:585-590` asserts both copies give the same hash on good texts and both refuse bad ones. B's finder split stays inside `ET`, and that cross-check, plus `tests/estimate/test_estimate_table.py:182` and `:196`, pins that the split leaves `definitions_hash` byte-equal.
5. **The readers accept only two exact spellings** (`brief.py:25`, `:174-175`), which decides truth-table case 2.
6. **`SK/refs/claim.md:61` is pinned by `tests/issue_pipeline/test_brief.py:108` and `:111`**, so A's row 9 STAY is enforced by tests.

## Final positions

**C-009, regeneration.** After the last edit to `SK/refs/estimate.md`, from the repository root:

```bash
uv run superclaude estimate build-table --snapshot .dev/estimation/dataset/941292874988 --source-commit bc5a7a435d86c50389796119ee8adba282dd540e --adopted-arm class-median
```

Acceptance, pasted into the pull request (it compares with the previous commit, so it is not a CI test):

```bash
T=src/superclaude/skills/sc-issue-protocol/data/estimate-table.json
F='del(.header.definitions_sha256, .header.policies.primary_idle_s, .header.policies.clock_end, .header.policies.range_quantiles)'
diff <(jq -S "$F" "$T") <(git show HEAD:"$T" | jq -S "$F")   # prints nothing
jq -c .header.policies "$T"   # shows 900, "merge", ["p25","p75"], the block's values at build time
```

Stricter than B's Round 1 `families`-only diff: every other header field must match too. **If the build refuses** (`ET:89-107`, `:142-144`): stop; never hand-edit the JSON, never rebuild the snapshot or rerun `estimate table`/`estimate rebuild` (item 6 stays refused), never commit `SK/refs/estimate.md` edits without a matching table (every claim would fall back, `LK:973-976`). Report the exact refusal text to the coordinator as a blocker; the likeliest cause is an input changed on `integration` since evidence 1.

**C-012, carrier of the issue 721 comment.** A's carrier: the text goes into the pull request description under the fixed heading `## Comment for issue 721 (posted by the coordinator)`, so it survives merge; B's text content (section "Item 1 text" of B) is the body. The coordinator posts it with `gh issue comment 721 --repo IronbellyOrg/IronClaude --body-file <file>`. No `.dev/issues/` file is needed.

| Point | My final position | Concession |
|---|---|---|
| X-001 | Keep the three header keys and `schema_version` "1"; fill `primary_idle_s`, `clock_end`, `range_quantiles` from the constants block at build time (900, `merge`, `["p25","p75"]` today), `null` copied as `null`; docstring and ownership text say "owner values at build time; claims read the live block". Drop B's CI header-match test; keep the fixture build test (300 and `close`, hash unchanged) and the one-time `jq` acceptance line | Yes (header-match test dropped) |
| C-008 | One private block finder in `ET` used by `definitions_hash` and `build`; `build` refuses, before writing, a missing or duplicated block, unparseable JSON, a missing `estimate_constants` object or a missing one of the three keys (`EstimateTableError`); no membership validator. `run` writes only after `build` returns (`ET:140-147`), so no partial output exists by construction | Partial (C's no-partial-output rule and exact refusal list adopted) |
| C-013 | A's one-line invariant `(record["overhead"] is None) == record["thin"]` in the shipped-table test, plus one hermetic thin-class case (B's case A); B's case B (invalid breakdown) dropped, since that path returns before any lookup (`LK:1544-1548`) | Yes |
| C-009 | Command and acceptance above; refusal means stop and report, never hand-edit | No (strengthened) |
| C-012 | Pull request description under a fixed heading; coordinator posts with `--repo IronbellyOrg/IronClaude` | Yes |
| C-001 | A's `_raise_route(text, written)` after `_headline` at `LK:1552` | Yes (Round 1) |
| C-002 / X-003 | Truth table above: raise any non-`brainstorm` first word, or no word, when this call wrote `complex`; none or two lines byte-equal; no insertion, no refusal | No |
| C-004 | `brainstorm — raised by the estimate: ... (the worker wrote: <value>)`, value verbatim | Partial (A's verb) |
| C-005 | No `spec_route` output key | n/a (A conceded) |
| X-002 / C-003 | No route repair on a failed job; rule f stays; A's Q-2 named residual | No |
| X-004 | No template change; `launch-prompt.md:59` wording is a follow-up | No |
| X-005 / X-006 | No figures in `SK/refs/estimate.md`; keep `source_commit` bc5a7a4 | No |
| A-002 | A's CHANGE list verified complete; extra hits all STAY | n/a |
| S-001 | A's identifiers (FR-NNN, T-NN, R-N, Q-N) for the merged spec | Yes |
| S-002 | A's grouping of decisions by item | Yes |
| S-005 | B's categorized files list (source, evidence, tests, not staged, not touched) with repository-relative paths, plus A's FR and test IDs on each file | Partial |
