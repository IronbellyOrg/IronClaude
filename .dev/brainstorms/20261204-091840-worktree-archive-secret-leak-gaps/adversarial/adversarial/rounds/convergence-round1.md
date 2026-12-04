# Convergence tracking after Round 1

Method (orchestrator): a point is *agreed* when at least 2 of 3 advocates name a compatible resolution (a HYBRID counts for each part it names; the first-named part is the lead). Unanimous = all three compatible. Source: the verdict tables in `round1-advocate-A.md`, `-B.md`, `-C.md` (C was written by the retry run; the first C run answered in chat only). A-rows use ACCEPT / REJECT / QUALIFY: agreed when 2 of 3 give the same word.

| Point | Lvl | A says | B says | C says | Agreed | Unanimous | Resolution carried into Round 2 |
|---|---|---|---|---|---|---|---|
| S-001 | L2 | hybrid A-IDs + B-facts | hybrid B-facts + A-marks | hybrid A-IDs + C-controls | yes | yes | requirement IDs + verified-fact list + inline UNVERIFIED + controls |
| S-002 | L2 | B | B | hybrid B + C | yes | yes | separate behaviour-preserving extractions; keep `_git_object_hit` contract |
| S-003 | L2 | hybrid B-order, commit 6 relabelled | hybrid B + C mutate-restore | C (3 slices) | yes | no | B slicing, commit 6 relabelled as a fix; C dissents on slice count |
| S-004 | L2 | hybrid B + A risk | hybrid B + A risk | hybrid C + A caveat | yes | yes | follow-up list with the `--remotes` freshness caveat |
| C-001 | L3 | hybrid B + A comment | hybrid B + A comment | hybrid B + C controls | yes | yes | scan context and removed hunk lines for URL passwords only; doc-host exemption |
| C-002 | L3 | B | B | hybrid B + C | yes | yes | B false-positive policy; no `first_secret` widening |
| C-003 | L3 | B | hybrid B fold (keep link-text) | B | yes | yes | `_scan_stream` direct call in the binary loop |
| C-004 | L3 | hybrid parser + B all-entry + A parity | hybrid B + A parity + C edges | hybrid B all-entry + C malformed | yes | yes | tree parser, every entry name checked, parity test, malformed fixtures |
| C-005 | L3 | hybrid A/B read + B precondition | B | hybrid A order + C controls | yes | yes | `ls-files -z --cached`; order of checks open (minor) |
| C-006 | L3 | A | A | C | yes | yes (A and C describe the same entry) | nested-only entry in `_NESTED_READ_TAILS` |
| C-007 | L3 | A | A | C | yes | no | item 5 FIX; shortcut sentence for item 7 (A) |
| C-008 | L3 | A | B | hybrid B + C | yes | no | B (fold to 1024, accept residual); A dissents (64 KiB overlap) |
| C-009 | L3 | A | A | C | yes | no | A fix (`_c_unquote`); C dissents (accept) |
| C-010 | L3 | hybrid A mocks + C control | hybrid B real-git + C control | C | yes | no | mocks for 9a/9b plus C's control; B dissents on real-git hooks |
| C-011 | L1 | hybrid A wording + verbatim block | hybrid A wording + verbatim | C | yes | no | A wording, shared block verbatim; C dissents (adds a test) |
| C-012 | L3 | hybrid B + C + A | hybrid B + C + A | hybrid B + C | yes | yes | preconditions + controls + parity test |
| X-001 | L3 | B | B | hybrid B + C | yes | yes | URL refusal with documentation-host exemption (A abandons "already covered") |
| X-002 | L3 | B | B | C | yes | yes | gap 1 needs a failing-first test, so a refusal rule |
| X-003 | L3 | A=B no widening | B | B | yes | yes | `first_secret` stays token-only |
| X-004 | L3 | A | A | C | yes | yes | nested-tail entry confines the read; B was wrong |
| X-005 | L3 | B | B | B | yes | yes | check every tree-entry name, directories included |
| X-006 | L2 | hybrid no test | A (no test) | C (add test) | yes | no | no new test under `tests/commands`; C dissents |
| A-001 | L3 | QUALIFY | QUALIFY | QUALIFY | yes | yes | tokens stay added-only, stated as a trade |
| A-002 | L3 | ACCEPT | ACCEPT | ACCEPT | yes | yes | |
| A-003 | L3 | QUALIFY | REJECT | REJECT | yes | no | equivalence claim rejected; check every entry |
| A-004 | L3 | QUALIFY | QUALIFY | QUALIFY | yes | yes | stays UNVERIFIED |
| A-005 | L3 | ACCEPT | ACCEPT | ACCEPT | yes | yes | |
| A-006 | L3 | QUALIFY | QUALIFY | QUALIFY | yes | yes | pre-existing assumption, follow-up |
| A-007 | L3 | ACCEPT | ACCEPT | QUALIFY | yes | no | precondition asserts in every red test |

Result: 29 of 29 points agreed (100%) by the majority rule; 20 of 29 unanimous (S-003, C-007, C-008, C-009, C-010, C-011, X-006, A-003, A-007 are not). Threshold 0.75 is met, but the protocol still runs Round 2 at deep depth. Taxonomy coverage: L1 (C-011), L2 (S-001..S-004, X-006), L3 (the rest) all covered. Caution: the high figure partly reflects how hybrids are counted; Round 2 targets the 9 non-unanimous points and the open policy risks.
