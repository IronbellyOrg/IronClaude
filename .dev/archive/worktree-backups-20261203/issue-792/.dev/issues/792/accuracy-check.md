## Accuracy check for #792

**Verdict:** current

Checked against `origin/integration` at `37d470350c999b97a150c8b50de76ebb981bbfe0`, after fetching origin, and the pull requests merged since the issue was opened (171 recorded by scout.md, list truncated: no). The 2026-12-03 owner ruling and kept scope are authoritative; dropped items are not requirements. The kept checker remains unbuilt.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "inside the sweep's existing contract reader" | still true | `src/superclaude/cli/sweep/probes.py:827-850` builds ContractRecord; `src/superclaude/cli/sweep/classify.py:296-315` consumes worker_status. No new module is needed. |
| 2 | "it reads only, it does not check fields" | still true for the kept semantic checks | `src/superclaude/cli/sweep/probes.py:827-850` extracts optional fields without required-key or status-enum validation. Existing YAML/read/size/path safeguards at `probes.py:815-824,853-873` are not WC-4 validation. |
| 3 | "when a WC-4 key is missing" | still true as an unbuilt requirement | `src/superclaude/core/WORKER-CONTRACT.md:33-40` defines the fields. `src/superclaude/cli/sweep/probes.py:827-850` neither preserves key presence nor reads worker_contract_version. The owner's seven-key presence requirement stands; WC-4 describes blocked_question/reason conditionally, so presence must not mean every value is always nonempty. |
| 4 | "worker_status is outside succeeded, partial, failed, blocked" and "a blocked status has no blocked_question" | still true as unbuilt requirements | `src/superclaude/cli/sweep/probes.py:832-843` accepts any nonempty status string and converts empty/missing questions to None without marking the contract invalid. |
| 5 | "the Orca outcome disagrees with worker_status per WC-5" | still true as an unbuilt requirement | `src/superclaude/cli/sweep/probes.py:580` reads projection.outcome. `src/superclaude/cli/sweep/classify.py:303-315` checks settled membership, not WC-5 agreement. `src/superclaude/core/WORKER-CONTRACT.md:62` maps succeeded/partial to succeeded and failed/blocked to failed. It also permits failed after an authorized commit is refused/fails with worker_status succeeded; respect that exception. |
| 6 | "one table test in tests/sweep" | still true as requested coverage | `tests/sweep/test_probes_allowlist.py` covers parsing and read safety; `tests/sweep/test_classify.py` covers classification. The new required-field/status/question/outcome validity matrix remains to be added. |
| 7 | "the plan files this issue cited were never pushed" | still true for the superseded named sources | Scout found no dedicated implementation plan. The pushed #790 source `.dev/tasks/done/TASK-WF-design-20261201-072839/source.md:22,224` defers #792; it is not this checker's plan. The current issue and WORKER-CONTRACT.md supply the kept requirements. |
| 8 | Comment: "The full round 2 findings file ... is ... a permalink by commit SHA" | still true, historical only | GitHub resolves `.dev/issuecleanup/b/4/792/findings.md` at `51bcc505def530e035cb30113ef7128a1cd7fda5`. It does not override the later owner shrink. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1119 | Read only the project of --root | `src/superclaude/cli/sweep/probes.py`, `models.py`, `report.py`, `scope.py`; sweep tests | Changes collection and project scope, not contract-field validity. Scout's classifier shorthand is imprecise: classify.py is not changed by this PR. Preserve the newer scope safeguards. |
| #1036 | Show settled workers with no contract read as their own group | `src/superclaude/cli/sweep/probes.py`, `report.py`; report tests | Unread-contract reporting is adjacent, not invalid-contract validation. Scout calls this classifier work; actual code changes are probes/report. |
| #948 | Markdown-bracket contract paths and a clear reason for removed worktrees | `src/superclaude/cli/sweep/models.py`, `probes.py`; reader tests | Improves discovery/read-failure evidence, not parsed-field validity. |
| #945 | Resolve relative return-contract.yaml path against worker worktree | `src/superclaude/cli/sweep/classify.py`, `models.py`, `probes.py`; sweep tests | Supplies path resolution and attachment behavior the checker must retain. |
| #937 | Classify finished workers and read large Runs in full | `src/superclaude/cli/sweep/classify.py`, `probes.py`, `report.py`; sweep tests | Supplies settled classification and paging, not WC-4/WC-5 validation. |

Codegraph and Augment tools were unavailable; inspection used git show/git grep and file reads. No tests or live Orca actions ran. No analysis report was required because the kept scope is current.

<!-- sc:issue:accuracy-check -->
