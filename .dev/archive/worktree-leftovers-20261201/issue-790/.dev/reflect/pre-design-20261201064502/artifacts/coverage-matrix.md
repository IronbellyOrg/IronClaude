# Coverage matrix (UC-1)

| Row | Label | Source | Method | Ratio | Tasks | Spec line |
|---|---|---|---|---|---|---|
| INF-001 | D1 | inferred | containment | 0.8 | Task 3 | source.md:15 |
| INF-002 | D2 | inferred | containment | 0.625 | Task 1 | source.md:16 |
| INF-003 | D3 | inferred | containment | 0.75 | Task 11 | source.md:17 |
| INF-004 | D4 | inferred | containment | 1.0 | Task 6 | source.md:18 |
| INF-005 | D5 | inferred | none | 0.556 | - | source.md:19 |
| INF-006 | D6 | inferred | containment | 0.6 | Task 10 | source.md:20 |
| INF-007 | C-1 | inferred | none | 0.583 | - | source.md:32 |
| INF-008 | C-2 | inferred | none | 0.478 | - | source.md:33 |
| INF-009 | C-3 | inferred | none | 0.5 | - | source.md:34 |
| INF-010 | C-4 | inferred | none | 0.455 | - | source.md:35 |
| INF-011 | E1 | inferred | containment | 1.0 | Task 2 | source.md:153 |
| INF-012 | E2 | inferred | containment | 1.0 | Task 3 | source.md:154 |
| INF-013 | E3 | inferred | containment | 1.0 | Task 7 | source.md:155 |
| INF-014 | E4 | inferred | containment | 0.833 | Task 8 | source.md:156 |
| INF-015 | E5 | inferred | containment | 1.0 | Task 9 | source.md:157 |
| INF-016 | E6 | inferred | containment | 1.0 | Task 1 | source.md:158 |
| INF-017 | E7 | inferred | containment | 0.8 | Task 5 | source.md:159 |
| INF-018 | E8 | inferred | containment | 0.92 | Task 4 | source.md:160 |
| INF-019 | E9 | inferred | containment | 0.889 | Task 7 | source.md:161 |
| INF-020 | E10 | inferred | containment | 0.75 | Task 6 | source.md:162 |
| INF-021 | E11 | inferred | containment | 0.8 | Task 6 | source.md:163 |
| INF-022 | E12 | inferred | containment | 1.0 | Task 10 | source.md:164 |
| INF-023 | T1 | inferred | containment | 0.636 | Task 6 | source.md:176 |
| INF-024 | T2 | inferred | none | 0.571 | - | source.md:177 |
| INF-025 | T3 | inferred | containment | 0.833 | Task 1 | source.md:178 |
| INF-026 | T4 | inferred | containment | 1.0 | Task 3 | source.md:179 |
| INF-027 | T5 | inferred | containment | 1.0 | Task 3 | source.md:180 |
| INF-028 | T6 | inferred | containment | 0.8 | Task 2 | source.md:181 |
| INF-029 | T7 | inferred | none | 0.333 | - | source.md:182 |
| INF-030 | T8 | inferred | containment | 1.0 | Task 7 | source.md:183 |
| INF-031 | T9 | inferred | none | 0.5 | - | source.md:184 |
| INF-032 | T10 | inferred | containment | 0.765 | Task 6 | source.md:185 |
| INF-033 | T11 | inferred | containment | 1.0 | Task 8 | source.md:186 |
| INF-034 | T12 | inferred | none | 0.143 | - | source.md:187 |
| INF-035 | T13 | inferred | containment | 0.714 | Task 1 | source.md:188 |
| INF-036 | T14 | inferred | containment | 0.692 | Task 9 | source.md:189 |
| INF-037 | T15 | inferred | containment | 0.7 | Task 3 | source.md:190 |
| INF-038 | T16 | inferred | containment | 0.8 | Task 7 | source.md:191 |
| INF-039 | T17 | inferred | containment | 0.75 | Task 1 | source.md:192 |
| INF-040 | T18 | inferred | containment | 1.0 | Task 1 | source.md:193 |
| INF-041 | B1 | inferred | containment | 1.0 | Task 1 | source.md:207 |
| INF-042 | B2 | inferred | containment | 0.667 | Task 1 | source.md:208 |
| INF-043 | B3 | inferred | none | 0.429 | - | source.md:209 |
| INF-044 | B4 | inferred | none | 0.5 | - | source.md:210 |
| INF-045 | B5 | inferred | none | 0.417 | - | source.md:211 |
| INF-046 | B6 | inferred | containment | 0.909 | Task 10 | source.md:212 |
| INF-047 | B7 | inferred | containment | 0.667 | Task 1 | source.md:213 |
| INF-048 | B8 | inferred | containment | 0.76 | Task 11 | source.md:214 |

