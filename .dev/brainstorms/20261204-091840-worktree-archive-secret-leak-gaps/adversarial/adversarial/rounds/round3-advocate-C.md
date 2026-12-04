# Round 3: Advocate C, QA final arguments

## Stances

| ID | Stance | Confidence 50-99 | Concrete wording for the merged spec, 30 words or fewer |
|---|---|---:|---|
| INV-001 | ADOPT-MODIFIED | 91 | Scan hunk-header tails under the context rule; fail closed on truncated URL userinfo at the experimentally measured cut length. Preserve patch bytes. |
| INV-002 | ACCEPT-AS-RESIDUAL | 90 | Saved untracked and ignored `.dev` and `.superclaude` files, including nested working files, remain name-and-token-only; document the URL-password exposure and track follow-up. |
| INV-003 | ADOPT-MODIFIED | 96 | Read nonzero old binary blob IDs from both patches using existing batch reads; apply context-only URL policy, preserving token acceptance and documentation-host exemptions. |
| INV-004 | ADOPT | 97 | Share a name checker between tree entries and index paths; split on slash and newline, check every part, and report only the matching part. |
| INV-006 | ADOPT-MODIFIED | 90 | Add `--root` only to the local-history tail and pinned runner tests; prove hidden duplicate names in an orphan root are refused. |
| INV-007 | ADOPT | 99 | Keep the existing URL patterns unchanged; a separate context matcher alone grants documentation-host exemptions to old text and old binary blobs. |
| INV-013 | ADOPT-MODIFIED | 98 | Put all tree-parser cases in no-git unit tests; retain real-git dangling-name integration coverage and assert exact parser errors in focused failure-propagation tests. |

## Settling the A/B differences

**Old binary content (INV-003): choose A's policy, corrected mechanism; neither literal implementation meets the brief.** B correctly identifies the token loop at `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:2576`; substituting only the URL pattern leaves tokens enabled. Unchanged `_object_hit` also retains the plain URL rule and exact-ID validation (`/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:2952`). B therefore newly refuses documentation-host examples and existing token-bearing deletions, contradicting the clean-save constraint and the acceptance assertion at `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1917`. Use context-only matching for old blobs through the shared batch reader, with framing and complete-ID validation preserved; leave existing callers unchanged. Update the deletion test's no-read assertion, not its acceptance assertion. A URL-pattern keyword alone is insufficient. An empty binary inventory means no measured hits, not permission to change policy.

**Parser placement (INV-013): choose B.** Unit tests for both successful and malformed parses isolate widths, bounds, directory modes and newline names without inventing inconsistent object stores. A's exact-reason assertion prevents an unrelated refusal from passing, but the fixture still depends on parser-before-filesystem ordering. With real-git dangling coverage already required, synthetic `Case(replies=...)` cases add little parser coverage. Preserve a focused failure-propagation check proving malformed-tree errors become the exact safe refusal, using a narrow parser-failure injection over genuine object output rather than replacing the whole store. Neither missing helper imports nor generic save failure count as red evidence.

## Red-test review

All cases below are proposed, not executed. Header-tail presence is orchestrator-verified; its cut length, reverse-binary reconstruction and orphan fixture remain UNVERIFIED by execution here. For behavioral refusals, assert the exact reason, unchanged source snapshot, no evidence publication and absence of matched bytes from diagnostics. A generic failure is insufficient.

| amendment | red test | precondition assert | control | risk |
|---|---|---|---|---|
| INV-001, complete tail | Password URL only in a header tail, working/staged variants | URL occurs after the second `@@`, never in hunk payload; shared baseline commit | Documentation-host tail and context token both pass | More than three lines alone proves nothing when context configuration varies. Assert emitted bytes. |
| INV-001, cut tail | Long URL userinfo cut before `@` refuses | Actual emitted tail ends inside password; measure its cut length with separate benign long text | Short password-free port example passes | UNVERIFIED cut behavior. Do not hardcode 80 without fixture evidence or claim complete closure. |
| INV-003 | Modified/deleted old binary containing real-host URL; cross working/staged | Binary section references shared HEAD old blob; new bytes clean or absent; no local-only secret object | Clean, token-only and documentation-host old blobs pass; new-side tokens still refuse | Otherwise bundle/current-file checks mask the gap. Expanded reads can hit the cap and fail closed. |
| INV-004 | Index-only shared blob under `secrets/a.txt`; separate newline-name variant | Both index names share the benign blob; old history/listings omit the offending name; no secret working file/tree | Benign directory and clean duplicate accepted | Newline must be in an index fixture too, not only parser units. Require single-line matching-part reason. |
| INV-006 | Orphan root with only `a.txt` and identical `secrets.json`, configuration hiding root changes | Root is local-only; old path log omits names; object listing names blob only `a.txt`; content scanner clean | Same setup with harmless duplicate passes | Full archive path UNVERIFIED. Use phase-one `read_work` first, then `as_reason`; ordinary merged-PR archive skips tracked scans. Adding nested `--root` has no red after tree parsing. |
| INV-007 | Mutation-red guards: documentation-host password in nested Git file and staged new binary still refuses | Existing plain matcher detects payload; requested scanner branch actually runs | Old context and old binary documentation-host cases pass | Guards already pass baseline. They turn red only if exemption scope is wrongly broadened; do not claim baseline-red coverage. |
| INV-013 | Gap-three dangling-name integration stays baseline-red; parser units cover valid and malformed bodies; injected parse failure tests propagation | Dangling tree present in all-object output, absent from index/history; units use declared width and exact byte bounds | Both widths, empty body, valid directory; clean real store passes | Test-placement amendment has no independent production-red test. Reject missing-import failures and accidental unread-object refusals as proof. |

Keep exact old-object ID-set validation, missing-object and output-cap controls when adding context-only object scanning. Update runner-shape acceptance and extra-flag rejection together for the local-history change. Retain the existing malformed object-framing test; it is not a substitute for malformed tree-body tests.

## Residuals to record

- **Saved working-note URL exposure (INV-002):** ordinary saved `.dev` and `.superclaude` files retain no URL-password scan, including nested working files. A real password pasted there can be published. Accept narrowly to avoid reopening the agreed note policy; record a follow-up, not a claim of comprehensive secret protection. A's broader-worktree inventory was not independently verified here.
- **Resolve-undo names (INV-005):** cached-path enumeration omits this index extension. Content checks remain, but hidden secret-looking names are an accepted limit; the exact pruning scenario is UNVERIFIED.
- **Configurable context width (INV-008):** inherited diff settings can expand refused context. Do not describe a three-line maximum; widening causes false refusals rather than missed scanned payloads.
- **Unbounded crossing matches (INV-015):** a 1024-byte overlap improves coverage but cannot guarantee detection of arbitrarily long JWTs or the private-key header's unbounded uppercase/space prefix. Name both in the shortcut comment; ordinary private-key headers are not the pathological case.
- **Documentation-host policy:** exemption is a false-refusal trade, not proof that a password is fake. Keep the second-`@` controls and record conservative refusals on ambiguous adjacent text.
- **Other retained limits:** hostile object-store integrity tricks remain outside accidental-secret protection; quoted non-ASCII staged binary paths may refuse safely; compressed extra data remains limited as previously documented. None establishes a broader malicious-input guarantee.

No production code, tests or Git state were changed or executed. The next implementation must supply observed red/green evidence, especially for cut headers and orphan roots; this debate does not supply it.
