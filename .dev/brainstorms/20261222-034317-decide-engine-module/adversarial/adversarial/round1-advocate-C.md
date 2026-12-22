# Round 1 advocate statement: Variant C, test quality

## Position summary
Variant C gives the strongest evidence that the new behavior works without changing existing results: it checks real parsed findings, exact saved output, malformed inputs, and a fixed set of historical records. I support it with corrections for stable console paths, an independently recorded baseline, and the story's restriction on staging issue records.

Evidence sources: [Variant A, architectural proposal](/home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/brainstorms/20261222-034317-decide-engine-module/adversarial/adversarial/blind/variant-A.md), [Variant B, minimal-change proposal](/home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/brainstorms/20261222-034317-decide-engine-module/adversarial/adversarial/blind/variant-B.md), and [Variant C, test-focused proposal](/home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/brainstorms/20261222-034317-decide-engine-module/adversarial/adversarial/blind/variant-C.md). Section references below refer to those files.

## Steelman
### Variant A
Variant A makes the strongest case for a smaller public interface: keep the one-citation checker advisory, collect every problem at the finding level, and preserve the current cache behavior (sections 2 and 8). Its separate baseline-only commit, exact report digest, refusal-message drift test, and refusal to invent historical records are sound test engineering (sections 1, 5-7). Direct grouping tests honestly remain regression controls, not proof that Decide parsing was previously supported.
### Variant B
Variant B makes the strongest case for maintaining one source of accepted kinds and returning every numbered citation failure in one pass (sections 1-2). It correctly applies the published-shadow selection rule, labels its direct grouping test as a regression control, and checks explicit false against the omitted switch (sections 5-6). Its ban on staging issue records is supported by the story, not merely a preference.

## Strengths claimed
1. **Checks values, not just field names.** Variant C sections 3 and 5 freeze report and console bytes across existing successful fixtures, plus unchanged cards and the output-file set. The citation-report command writes counters, warning markers and a re-read list, so unchanged keys cannot prove unchanged behavior: /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/verify_cmd.py:103-144.
2. **Closes strict-mode holes explicitly.** Variant C section 2 distinguishes absent citations from malformed lists, checks shape before reading, and tests both shared entry points. This reuses existing format rules, including non-object citations and the 1-8 count, rather than inventing validity rules: /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings.py:123-161. Its first-failure test also proves later files were not read.
3. **Exercises the user-visible route.** Variant C section 5 parses Decide blocks before grouping and pins the literal grouping fingerprint. Direct grouping already uses the first citation and only fingerprints resolved citations; it cannot expose a parser refusal: /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/cluster.py:126-146. Both integration tests and direct regression controls are useful, but they prove different things.
4. **Makes historical evidence falsifiable.** Variant C section 6 fixes record identities, byte digests and baseline validation results, and blocks acceptance when provenance is missing. The collector really selects shadow-engine records in the published state: /home/coder/workspaces/worktrees/IronClaude/issue-1041/scripts/reflect_shadow_exit.py:209-232. My direct field search found thirteen matching records and one unfinished shadow record; existence does not prove identity with the original inventory.
5. **Names realistic edge conditions.** Variant C section 8 tests controlled read errors instead of relying on permissions, empty files, exact final lines, and cached failures. The shared reader catches operating-system read errors, caches failures and compares the last cited line against the file length: /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings.py:174-197. It does not promise cache rollback or freshness it cannot deliver.

## Weaknesses identified in the other variants
1. **Variant B does not prove byte compatibility.** Its section 5 output test checks field names, and section 6 checks manifest shape. Counterexamples include changed warning values, citation order, counters, whitespace, or history values with all those checks still passing. Variant A's report digest is stronger, but covers one fixture and not console output; Variant C sections 3, 5 and 6 cover the stated byte contract.
2. **Variant B's historical selection can hide substitutions.** Section 6 accepts at least thirteen currently matching records and skips when their directory disappears. One original record can vanish while a new record keeps the count high; revalidating current data does not compare it with the baseline. Variant A honestly records uncertainty but substitutes a broader validation count for the requested historical test. Variant C section 6 offers a fixed comparison or an explicit blocker.
3. **Both opposing variants under-test malformed direct calls.** Their strict tests cover a malformed member, but do not specify the present-empty-list, non-list and excessive-count cases. Variant C sections 2 and 5 separate these from absent/null citations and require no file read for malformed entries.
4. **Keeping the one-citation checker unchanged conflicts with the story's stated target.** The story calls for "extending `check_citation_file`", the one-citation checker, at /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/iterations/iteration-4/stories/1041.md:28. Both opposing variants instead forbid that change. A finding-only policy is coherent, but must be reconciled with this requirement rather than presented as the only minimal solution.
5. **Variant A's staging instruction is wrong for this story.** Its section 7 includes issue records. The actual story says "never anything under `.claude/` or `.dev/issues/`" at /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/iterations/iteration-4/stories/1041.md:49. Variant B is correct here; the diff analysis overlooked this source when discussing staging (X-009).

