# Issue 1453: out of scope and limits

## Scope instruction

The owner's instruction of 2026-12-22, quoted: "1453 - limit it to the two parts you recommended". The two parts are the cross-repository split and the estimate checkout agreement. Everything below is recorded and not built.

## Not built

- Mechanical ID, version and configuration replacements being Simple regardless of the number of files or repositories (REQ-1453002). Not built.
- The "sized Simple" clause of the cross-repository criterion (REQ-1453001). The split is built; its sizing clause is not.
- The "covering the rubric" clause of the estimate criterion (REQ-1453003). The checkout agreement is built; the clause that asks the estimate to cover the rubric is not.
- All three items overlap the central complexity work of issue 1545 and wait for it.
- Unchanged by this change: the sizing rubric table ("Effort and complexity rubric") in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, the complexity classifier, and `tests/estimate/test_classify_paths.py`.

## Limits this change leaves

1. The estimator still sizes the full body of an already-combined issue: `apply` replaces the `Effort estimate:` line and the acceptance criteria handoff re-reads the original body, so a combined issue is not re-sized by the split.
2. The start folder of the spawned estimator is unverified: the preflight now refuses a claim whose working folder is not the checkout root, but no test shows in which folder the host starts the estimator agent.
3. No test proves that a worker follows a spawn sentence: the text pins prove the sentence exists in `refs/claim.md` and `refs/create.md`, and only the manual runs of `./manual-runs.md` can show obedience. A worker that ignores the claim spawn sentence produces no `Cross-repository:` line and so no split file.
4. In claim mode no artifact states the merge order: a claim-mode split file has no `Merge order:` line (spec DD-5). The companion's own create run infers the order and records an `Assumption:` line.
