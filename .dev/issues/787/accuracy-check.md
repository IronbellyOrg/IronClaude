## Accuracy check for #787

**Verdict:** out_of_date

Checked against `origin/integration` at `d069282115aff1fa55c341a5182660a022f1fc75`, after fetching origin, and the pull requests merged since the issue was opened (188 after creation; list truncated: no). The date-based lookup returned 194 entries, including six earlier on the creation date, before 2026-11-24T20:50:42Z. Relevant PR files and source history were checked separately. The older Coordinator checkout was not used as the current implementation.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | “One table of allowed Orca verbs in the coordinator `SKILL.md`, and one test that scans the skill folder” / “nothing in C6 is built” | still true: acceptance criterion remains unmet | At checked commit, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` has file, wave and error tables, but no allowed-Orca-verb table. `tests/skills/test_coordinator_protocol.py` checks layout, codes and text rules, not Orca command membership. |
| 2 | “#782 ... and #785 ... must land first” / “Neither the skill (`sc-coordinator-protocol`) ... exists on `integration` yet” | changed: both prerequisites landed | #1123 merged the guide loader/entry command; #1124 merged the skill skeleton. Both issues are CLOSED. The skill, refs, loader and protocol tests exist at checked commit. |
| 3 | “the skill has only a couple of steps today” | changed in layout, not a reason to reverse the scope ruling | Current skill has ten waves, 0–9, with only wave bodies 0 and 9 built; others remain scaffolding. PRs #1124/#1139. Keep the explicit whole-skill scope, not per-step lists. |
| 4 | “same skill-text parser as the stop-code two-way test from #783 (now merged into #782)” | still true as the integration point | Current `tests/skills/test_coordinator_protocol.py` has `_skill_md`, `_section`, `_files` and `check_codes`. The latter scans SKILL.md plus other skill files and compares discovered codes with the error table. These helpers read text; they are not a shell parser. |
| 5 | “The `refuse(argv)` list and its check ... belongs to #801 ... or an owner decision” / “not built anywhere yet” | still true for the coordinator function; related issue now closed | No coordinator `refuse(argv)` implementation or `tests/coordinator/test_refuse_argv.py` found. #801 is CLOSED; #1134 changed the worker contract and tests for escalation, not this function. C6 must not wait for a dropped requirement. |
| 6 | “the only `_refuse` there is a state-transition error in ... `record.py`” | still true for that exact symbol | Current `src/superclaude/cli/issue_watch/record.py` defines `_refuse(n, state, trigger) -> TransitionError`; other longer refusal-related names are unrelated. |
| 7 | “Existing verb lists ... launch-level-guard.sh ... observe/adapter.py ... sweep/probes.py” | still true, with shifted line numbers and distinct purposes | Current guard classifies Orca commands; observer `FORBIDDEN_PREFIXES` includes run-use/run-create/send/ask; sweep `ALLOWED_ORCA` allows reads. None scans coordinator skill text. |
| 8 | “Which binary name the scan matches is not settled: `orca` ... `orca-ide` ...” | still true as a scope detail | Current skill names `orca orchestration worker-start`; `scripts/load-guide.sh` invokes `orca skills get orchestration` inside `timeout`. Sweep still sets `ORCA_BINARY_DEFAULT = "orca-ide"`. Markdown-only or orchestration-only extraction would miss the loader. |
| 9 | “Rules already shipped ... PR 1012 ... PR 1065 ... PR 1100 ... call Orca verbs” | still true as background outside the scan folder | Their file lists show changes in the worker contract, routing/worktrees documents and tests. #1165 additionally updated coordinator skill/refs/tests for standing orders. These inform the table, not a repository-wide scope expansion. |
| 10 | “SPEC.md:498 (S14) ‘skill-text scan’” / “S06-F16 ... about 30 Orca verb forms ... `TRO:971-980` ... could not be resolved” | still true as historical evidence, not a current inventory | Current SPEC S14 retains “skill-text scan”; section-06.md retains S06-F16 and the historical count/reference. Count not independently reproduced; unresolved TRO source not treated as verified evidence. |
| 11 | “Current plan ... SPEC.md ... DECISIONS.md ... debates ... FOLLOW-UPS.md” / “R38 supersedes the spec row” | still true as provenance, not an issue-specific tasklist | Shared design files exist on integration. R38 in `requirements.md` supersedes section 7 and HYBRID rows; FR-26 still describes the old proposal. The newer issue ruling drops that half. |
| 12 | Comment: “round 2 findings ... `.dev/issuecleanup/b/2/787/findings.md` ... part of PR 860” | still true as archived review; implementation status stale | File is readable on integration and #860 merged. Its missing-skill statement is superseded by #1123/#1124; its unresolved C6 refusal choice is superseded by the option-C ruling. The cited local 2026-12-03 review likewise predates those merges. |
| 13 | “Pull request 697 (closed unmerged ... replaced ... by PR 701)” | still true as history | GitHub reports #697 CLOSED without merge and #701 MERGED. Neither supplies C6's table or test. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1123 | Load Orca's orchestration guide at startup, fail closed (#785) | coordinator command, skill, loader and guide/startup tests | Removes missing-skill blocker; adds the guide command to cover. |
| #1124 | Add the coordinator skeleton and command (#782) | coordinator SKILL.md, refs/templates; protocol tests at checked integration commit | Supplies tables and reusable scanning helpers. |
| #1139 | Print the return contract block last (#784) | coordinator skill/return-contract ref and protocol tests, verified through source history | Builds wave 9, not C6. |
| #1165 | Write owner's standing orders into the worker contract | worker contract; coordinator skill and approval/chain/PR/merge/closeout refs; protocol tests | Latest policy context, no C6 enforcement. |
| #1134 | Add WC-21 escalation checks (#801) | worker contract and tests | Closes escalation work, not the dropped refusal proposal. |
| #1012, #1065, #1100 | Post-merge finish; peer-first questions; project-only coordination | worker contract, routing/worktrees documents and tests | Policy vocabulary, not a coordinator-folder verb scan. |
| #860 | Round 2 alignment review for issues 782–823 | `.dev/issuecleanup/b/2/787/findings.md`, verified on integration | Review provenance; old skill status obsolete. |

The owner-selected scope remains one whole-skill table plus a static test with the short contextual deny list. Per-step lists, building `refuse(argv)`, changing the runtime guard and implementing later waves remain excluded. Worker identity and an owner's line require explicit static-text fixtures; passing the scan does not prove runtime authorization. Full historical PR file inventories and the unresolved TRO source were not independently reconstructed.

<!-- sc:issue:accuracy-check -->