## Inferred requirements (Pass 2)

| Row | Label | Verbatim quote | Citation | Match |
|---|---|---|---|---|
| INF-001 | D1 | `Secrets:` line in the `common` block; `submit` block rewritten to six steps (gate, Fixes/Refs, commit, push with no force, pr-submit) | source.md:15 | Task 3 |
| INF-002 | D2 | `Secrets:` line in the contract's brief template, equal to D1 | source.md:16 | Task 1 |
| INF-003 | D3 | One skill sentence: no script checks the Fixes/Refs choice | source.md:17 | Task 11 |
| INF-004 | D4 | Round block, `render_prompt` round arguments, `--round` and `--prior-pr` flags | source.md:18 | Task 6 |
| INF-005 | D5 | Golden tests (new file) and edits to three existing test files | source.md:19 | none |
| INF-006 | D6 | Sync of the `.claude/` copies (never staged) | source.md:20 | Task 10 |
| INF-007 | C-1 | Plan A makes it 14 entries. The new name goes in the list at the file position of the block, between `full` and `submit`. Renaming the test is optional; grep for the old name first (UNVERIFIED that nothing else cites it). | source.md:32 | none |
| INF-008 | C-2 | The new file uses that loader pattern (a 12-line copy) and calls `render_prompt` directly, with `main` only for flag refusals. Whether `tests/skills/` is importable as a package is UNVERIFIED, so no cross-file import is designed. | source.md:33 | none |
| INF-009 | C-3 | T14 goes into `test_issue_orca_worktree.py` right after that test. Verified, no longer UNVERIFIED. | source.md:34 | none |
| INF-010 | C-4 | New tests carry `c9` and the words "handback round" in their names so a reader does not mix the two. | source.md:35 | none |
| INF-011 | E1 | `Secrets:` line in `common` | source.md:153 | Task 2 |
| INF-012 | E2 | `submit` block as six steps | source.md:154 | Task 3 |
| INF-013 | E3 | A: `round` block between `full` and `submit`; header comment | source.md:155 | Task 7 |
| INF-014 | E4 | A: `render_prompt` arguments, `wanted`, per-block replacement, docstring | source.md:156 | Task 8 |
| INF-015 | E5 | A: `--round`, `--prior-pr` on `prompt` | source.md:157 | Task 9 |
| INF-016 | E6 | `Secrets:` line in the section 5 template | source.md:158 | Task 1 |
| INF-017 | E7 | one sentence in the Wave 8 paragraph | source.md:159 | Task 5 |
| INF-018 | E8 | replace the two classification keys: the commit line (`:3473-3480`) becomes step 4 and the push line (`:3489-3496`) becomes step 5 with the force-push clause; keep the step 1 key (`:3465-3472`) and the worktree line key (`:3481-3488`) | source.md:160 | Task 4 |
| INF-019 | E9 | A: add `"round"` to `LAUNCH_BLOCKS` between `"full"` and `"submit"`; optional rename of the test | source.md:161 | Task 7 |
| INF-020 | E10 | T1 to T13, T15 to T18 | source.md:162 | Task 6 |
| INF-021 | E11 | A: T14 after the kept-prompt test | source.md:163 | Task 6 |
| INF-022 | E12 | `make sync-dev`, `make verify-sync`, `make lint`, and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` with every hit justified | source.md:164 | Task 10 |
| INF-023 | T1 | anchors appear once, in the order in spec 8 T1 (Plan A includes the round anchor) | source.md:176 | Task 6 |
| INF-024 | T2 | spec 5.2a text after substitution, byte for byte; nine words present; between the gate step and the commit step | source.md:177 | none |
| INF-025 | T3 | no "Name issue" and no `Fixes Acme` without `--submit` | source.md:178 | Task 1 |
| INF-026 | T4 | step 2 text, before the commit, no `--fix`, `gh api`, `gh issue` | source.md:179 | Task 3 |
| INF-027 | T5 | step 5 clause | source.md:180 | Task 3 |
| INF-028 | T6 | every level and stage: exactly one line starting `Secrets:`, equal to the contract's line | source.md:181 | Task 2 |
| INF-029 | T7 | `outcome`, `artifacts`, `pull_request` only | source.md:182 | none |
| INF-030 | T8 | no `--round` and `--round 1` are byte-identical, no `<ROUND>` or `<PRS>` | source.md:183 | Task 7 |
| INF-031 | T9 | round, `#15`, `.dev/issues/302/remaining.md`, override sentence once | source.md:184 | none |
| INF-032 | T10 | round 0, negative, bool-like, shell fragment, float text, round 2 without a prior, round 1 with a prior, repeated prior, prior 0: exit 2 or `failed`, no file | source.md:185 | Task 6 |
| INF-033 | T11 | `#21, #15` | source.md:186 | Task 8 |
| INF-034 | T12 | seeded inputs; template characters, digits, repo characters, `#`, `,`, space only | source.md:187 | none |
| INF-035 | T13 | `PR_TOKENS` absent from a round-2 render without `--submit` | source.md:188 | Task 1 |
| INF-036 | T14 | live record plus existing round-1 file: a new `--out` writes; the same `--out` returns `kept` | source.md:189 | Task 9 |
| INF-037 | T15 | step 1 byte-identical in every submit render; override only at round 2 or more | source.md:190 | Task 3 |
| INF-038 | T16 | `<ROUND>` and `<PRS>` only inside `block:round`; `--level worktree --round 2` still holds the literal `Plan boundary: after step <K>` | source.md:191 | Task 7 |
| INF-039 | T17 | the E7 sentence is in the skill file | source.md:192 | Task 1 |
| INF-040 | T18 | `brief.build(452, "plan")` holds no `Secrets:` | source.md:193 | Task 1 |
| INF-041 | B1 | Baseline: run `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_closeout_protocol.py`; record the result | source.md:207 | Task 1 |
| INF-042 | B2 | Write T2 to T7, T17, T18 first and see them fail for the right reason (sentence absent) | source.md:208 | Task 1 |
| INF-043 | B3 | E1, E2, E6, E7: the three sentences, the six-step `submit` block, the contract line, the skill sentence | source.md:209 | none |
| INF-044 | B4 | E8: the two classification keys | source.md:210 | none |
| INF-045 | B5 | Plan A only: E3, E4, E5, E9, E11 and T8 to T16 (tests first, then renderer and flags) | source.md:211 | none |
| INF-046 | B6 | E12: `make sync-dev`, `make verify-sync`, `make lint`, the `src/superclaude` grep with each hit justified | source.md:212 | Task 10 |
| INF-047 | B7 | Full run of the five test files in B1 | source.md:213 | Task 1 |
| INF-048 | B8 | The pull request body: closes nothing it does not finish (`Refs #790` unless the owner rules every criterion met), states the limits of section 9 and the release note that already-launched agents keep their old prompt | source.md:214 | Task 11 |
