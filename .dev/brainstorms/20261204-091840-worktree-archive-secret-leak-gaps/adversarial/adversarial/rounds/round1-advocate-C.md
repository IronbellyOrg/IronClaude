# Round 1: Advocate C, QA

## Position summary
C supplies the strongest acceptance checks, not the best unchanged policy. Retain its four failing-first cases, clean controls and command-boundary checks; combine them with B's narrower binary-file change and broader example-host controls, correcting C's directory rule.

## Steelman
**A:** Its strongest argument is that context and removed lines come from HEAD, and local HEAD objects already receive both content checks before bundling. This correctly distinguishes an existing publication policy from a missing scan: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:3124-3137` shows the local-object scan. A also preserves untracked-file behavior and proposes a useful name-rule parity test (A §§4-5). However, its passing gap-1 tests cannot satisfy the brief's explicit failing-first requirement without changing that requirement (A §3; brief, Constraints).

**B:** B best limits changed behavior: binary URLs receive the existing strict scan while ordinary untracked notes retain their treatment (B §§4-5). Its dangling-object fixtures assert that older scans cannot see the name, making failure meaningful rather than accidental (B §§6-7). Its documentation-host exception addresses more examples than C's single literal. However, B's claim that nested registration adds no confinement misreads the runner, and its host exemption needs controls against second credentials and misleading host suffixes (B §9; C, gap 1).

## Strengths claimed
1. **Tests establish the intended cause.** C requires working/staged by context/removed coverage, asserts the intended patch payload exists, and checks a second real URL plus a misleading host suffix (C, gap 1). The existing token-context test permits that pattern family, not all URL passwords: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1841-1849`. URL-only refusal therefore does not require deleting it, contrary to A's strict-alternative framing.
2. **Safety assertions go beyond the helper.** C requires no evidence publication, unchanged state and secret-free notes/output (C, command boundaries). The helper checks the reason and snapshot but only an independently created empty partial directory: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1683-1693`. It does not alone prove no evidence clone or push occurred. C's additional observations must be implemented explicitly.
3. **Parser checks cover failure boundaries.** C names truncated IDs, leftover body bytes, both ID widths and clean non-ASCII names (C, gap 3). The current reader validates batch framing without parsing tree bodies: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:2564-2582`. These controls protect the new logic directly.
4. **Permission checks are executable requirements.** C registers only the exact nested read and extends rejection tests (C, command boundaries). `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_runner.py:729-745` supplies the registered-folder, wrong-folder and added-flag pattern. This is stronger than relying on generic acceptance.

## Weaknesses identified
1. **A leaves a required outcome unresolved.** Acceptance §11 substitutes passing pin tests and an owner decision for gap 1. The brief requires a fix and failing-first test for all four gaps; B and C can satisfy that while retaining added-only token checks (brief, Success Criteria; B §4; C, gap 1).
2. **B's permission claim is false.** `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:488-495` calls the save checker before the generic table; lines 541-546 raise for a nested shape outside registered folders. Adding the entry therefore constrains it. B §9 instead pins wider acceptance.
3. **A's long-token fix has no completeness basis.** A §7 calls 64 KiB a fix while acknowledging longer matches still escape. JWT and private-key patterns have unbounded repetitions: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:2331-2332`. Prefer B's targeted improvement test and C's honest residual-risk statement.
4. **A and B omit documentation regression protection.** Both mark item 12 as untested documentation only. C's sentence distinguishes rules that do not block archive from rules never evaluated, and preserves the shared block (C, item 12; diff analysis X-006). Retain that check within the agreed test scope.

## Concessions
C's gap-2 reuse widens URL scanning to untracked files, violating the example constraint: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:3603-3609` routes ordinary saved files through the helper. The brief itself contains the literal example. Adopt B's narrower change, with a link-text control.

C's single-placeholder exception is too narrow for documentation examples. Use B's documentation-host policy with C's multiple-URL and boundary controls, acknowledging that a reserved host does not prove a password harmless (B §4; C, decisions).

C's directory exclusion fails to preserve history behavior. The existing listing loop checks every returned path, while the regex also lets `.env.*` span slashes: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:2683-2692` and `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:2316-2320`. Adopt B's all-entry rule and A's parity-test idea. C also changes a shared return contract and lacks a dedicated token-tail improvement test; prefer B's extraction and focused test (diff analysis S-002, C-008). No tests or Git experiments were run for this argument.

