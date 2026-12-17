# Round 1: advocate for variant B (refactorer)

## Position summary

B is the smallest spec that meets every hard constraint in the brief. It gives each gap a test that fails first, adds no new false refusals on documentation example URLs, and adds one new git call. Every extraction is a separate commit that changes no behaviour. B is wrong on one fact (the allowlist entry, X-004) and should take A's and C's position there. Its gap 1 policy (refuse URL passwords on shared lines but allow tokens) is a pragmatic choice, not a principled one.

## Steelman

**Variant A.** A's strongest point is correct reasoning. Context and removed lines are HEAD text, and a HEAD blob that is not yet on a remote is already scanned for tokens and URLs by `_bundle_local_commits` (lines 3124-3137). So gap 1 only ever republishes text that is already on a remote, and A refuses to invent a policy the owner has not chosen. A also adds a real correction: `\.env(\..*)?` can match across a slash (U-001). It proposes a parity test, the code to fix item 8, and a cleaner set of principles (P1-P4). Critique: A's gap 1 has no test that fails first, which breaks the brief ("Items 1 to 4: a fix plus a test that fails without the fix"). A's rule for folder names is also looser than today's rule (X-005).

**Variant C.** C's strongest point is its test design. It asks for a clean control and a negative control for each rule, positive controls that check the payload is really in the patch, and checks that the evidence repo is not written and the secret appears nowhere in the output (U-009). Its point that "the saved patch still republishes it" is the honest security argument for gap 1. Critique: C widens `first_secret` to URLs. Line 3603 runs it over untracked and ignored files, so this worktree's own `seed-brief.md` (line 34, `postgres://user:pass@localhost`) would refuse (X-003). Its gap 1 exemption covers only that one literal string, so the reserved-host fixtures (`db.example.test`, `example.invalid`) would refuse. Both break the brief's rule against new false refusals.

## Strengths claimed

1. **Behaviour-preserving extractions.** `_batch_objects`, `_hunk_text` and the folded `_scan_stream` each land in their own commit with existing tests unchanged (B section 10, risks table). `_git_object_hit` keeps its `(hit, readable, ids)` contract. C changes that contract and must update both callers.
2. **A test that fails first for gap 1, with real fixtures.** `prep` runs `add -A` on `main` and pushes (test_archive.py lines 1659-1667). Writing `cfg.txt` before `prep` therefore makes the URL line shared, so today the save returns `UnsharedWork`. A has no such test.
3. **A false-refusal policy based on what this repo actually holds.** F3 and F7 list the example URLs that exist here. The documentation-host lookahead with a host boundary covers the brief's `localhost` example and the repo's reserved-host fixtures (U-005, U-006).
4. **A minimal gap 2 change.** One call site changes (line 3038). `first_secret` stays token-only (R2.2), which is right according to X-003.
5. **A correct rule for tree-entry names.** F6 is verified: `rev-list --objects` already name-checks directory paths (lines 2683-2688), so checking every entry name matches today's behaviour (X-005).
6. **Self-proving fixtures.** The gap 3 and gap 4 tests assert inside the fixture that the hidden name is absent from `rev-list` and `log` output (U-007).

## Weaknesses identified

1. A's gap 1 has no test that fails first (A section 3 admits this). The brief's success criterion is not met.
2. A's G3-R2 accepts a folder named `secrets`, which is looser than today's reachable-history check. Its test `test_a_secret_folder_name_in_a_dangling_commit_does_not_refuse` would lock that gap in.
3. A's P2 rewrites the inline pattern pairs at lines 2459, 2716 and 3030. That touches worktree code the gaps do not need: extra change that is not required.
4. C widens `first_secret` to URLs (X-003). That is a new false refusal on this very worktree.
5. C's gap 1 exemption covers one literal URL and nothing else, so the reserved-host fixtures at test_archive.py lines 1155 and 1994 would refuse whenever an edit sits next to them.
6. C's gap 3 skips directories entirely, which is looser than today's rule (X-005).
7. C changes `file_has_secret`'s overlap from 256 to 1024 bytes with no test (C-008). It also leaves the exact refusal reasons for gaps 3 and 4 unstated.

## Concessions

1. **X-004: B is wrong.** `_check_git_save` raises at lines 543-546 for a nested-only command run outside a registered nested folder. The generic table (lines 490-495) is never reached in that case. Adding the `_NESTED_READ_TAILS` entry therefore does confine the call. B should add it, update the `test_runner.py` lists the way A does, and drop the claim "no new git read shape".
2. **Commit 6 is mislabelled.** It is called a refactor, but raising the overlap from 256 to 1024 bytes changes behaviour. It should be labelled `fix`.
3. **Unequal treatment in gap 1.** B allows tokens on shared lines but refuses URL passwords on the same lines. The only reasons are the test pinned at line 1841 and the fact that the issue names URLs. F1 admits the text is already on a remote, so the security benefit is small. A's invariant comment should be added either way.
4. **Item 12 wording.** "never evaluates rules 7 and 8" is imprecise. The verb evaluates them but stops only when `d.rule < 6` (line 4826). B also leaves out the process-inside check under `--as` (lines 4830-4848), which A includes.
5. **Item 8.** B's claim that a fix "needs a new read shape" is overstated. A's `_c_unquote` needs no new git call.
6. **A symlink edge in gap 2.** `_scan_stream` gives False for a link (line 2452), so B's gap 2 call drops `file_has_secret`'s link branch (UNVERIFIED whether such a path can appear in the binary list). A's `file_has_secret(full, patterns)` keeps that branch.
7. **Wrong citations.** `_read_saved_edits` is at line 3840, not 3856. The RFC numbers are UNVERIFIED.

