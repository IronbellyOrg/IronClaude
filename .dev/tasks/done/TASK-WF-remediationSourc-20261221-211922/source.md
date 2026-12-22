# Remediation: Troubleshoot Report (issue 1451, item 1: bound same-path ask matching)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1451/.dev/troubleshoot/bug-sweep-ask-matching-compares-every-20261221201346/REPORT.md

## Summary

`_dedupe_announcements` in src/superclaude/cli/sweep/asks.py visits, for every file ask, every announcement that names the same path, so the cost is F times A for one path. On the unmodified code, 100 file asks and 100 announcements on one path made 10,100 reads of `index`, and 200 and 200 made 40,200 (ratio 3.98). Four calibrated hypothesis cards and an adversarial debate (convergence 100 percent, base score 0.93 against 0.73) agree on one change: replace the pairwise loop with an index keyed by path, exchange (the stretch of the transcript between two person's replies) and normalised block, which returns exactly the same kept asks and `unannounced` flags in linear time. The issue's suggested cap of the latest 20 announcements per path is not used because it changes results in three transcripts: a person's reply separating older answered announcements (the valid marker is crowded out and the file ask is wrongly flagged `unannounced`), an old answered dispatch announcement (an answered question is relayed again), and more than 20 equal open announcements (duplicates stay). Item 2 of the issue (a live run of the ask-format hook) has no repository change and is out of this plan; items 3 and 4 are out of scope and must not be touched.

Impact: `_dedupe_announcements` has one production direct caller (`detect_asks`, asks.py:758), two transitive production symbols (`_tail_from_bytes` in src/superclaude/cli/sweep/probes.py and `_all_asks` in src/superclaude/cli/asks/decision_ingest.py) and ten test symbols in tests/sweep, tests/asks and tests/paid; the plan must run tests/sweep, tests/asks and the sweep related tests of tests/paid as well as the new tests.

## Files

- `src/superclaude/cli/sweep/asks.py`: replace lines 575 to 607 of `_dedupe_announcements` (33 lines) with an index `slots[(path, exchange)][block] = [answered flag, open ask ids]` built once over `asks` and `answered_dispatch`. Keep the `c.kind in ("marker", "dispatch")` filter. A candidate whose uuid is missing from `index` gets no slot entry. The exchange number is `bisect_right(humans, position)`, where `humans` is built at asks.py:574 (import `bisect_right` is already used by `_any_between`). A file ask reads `slots.get((_norm_path(f.source_path or ""), exchange))` once; a file ask whose uuid is missing from `index` has no slot and is kept with `unannounced`. `named` means the slot exists. `removed` is the answered flag of the file ask's own block. The open ids of that block go into `drop` once per key with a consume-once flag (clearing the id list is safe; never delete the slot entry or the answered flag, because a second equal file ask still needs them). `unannounced` is added only when the slot is missing. Keep the return line unchanged. Add a short comment above the exchange computation naming the invariant that every announcement and file ask comes from an assistant record while a person's reply is a user record (asks.py:104, :369, :496 against :85). Update the comment at lines 572 and 573.
- `tests/sweep/test_asks.py`: add the tests listed under Acceptance, after the existing scale test (line 1450). Keep the existing tests unchanged.

## Acceptance

- `uv run pytest tests/sweep -q` passes.
- A bound test counts reads of `index` through a dict subclass that overrides `get` and `__getitem__`: one path, one exchange (no person's reply), 100 and then 200 file asks and announcements with distinct text; the reads at 200 are at most 2.5 times the reads at 100. A positive control runs a naive reference loop through the same helper and asserts its reads at 200 are more than 3 times the reads at 100, so the harness is shown to see a quadratic loop.
- Exactness test T1: 25 earlier exchanges, each with an answered dispatch ask naming the path followed by a person's reply, then in the last exchange a marker with an equal block and a file ask with an equal block; expected result: the marker is dropped, the file ask is kept and is not `unannounced`.
- Exactness test T2: 25 answered dispatch asks naming the path in one exchange (no person's reply), only the oldest equal to the file ask's block; expected result: the file ask is removed and nothing is kept.
- Exactness test T3: 25 equal open dispatch asks in one exchange; expected result: all 25 are dropped and the file ask is kept and not `unannounced`.
- A table of pinned edges, each asserting the full list of kept ask ids in order and the file ask's quality: a candidate separated from the file ask by a person's reply with differing text (file ask `unannounced`, candidate kept); a differing candidate in the same exchange (both kept, not `unannounced`); `./w/a.md` on one side and `w/a.md` on the other; a candidate whose uuid is missing from `index`; a file ask whose uuid is missing from `index` (kept with `unannounced`); one candidate naming two paths with two file asks; two file asks on one path equal to one open candidate (the candidate is dropped once, both file asks kept); a file ask with `source_path` None; an answered and an open equal candidate in one slot; two records sharing a uuid; a candidate and a file ask on the same record.
- A drop-once test counts reads of `ask_id` through a subclass of the frozen dataclass `AskEvidence` that overrides `__getattribute__`, with many equal file asks and many equal open announcements in one slot; it fails on the unmodified loop and passes after the change.
- A differential test keeps the old pair loop as a reference function in the test file (comment: oracle, do not edit, the pair loop before issue 1451) and compares it with `_dedupe_announcements` on 300 seeded random scenes (records of assistant, person's reply and tool result kinds, three path spellings, candidates naming one or two paths, two block variants, some uuids missing from `index`, scenes with more than 20 candidates on one path in one exchange, and scenes where two records share a uuid), comparing the whole returned lists (ids, quality, order); it asserts that the scenes reached a dropped announcement, a removed file ask and an `unannounced` file ask. The same comparison runs through `detect_asks` on records built with the existing helpers.
- A direct test asserts that for every ask the three producers return, `records[index[uuid]]["type"] == "assistant"`.
- The new tests T1, T2, T3 and the differential test pass on the unmodified code (it is the oracle) and fail on a mutant that keeps only the latest 20 announcements of the per-path list; the bound test and the drop-once test fail on the unmodified code.
- The change is limited to the files listed under Files.
- No new lint or type errors introduced.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1451/.dev/troubleshoot/bug-sweep-ask-matching-compares-every-20261221201346/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1451/.dev/troubleshoot/bug-sweep-ask-matching-compares-every-20261221201346/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1451/.dev/troubleshoot/bug-sweep-ask-matching-compares-every-20261221201346/tier1-hypothesis.md
- Merged fix proposal of the adversarial debate: /home/coder/workspaces/worktrees/IronClaude/issue-1451/.dev/troubleshoot/bug-sweep-ask-matching-compares-every-20261221201346/adversarial/merged-output.md
- Prototype that matched the unmodified function on T1, T2, T3 and 300 scenes: /home/coder/workspaces/worktrees/IronClaude/issue-1451/.dev/troubleshoot/bug-sweep-ask-matching-compares-every-20261221201346/prototype_check.py
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1451/.dev/troubleshoot/bug-sweep-ask-matching-compares-every-20261221201346/impact/impact.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261221-205107 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261221-205107/)
- Review report: .dev/reflect/pre-remediationSourc-20261221205613/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
