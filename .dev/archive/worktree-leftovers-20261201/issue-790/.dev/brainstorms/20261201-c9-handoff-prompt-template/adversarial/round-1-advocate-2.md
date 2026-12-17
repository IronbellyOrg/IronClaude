# Round 1, advocate 2 (Variant 2, sonnet:refactorer)

Paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-790`. V1, V2, V3 = variant files in `.dev/brainstorms/20261201-c9-handoff-prompt-template/adversarial/`. `findings.md` = `.dev/issuecleanup/b/3/790/findings.md`.

## Position summary

C9 should ship the smallest change that closes the one real hole (a `--submit` agent can write `Fixes` on a partial PR, `launch-prompt.md:36-42`): two fixed paragraphs in `launch-prompt.md`, one new test file, no flag, no new code path. Everything that needs a consumer that does not exist yet (round renderer, gate field, brief-head edits, audit) is deferred with a stated owner; V2 concedes it must fix its placement of the Fixes/Refs paragraph, cite the existing closeout test, and add a fallback for the gate sentence.

## Steelman

### Steelman of V1 (architect)

Strongest case: C9 should leave seams so #799, #792 and #733 never edit C9 text again. V1 is the only variant that meets the seed's round-2 golden test (seed line 40; X-002), because it ships a validated renderer (`render_prompt(round_no, prior_prs)`, section 6) with fail-closed refusal (`ValueError`, which `cmd_prompt` already reports as `failed`, `orca_worktree.py:912-913`) and `launch` gets no `--round`, so no production path renders round 2. It is also the only variant that meets the seed's gate-and-report line (seed line 41; X-001) with a fail-closed step that forbids running the issue's own `Regression gate:` line (U-005, SEC-16). Its `--scope partial` flag can only force `Refs`, which keeps "no script tells a worker to write Fixes" true (U-003). It verified the existing launch-prompt tests (`test_issue_orca_worktree.py:1143-1248`, X-008) and cited the existing closeout test (X-007). Its audit design (closeout wave 2(a), `closed_by_fixes`, with the token-set tests that must change, U-002) is the most concrete. What it gets right: the seed's success criteria are the owner's stated bar, and V1 misses the fewest of them.

### Steelman of V3 (QA)

Strongest case: a prompt sentence is a request, not an enforcement, so the spec should state what tests can and cannot prove (U-011) and add no capability. V3 refuses to print a round cap ("cap enforcement belongs to the loop's approved policy", section 6; X-003), which is consistent with `HANDBACK_MAX` 3 being "not measured" (seed line 33). It has the widest hostile-input list for the future round block (U-012), the broadest closing-keyword set (`Fixes`, `Closes`, `Resolves`, U-015), a "not run is never a pass" gate rule (U-014), and the only place it places the Fixes/Refs policy before the PR command ("immediately before the PR submission instruction", X-010). It documents the supervised dispatch route as a Python API with an honest "integration gap" label rather than claiming reachability (section 5; C-021). It also chose a home for the audit (closeout) with acceptance bullets (U-013). What it gets right: nothing it ships claims more than it proves.

## Strengths claimed

1. **Smallest reversible diff (U-007, C-019).** V2 section 4 inserts two paragraphs into one file (`common` after `launch-prompt.md:20`; `submit` after step 4, `:42`) and adds one new test file. V1 adds three flags (`--scope`, `--round`, `--prior-pr`), three blocks and a constant (C-019); V3 edits three files. Fewer touched surfaces means a one-commit revert.
2. **No edit to a pinned golden for a path with no caller (C-009, X-005, A-009).** `brief.build` has no production caller (`codebase-context.md:14`, seed line 57). V1 edits the HEAD golden (`test_brief.py:21-30`, exact compare at `:60`) and the five-line pin (`:262-268`); V3 adds lines to the brief head yet says existing tests "continue to pass unchanged" (X-005). V2 T10 asserts the brief is unchanged, so no golden moves and no rule is added where no worker reads it.
3. **Respects the three-line result contract (X-004).** V2 section 4 drops "report it in your result" on purpose because `launch-prompt.md:69` fixes `result.md` at three lines, and T11 guards that. V3 tells agents to "report only that sensitive material was found" with no channel to report it (X-004).
4. **Does not put an unmeasured cap into a prompt.** V2 defers the round block with a draft, so no `ROUND_MAX = 4` constant is pinned (V1 T14) before the cap is measured (seed line 33). (Concession below: V2's own draft still says "at most 4".)
5. **Gate deferral is internally consistent (X-006).** Level-none rows stop before `/sc:implement` (`worker-brief.txt:7`; findings.md:14), so a brief-head gate sentence can never fire (V3 section 4 vs its own "do not infer a research/spec/plan task authorizes test execution"). V1 also defers that half.
6. **Audit-home table includes the only pre-merge option (U-008, X-016).** V2 section 7 notes closeout acts after GitHub has already closed the issue and today reads PR bodies as data only (`SKILL.md:24`); a check at `/sc:pr-submit` is the only point that can prevent a wrong close. V3 picks closeout without answering that.
7. **Names the unknowns that could defeat the rule (U-009, A-004).** V2's last paragraph lists whether `/sc:pr-submit` rewrites `--body`; I grepped `src/superclaude/skills/sc-pr-submit-protocol` for `Fixes|Refs` and found no match, so no rule there rewrites or adds a closing keyword, but passthrough is still unread.
8. **Debt is named, not hidden (U-010).** `brief.build` wire-or-delete (R6) and the pinned five-slot order (T7) replace the nine-section pin with something the code already produces (`orca_worktree.py:882-884`).
9. **Default-when-unsure is stated and tested.** "When in doubt, write `Refs`" (section 4B), pinned by T2; round 1 and no-`--submit` runs render no Fixes/Refs text (T4), so the empty case adds nothing.

## Weaknesses identified in others

1. **V1 ships dead surface (S-002, C-012, C-019, X-002).** `--round`, `--prior-pr`, the `round` block, `ROUND_MAX`, T9 to T15 have no caller until #799, and #799 needs OD-2 re-approval (findings.md:13). V1's own risk table concedes `--scope partial` "is dead until R5" with default "Nobody" (R5, risk row last). Two dead flags are debt created on day one.
2. **V1 pins an unmeasured cap (C-013, X-003).** `at most 4` and `ROUND_MAX = 4` equal by T14, but findings.md:13 says the cap is "not measured". V1 turns a guess into a test.
3. **V1 contradicts its own closed-slot claim (X-009).** Section 5 says only `<N>`, `<R>` slots; section 6 adds `<K>` and `<PRS>`.
4. **V1 edits goldens for the brief (C-009).** T16 and T17 change `test_brief.py` for a head no production path renders (A-009), so the diff grows with no behaviour delivered. V1 also overstates coverage: `test_pr4` renders without `--round`, so it never sees the round block (X-013).
5. **V3 edits the brief head and says no existing test changes (X-005, C-001, S-010).** The HEAD golden compare at `test_brief.py:60` must break. V3 lists no edit to it and never states a test file location (S-010).
6. **V3's gate sentence cannot fire in the brief and has no result channel (X-006, C-011).** The result file is three lines; the `worker_done` field is C11 (#792). Its `test_regression_gate_outcome_not_misread` asserts a reporting mapping that does not exist.
7. **V3 pins no order and no sections (C-003, X-015).** Seed line 39 asks for a pinned order; V3 pins only "result last". V2 T7 and V1 T1 pin an order.
8. **V1 and V3 both widen C9 toward the seed-listed "complex, L"** (findings.md:58 sizes the cut as simple, S). V1 cites `findings.md:56` for that, which is the action list, not the size (X-011).
9. **V1 hides a risk it names elsewhere (C-018).** The `closed_by_fixes` audit touches `settle.md:30`, `refs/result.md` and two token-set tests (V1 section 7); V1 still lists it as "C9 changes no closeout code". It is correctly deferred, but then the detail belongs to a new issue, not this spec.
10. **X-001 / X-002 / X-015 as they hit V2.** V2 does not meet seed lines 39 to 41. Defence: A-007 (seed criteria are not an assumption; they need an owner ruling), and V2's sentence with no field to report into is "a promise nothing checks" (section 1).

## Concessions

1. **Citation corrections accepted.** `findings.md:27` is wrong for "C9 keeps its own tests"; I checked and the owner comment on #806 is `findings.md:25` (X-011). `orca_worktree.py:872-873` is the `render_prompt` docstring, not the validator; V1's `:2013` (`type=repo_name`) is the validator (X-012). V2 fact 1 should cite the parser at `:2013`.
2. **Fact 7 and R3 were overstated (X-008).** V1 and V3 verified `test_issue_orca_worktree.py:1143-1248`: `test_pr425` and `test_pr2` pin text that a paragraph appended to `submit` does not break. R3 should drop to Low.
3. **T9 / X-007.** V2 cited no existing closeout test. It should cite `tests/skills/test_closeout_protocol.py:1269-1279` and drop the text-grep pin as the closing evidence; I did not re-open that test, so I rely on V1 and V3 (both cite 1269-1278/79) and the diff analysis.
4. **Placement (X-010).** V2 puts the Fixes/Refs paragraph after the step that runs `/sc:pr-submit ... --body`. The agent reads the command before the rule. Fix: put the sentence inside step 4 or before it, as V3 does.
5. **Cap in the draft round block (X-003).** V2's draft says "at most 4" while its own text says the cap is UNVERIFIED. Drop it, as V3 does.
6. **Weak tests in V2.** T3 asserts text order only ("a render cannot choose"); T7 pins 13 block names so any new block edits the test; T8's "angle-slot set unchanged" is brittle.
7. **Closing keywords (C-007).** V2 covers `Fixes`/`Refs` only. `Closes` and `Resolves` should be named, as V3 does.
8. **X-001 remains a real miss.** V2 does not satisfy seed line 41 for the gate. Fallback offered: a conditional sentence in `launch-prompt.md` `submit` only (not the brief), reporting through the existing `outcome: failed`, which needs no new field. This is still below the seed bar unless the owner rules.
9. **State mechanics V2 leaves thin.** Round 1 vs round 2 is only a design draft; V2 gives no behaviour for a missing remaining list beyond "file by path". V1's "missing file means outcome `blocked`" is better and should be adopted in #799.

## Shared-assumption responses

- A-001: QUALIFY - the `submit` block reaches only a `--level full --submit` agent (`orca_worktree.py:883`; section-04.md:277 says a person types `/sc:pr-submit` under the plan). Add a requirement that the owner records which route writes PR bodies; V2 R1 already says the limit must be stated.
- A-002: QUALIFY - in V2 and V3 the agent has no prior-PR or remaining-items data in round 1, so "fully delivers" is an unverifiable judgment. The mitigation is the default "When in doubt, write `Refs`", which fails toward an open issue (costs one closeout, not a wrong close); require a source-of-truth file only when #799 ships the round block.
- A-003: QUALIFY - SEC-16 holds for the prompt text but the files it names (`issue-summary.md`, `next-steps.md`, `remaining.md`) derive from GitHub text, and "read as data" is an instruction (`launch-prompt.md:14`). That exposure already exists; C9 adds no new file, which V1 does (`remaining.md`).
- A-004: QUALIFY - verify before shipping. My grep of `sc-pr-submit-protocol` for `Fixes|Refs` found no match, so there is no known rewrite, but I did not read the `--body` handling, so passthrough is unproven.
- A-005: REJECT - one `Fixes`/`Refs` line is not the only closing path: commit messages, other body lines, and a person's own `Closes #N` (findings.md:49) also close at merge. V2's sentence must name `Closes` and `Resolves` and say "in the body or any commit message".
- A-007: REJECT - the owner's acceptance of a cut below seed lines 38 to 42 cannot be assumed. It must be a blocking owner gate before any build; V2 section 10 items 1, 2, 4 already ask for it, and the original criteria are never marked passed.
- A-008: ACCEPT - the existing `already_closed` test covers a closed issue read as final and cannot tell a `Fixes`-caused closure from a legitimate one, so it does not test the harm C9 targets. Cite it as a regression pin only; the prevention sentence is the only guard C9 ships.
- A-009: ACCEPT - `brief.build` has no production caller, so a brief-head edit reaches no running worker. That is why V2 leaves the brief and its goldens untouched, and it should not count brief edits as delivered behaviour.