## Shared assumptions

- **A-001: QUALIFY.** Allowing tokens on shared lines is kept because of the pinned test and this repo's many fake-token fixtures. The URL check differs only because the host exemption keeps its false refusals low. That is a pragmatic split, and the owner should confirm it.
- **A-002: ACCEPT.** B's F5 states that every object is listed, and `test_a_token_only_in_an_unreachable_blob_refuses_the_save` proves the same pass covers unreachable blobs. The gap 3 precondition asserts would catch a wrong assumption.
- **A-003: REJECT.** The brief's claim that the two checks are equivalent is false as written. Checking every entry name, folders included (B's F6), is the faithful replacement. A's parity test should be adopted against B's rule.
- **A-004: QUALIFY.** `rev-list --indexed-objects` already reads the nested index, so `ls-files --cached` adds no new kind of exposure. Whether a hostile config can make git run a helper stays UNVERIFIED, and B should say so.
- **A-005: ACCEPT.** Lines 2909-2917 and 3026 name-check every staged path that differs from HEAD.
- **A-006: QUALIFY.** B's gap 1 refuses whether or not the text is shared, so it does not depend on this. The bundle step does depend on it; that is a pre-existing assumption and belongs on the follow-up list (A).
- **A-007: ACCEPT.** The precondition asserts make a wrong git-behaviour assumption fail loudly instead of passing silently.

## Per-point verdicts

| ID | Superior approach | Confidence | Reason |
|---|---|---|---|
| S-001 | HYBRID: B's list of facts driving decisions, plus A's inline UNVERIFIED marks | 60 | Each decision is traceable to a verified fact; C has few line numbers and no IDs. |
| S-002 | B | 75 | Separate extraction commits keep every contract; C changes `_git_object_hit`'s return, A rewrites inline pairs. |
| S-003 | HYBRID: B's slicing with commit 6 relabelled `fix`, plus C's mutate-then-restore evidence | 70 | Small reviewable commits, and the proof that tests fail first is recorded. |
| S-004 | HYBRID: B's follow-up list plus A's `--remotes` freshness risk | 65 | Both record real debt without growing scope. |
| C-001 | HYBRID: B's gap 1 fix plus A's invariant comment | 70 | Meets the fail-first rule; the comment records why context lines are HEAD text. |
| C-002 | B | 75 | Documentation hosts cover the brief's example; the folder rule matches today's; `first_secret` is not widened. |
| C-003 | HYBRID: B's fold with a `urls` keyword, keeping the URL check on the link-text branch | 65 | Minimal change without losing link-text coverage. |
| C-004 | HYBRID: B's mechanism plus A's parity test plus C's parser edge cases | 70 | No contract change; the parity test and edge cases harden the parser. |
| C-005 | B | 60 | The precondition assert proves the shared-blob hiding inside the fixture itself. |
| C-006 | A | 85 | The entry does confine the call to nested folders (lines 543-546); C is equal. |
| C-007 | A | 55 | Same fixes; the shortcut sentence records item 7 where readers look. |
| C-008 | B | 65 | One reader, honest residual; 64 KiB still leaves a limit and costs more reading. |
| C-009 | A | 60 | Fails closed, no new git call, and removes a refusal of valid work. |
| C-010 | HYBRID: B's real-git hooks for 9a and 9b, plus C's control test for the prune spy | 60 | Less mocking, and the spy fix is itself proven. |
| C-011 | HYBRID: A's wording including the process check, with the shared rules block left verbatim | 60 | Accurate about line 4826 and lines 4830-4848; keeps the parity test green. |
| C-012 | HYBRID: B's self-proving red tests, C's controls, A's parity test | 75 | Each adds failure detection the others lack. |
| X-001 | B | 65 | Refuses republished URL passwords while the host exemption avoids false refusals on examples. |
| X-002 | B | 75 | A breaks the brief; C passes only by causing extra false refusals. |
| X-003 | B | 90 | Widening `first_secret` refuses this worktree's own seed brief; A is equal here. |
| X-004 | A | 90 | Verified: the nested-only check raises before the generic table is read; C is equal. |
| X-005 | B | 80 | Today `rev-list` already name-checks directory paths; the dangling rule must match. |
| X-006 | A | 55 | A test that pins prose has low value and sits at the edge of the brief's scope; B is equal. |