## Concessions
- First failure versus all failures remains a design choice, not a fact settled by current code; the seed explicitly leaves it open at /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/brainstorms/20261222-034317-decide-engine-module/seed-brief.md:47. Variant C gives a simpler stop boundary, but loses the citation number and complete repair list that A and B provide. Its exception choice needs caller agreement.
- Extending both entry points adds test surface. The old "Advisory, never raises" promise must become explicitly default-only, and the implementation must keep one file-checking rule set: /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings.py:164-170.
- Exact console bytes need a stable output path, or an expected path filled from the same test input; the console includes the actual target path at /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/verify_cmd.py:134-144. A constant captured from a random temporary directory would be broken.
- Variant C lacks base-revision metadata, and its first commit mixes guards with a source edit. Adopt A's explicit base identification and separately observed baseline run; a baseline-only commit is easier to audit. Fixed historical paths also require an agreed preservation or fixture policy; missing provenance remains blocked, not a passing skip.
- I ran no tests or manifest validation, and did not establish the original thirteen-record inventory. These are acceptance gaps, not successes. Only the assigned debate file changed.

## Shared assumptions
- First-citation fallback (A-001): ACCEPT. Keep production grouping unchanged; test parsed Decide findings and preserve the resolved-only fingerprint rule.
- Future in-process caller (A-002): QUALIFY. No Decide call exists in the source search for either helper; keeping strict checking callable without a command option is sufficient, but future caller use is not observed evidence.
- Ownership of the engine edits (A-003): QUALIFY. Record these two edits under this issue as the story directs, and check the current Decide plan for duplicate work; do not assume its old task numbers describe today's overlap.
- Reconciled file permission (A-004): QUALIFY. The plan must explicitly authorize the existing shared file and explain replacing the obsolete extraction allowance; merely listing it in a later pull request is insufficient. The seed permits plan reconciliation, while /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/issues/1041/issue-summary.md:23 still requires scope confirmation.
- Existing exception handlers (A-005): ACCEPT. With strict checking defaulting off, the existing command call remains advisory; its value-error handler surrounds coverage parsing only, not the shared call, at /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/verify_cmd.py:92-103.
- Strict quote failure (A-006): ACCEPT. Unmatched quoted evidence fails only an explicitly strict call; the command's report-only warning remains unchanged. Failure to locate a quote is not proof of a false claim.
- Reproducible baseline bytes (A-007): QUALIFY. Fix all inputs and the output path, or fill the expected path from that input; capture expected bytes before source edits, never from the changed implementation.
- Untouched baseline is green (A-008): REJECT. No observed full baseline test result was supplied. Record that result before attributing any later failure to this change.
- One pull request and non-closing reference (A-009): QUALIFY. One pull request is required; keep the non-closing reference while any criterion remains unverified. A difference in pull-request count alone does not prove incomplete acceptance: /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/brainstorms/20261222-034317-decide-engine-module/seed-brief.md:34.

## Per-point positions
| Point meaning (record ID) | Superior approach | Confidence |
|---|---|---|
| Test-plan layout (S-001) | A | 85 |
| Evidence paths (S-002) | C | 99 |
| Decision traceability (S-003) | C | 96 |
| Base-revision metadata (S-004) | A | 96 |
| Explicit exclusions (S-005) | B | 88 |
| Refusal text (C-001) | combine: C exact literal, A drift test | 92 |
| Fresh accepted-kind search (C-002) | C | 91 |
| Strict entry points (C-003) | C | 94 |
| Exception payload (C-004) | C | 70 |
| Malformed citation handling (C-005) | C | 97 |
| No speculative command contract (C-006) | C | 96 |
| Allowed-file reconciliation (C-007) | combine: C explicit scope, B issue-record exclusion | 96 |
| Decide validation tests (C-008) | C | 96 |
| Grouping evidence (C-009) | combine: C parsed route, B direct two-finding regression | 96 |
| Strict-mode edge coverage (C-010) | C | 97 |
| Default report and console bytes (C-011) | C | 99 |
| Independent saved-manifest checks (C-012) | C | 97 |
| Fixed historical comparison (C-013) | C | 96 |
| Reviewable change slices (C-014) | combine: C two commits, A separately recorded pre-edit baseline | 91 |
| Executed verification evidence (C-015) | combine: C observed results, B isolated full test run | 95 |
| Edge-case risks (C-016) | combine: C read/cache cases, A future grouping-key risk | 95 |
| First versus all failures (X-001) | C | 76 |
| Strict one-citation checker (X-002) | C | 94 |
| Identifying published shadow records (X-003) | combine: B selection rule, C fixed identities and provenance blocker | 97 |
| Historical tests missing records (X-004) | C | 95 |
| Where grouping tests first fail (X-005) | combine: C parsed failure, A direct regression control | 97 |
| Literal versus built refusal message (X-006) | combine: C literal, A drift test | 90 |
| Malformed-citation flag name (X-007) | combine: A and C consistent descriptive flag | 92 |
| Baseline-only proof (X-008) | A | 95 |
| Issue-record staging rule (X-009) | B | 99 |
| Empty or non-list citations (X-010) | C | 96 |
| First-citation fallback (A-001) | C | 97 |
| No command option without a caller (A-002) | combine: A/B/C callable-only scope, no claim of an existing Decide caller | 92 |
| Ownership and duplicate work (A-003) | combine: B recorded ownership, C bounded scope | 87 |
| Explicit shared-file authorization (A-004) | C | 84 |
| Default exception compatibility (A-005) | B | 97 |
| Opt-in quote failure (A-006) | C | 95 |
| Reproducible output pins (A-007) | combine: C byte checks, A base capture, fixed output path | 94 |
| No assumed green baseline (A-008) | C | 97 |
| One pull request with honest remaining gaps (A-009) | C | 96 |
