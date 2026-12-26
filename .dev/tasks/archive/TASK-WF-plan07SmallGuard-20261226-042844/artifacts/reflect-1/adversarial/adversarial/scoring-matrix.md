## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | Variant 1 | 75% | Both Round 2 advocates: one numbered write-up with a fix per finding is easier to act on; Variant 2's plain-words opening is a plus. No finding. |
| C-001 | L3 | Variant 1 | 95% | Blocking (Safety). `init_lite.py:206` resolves the whole target path, `init_lite.py:233` replaces the last entry itself, so a link kept inside `.claude/` can be replaced. Only Variant 1 raised it; conceded by the Variant 2 advocate in both rounds. Repair: the one-link-at-a-time helper of round2-variant-2. |
| C-002 | L3 | Variant 1 | 95% | Blocking (Decision). The first install already sets the `current` link and the complete mark (`install_codegraph.py:351-353`), so the reuse test of plan line 42 passes on a reuse path that does neither. Only Variant 1; conceded by the Variant 2 advocate. |
| C-003 | L2 | Variant 1 | 95% | Blocking (Decision). `tests/cli/test_install_keep.py:432-434` looks only for the header words; no check reads the names under the note, against plan line 110. Only Variant 1; conceded. |
| C-004 | L2 | Variant 1 | 92% | Blocking (Decision). No check asserts that the report file is absent after a refusal (`init_lite.py:354-359` writes the report first today), against `source.md:25`. Variant 1; also the first-pass card (E-1). |
| C-005 | L3 | Variant 1, grade raised | 90% | Blocking (Decision), raised from Medium by both Round 2 advocates: plan line 86 is a stated behaviour and following it deletes the previous version one run early after an interrupted upgrade (`install_codegraph.py:343`, `:375-380`). |
| C-006 | L2 | Variant 1 (grade), Variant 2 (found it too) | 90% | Medium. The by-hand home must be the seeded home of `source.md:69-74`. Variant 2 called it Blocking (Missing), Variant 1 a Note; both Round 2 advocates settle on Medium: no acceptance check of the source rests on the by-hand run. |
| C-007 | L1 | Variant 1 | 97% | A Note: `install_templates.py:100-105`, not 101-106. |
| C-008 | L2 | Variant 2, grade lowered | 88% | Medium. The command prefix sets one temporary HOME for the whole run; `source.md:61` asks for a home under each test's temporary folder. The installers read the home only when no target is given (`install_agents.py:29`, `install_templates.py:47`, `install_core.py:53`) and the tests pass targets, so no real home is touched. Repair: an autouse fixture in the two test files. |
| C-009 | L2 | Variant 2 | 93% | Blocking (Decision). Plan line 52 forbids every read outside `tmp_path`; the kept-file tests run the real installers, which read shipped package files (`install_agents.py:31-39`, `:70-71`). The criterion cannot pass as written. Only Variant 2; conceded by the Variant 1 advocate. |
| X-001 | L2 | Variant 1 | 90% | The grade of the unseeded by-hand home: Medium (see C-006). Neither card's label stands. |
| X-002 | L2 | Variant 2 | 90% | The source's rules for test homes are not delivered to the letter (the per-test home, the seeded by-hand home); Variant 1 counted them as met. Both Round 1 advocates; both items are Medium (C-006, C-008). |
| X-003 | L3 | Variant 1 | 92% | Variant 2's sentence that the scaffold checks, the reuse and the notes "have explicit delivery instructions" does not hold: C-001 to C-005. Conceded by the Variant 2 advocate in Round 1. |
| A-001 | L3 | QUALIFY (both) | 85% | Trusting a recorded folder because its program prints the pinned version is the source's own rule (`source.md:26`); neither side asks for a checksum on reuse. The repair of C-005 covers the interrupted-run case. |
| A-002 | L3 | QUALIFY (both) | 88% | A check that cannot fail (C-002, C-003, C-004) or cannot pass (C-009) blocks only when a required behaviour or an acceptance check rests on it; that holds for all four. |

Dispositions of the extra points (both Round 1 advocates agree on every row; Round 2 confirmed E-1 and E-4): E-1 is the same defect as C-004 and is counted once. E-2 (no checksum when a recorded folder is reused) is no finding: the source's rule is the version check, and folders that are not listed are already trusted the same way (`install_codegraph.py:296-301`). E-3 (the receipt after a reuse) is no separate finding: it is C-002 and C-005. E-4 (the report write can also lead into `.claude/` through a link) is real, Medium, older than this plan and outside it: a follow-up. E-5 (other link shapes) adds nothing beyond C-001; the home `.claude` is outside the source's scope. E-6 (tests that expect exact output) is no finding. E-7 (a dry run is left unchecked) is at most a Note with no change: a dry run writes nothing (`init_lite.py:348-352`). E-8 (a link put in place between the check and the write) is no finding: `source.md:25` asks only for a check before writing.

## Convergence Assessment

- Points resolved: 15 of 15
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (S-001, C-007), L2 (C-003, C-004, C-006, C-008, C-009, X-001, X-002), L3 (C-001, C-002, C-005, X-003, A-001, A-002): all covered, no forced round
- One repair difference after Round 2, settled by the judge: for C-001 the first rebuttal compares the target's folder with `.claude/skills` as a special case; the second rebuttal follows the folder path one link at a time. The judge takes the second: it covers both layouts of the finding with one rule and leaves `_is_protected_context_path` unchanged.