## Shared assumptions
- **A-001: QUALIFY.** Keeping token-context acceptance preserves an explicit regression test; refusing URL passwords is the brief's requested policy change, not a conclusion that shared tokens are safe. State that deliberate distinction (brief, Constraints; C, decisions 1-2).
- **A-002: ACCEPT.** Existing all-object input and alternates refusal support parsing without another command; retain output caps and both-width parser fixtures (C, gap 3; implementation lines 2630-2654).
- **A-003: REJECT.** C's directory exclusion and A's directory substitution do not preserve today's name checks. Check every entry and add parity cases for directories and `.env.d` descendants (diff analysis X-005; A §5).
- **A-004: QUALIFY.** Helper execution under hostile nested configuration remains UNVERIFIED in the diff analysis. Exact registration does not establish command execution safety; do not describe this assumption as proven.
- **A-005: ACCEPT.** The worktree's staged name union avoids the nested object-identity problem; no outer-tree/index expansion is justified (implementation lines 2904-2917; C, decision 6).
- **A-006: QUALIFY.** Any-remote freshness is pre-existing and unverified; only origin is refreshed in this path (implementation lines 3063 and 3156). Do not use it to waive the requested URL publication check.
- **A-007: QUALIFY.** Require observed red/green runs, not claimed fixture behavior. B's hidden-name assertions and C's payload/clean controls should reject unsuitable fixtures loudly; Git-version behavior was not tested here (B §§6-7; C, acceptance).

## Per-point verdicts
| ID | Superior approach (A, B, C, HYBRID with the parts named, or NONE) | Confidence (50-99) | Reason in 20 words or fewer |
|---|---|---:|---|
| S-001 | HYBRID: A requirement IDs, C acceptance controls | 95 | Traceable requirements plus non-vacuous controls make coverage auditable. |
| S-002 | HYBRID: B stable contracts, C parser controls | 94 | Preserve existing callers while testing newly parsed boundaries. |
| S-003 | C | 91 | Three coherent slices keep each fix with its evidence without ten mandatory commits. |
| S-004 | HYBRID: C explicit dispositions, A freshness caveat | 92 | Decide the requested scope while retaining an honest pre-existing trust limitation. |
| C-001 | HYBRID: B URL-only policy, C hunk controls | 97 | Close the requested publication gap without reversing token-context acceptance. |
| C-002 | HYBRID: B example hosts and narrow file scope, C controls | 93 | Avoid ordinary-note refusals and test host boundaries and multiple credentials. |
| C-003 | B | 95 | Change tracked binary scanning without widening every ordinary saved-file scan. |
| C-004 | HYBRID: B all-entry parser and stable contract, C malformed fixtures | 94 | Cover dangling names without weakening directory policy or relying on valid-input tests alone. |
| C-005 | HYBRID: A history/index/tree order, C repeated-blob controls | 93 | Preserve existing diagnostics and prove object identity cannot hide index names. |
| C-006 | C | 99 | Exact nested registration constrains the command before generic acceptance is considered. |
| C-007 | C | 94 | Explicitly preserve objects-link refusal and benign-link acceptance while fixing secret-named links. |
| C-008 | HYBRID: B bounded improvement test, C residual limitation | 96 | Test the changed tail without claiming a finite overlap solves unbounded patterns. |
| C-009 | C | 93 | Existing refusal prevents publication; accepting that limit avoids an unnecessary quoting parser. |
| C-010 | C | 95 | Isolated replies and an inert positional-reason control target each protection directly. |
| C-011 | C | 96 | Precise blocking language and a parity-preserving test prevent misleading documentation changes. |
| C-012 | HYBRID: B plumbing/preconditions, C controls and output checks | 98 | Demonstrate each fixture isolates its gap and leaves no publication or diagnostic leak. |
| X-001 | HYBRID: B URL-only refusal, C explicit republication rationale | 94 | Existing remote presence does not remove the brief's requested protection for saved URL payloads. |
| X-002 | C | 99 | Four failing-first leak tests are an explicit brief requirement. |
| X-003 | B | 99 | Preserve token-only ordinary-file behavior; C otherwise refuses this worktree's example-bearing brief. |
| X-004 | C | 99 | The nested-shape branch raises before the generic table can accept the command. |
| X-005 | B | 96 | Existing history checks include directory paths; dangling-tree protection should not invent weaker semantics. |
| X-006 | C | 90 | A focused guide test guards the wording and shared-block constraint; confirm the stated test scope. |

