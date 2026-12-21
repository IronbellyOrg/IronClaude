# HC3 Unmask / Sweep / Classifier Card (status FAIL)

| Field | Value |
|---|---|
| anchor_failure | A read whose exit status is treated as proof that the exact branch exists is satisfied by a decoy ref `refs/heads/refs/heads/<branch>` (`repro/ls-remote-measure.txt`, `behaviour-definitions.md` row 4). |
| sibling_family_discovery_method | Grep for `ls-remote` over `src` and `tests` (this run), plus the existing repo note at `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:107` that `ls-remote` matches by the tail of a ref name. |
| K_true | 12 command sites that read `ls-remote` output as an identity proof: `resolve.py:111,134,196` (3; exact-name match, safe by its own comment); `release.sh:257,372,460,492,801,1038,1098` (7; they take the first line via `awk 'NR == 1 {print $1}'` or the whole output); `promote.sh:413,420` (2); plus 2 prose lines, `sc-release-protocol/SKILL.md:70` and `sc-release-pipeline-protocol/SKILL.md:71`, not counted. Not tested for exploitability. |
| K_swept | 1 of 12 covered by a measurement (the pr-submit head-branch read, local bare repository). The other 11 are outside the changed contract and are NOT swept. |
| coverage_proof | None for the 11. They select release tags and staging branches, a different contract from the pr-submit push guard, and this change does not touch them. |
| positive_fixture | PLANNED, not run: `pr_open_ok("OPEN", B, f"{SHA}\trefs/heads/{B}\n")` is True (QE card, `test_pr_open_ok_true_only_for_open_and_the_exact_branch_line`). |
| sibling_negative_fixture | PLANNED, not run: a `refs/heads/refs/heads/<B>` decoy line and a `refs/tags/<B>` line each give False (QE card). |
| full_artifact_mixed_fixture | PLANNED, not run: a decoy line plus the real line gives True; a decoy line alone gives False (QE card `test_pr_open_ok_finds_the_exact_line_among_decoys`, `test_tail_match_decoy_is_not_the_branch`). |
| severity_assertions_by_consumer | PLANNED, not run: Wave 6 push, CI push, Branch B re-drive and sync push each HALT (`terminal_halted`, `pr_not_open`, no push record). |
| heuristic_cost_rationale | The helper is not a heuristic: it compares the ref name by equality and the commit id by a 40-hex match, and any unreadable or empty read stops (fail closed). |

**Status: FAIL.** FR-7 and FR-9: the fixtures exist only as a plan; the sibling family was searched but not swept. The 11 siblings are recorded as follow-ups (below), not as part of this fix.

Follow-up candidates (not part of this issue, evidence is a Grep line each, not a run): `release.sh:372,460,492` and `promote.sh:413` read the first line of `ls-remote origin "refs/heads/<name>"` without checking that the ref name equals `refs/heads/<name>`.
