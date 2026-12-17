# Adversarial Debate Transcript

## Metadata
- Depth: deep
- Rounds completed: 3 (Round 1 statements, Round 2 rebuttals, Round 2.5 invariant probe, Round 3 invariant resolution)
- Convergence achieved: 100% (29 of 29 points agreed; 20 unanimous after Round 1, 29 unanimous after Round 2)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (blind: variants A, B, C)
- Invariant gate: 2 HIGH and 5 MEDIUM findings raised by the probe; all resolved in Round 3 (adopted, adopted-modified, or accepted as residual); status CONVERGED
- Note: Round 1 advocate C and Round 2.5 notes: the first Round 1 run of advocate C wrote no file and was retried once

## Round 1: Advocate Statements

### Variant A Advocate

# Round 1: advocate for variant A (architect persona)

## Position summary

A is strongest as a maintainable skeleton: requirement IDs tied to verified line numbers, one block reader, a name rule derived only from `SECRET_NAME_RE` with a parity test, real fixes for items 6 and 8, and the only correct allowlist reasoning besides C. A is weakest on gap 1 (no failing-first test, against the brief) and on the folder rule of gap 3, and I concede both to B.

## Steelman

**B.** B is the most disciplined spec: every decision is driven by a numbered verified fact (F1 to F9), each extraction (`_batch_objects`, `_hunk_text`, `_scan_stream(urls=)`) is a behaviour-preserving commit, and it meets the brief's hard rule that each of gaps 1 to 4 has a red test. Its gap 1 design is a real answer to the brief's "no new false refusals on a documented `postgres://user:pass@localhost`": URL passwords only, tokens untouched, with a documentation-host lookahead bounded so `localhost.evil.net` is not exempt. Its fact F6 is right that a reachable folder named `secrets` refuses today, and its F3/F7 inventory turns false-positive cost into evidence.

**C.** C is the strongest test design: every new rule gets a red case, a clean control and a negative control, positive controls assert the payload really is in the patch (no vacuous passes), and pre-save refusals assert no evidence write, unchanged snapshot and secret absent from reasons and output. It is honest about residual risk (item 6, item 7) and makes "no completeness claim" explicit.

## Strengths claimed

1. **Correct allowlist confinement (X-004).** A registers `("ls-files", ("-z", "--cached"))` in `_NESTED_READ_TAILS`. Verified: `_check_git_save` raises for a nested key outside a registered nested folder (`scripts/worktree_cleanup.py:541-546`), and `_check_git` returns from that branch (488-489) before the generic table (490-495). Without the entry the read runs in any folder.
2. **Item 6 actually fixed.** The JWT shape is unbounded (`eyJ[...]{10,}\.[...]{10,}\.[...]{10,}`, line 2332); every other shape completes within a short prefix. A 1024-byte tail (`_scan_stream`, line 2454) cannot hold a JWT whose first two segments exceed 1 KiB. A's 64 KiB overlap plus a 3000-byte-payload test (fails today for both readers) closes the realistic case and records the limit as a `shortcut:` comment.
3. **Item 8 fixed without new git surface.** `_c_unquote` parses the already-read staged patch; anything it cannot unquote still gives no entry and still refuses (`_staged_binary_hit`, 3009). B's "needs a new shape" is overstated (C-009).
4. **Name rule derived from one regex (P3, U-001).** A corrects the brief: `\.env(\..*)?` (line 2317) crosses a slash. A's no-git parity test is the right guard against a later regex edit silently diverging from the tree-entry check.
5. **Deterministic item 9 tests.** The local-object list is read at 3124 and 3149 and `HEAD` at 3177 and 3182 when there are no local commits, so A's "second call returns a fake" mocks hit exactly the guarded comparison, with no timing dependence on hooks.
6. **Untracked scan kept token-only (G2-R2).** Avoids C's false refusal of this worktree's own seed brief (X-003).

## Weaknesses identified

1. **B, X-004 is a fact error.** "Adding it to `_NESTED_READ_TAILS` would add an allowlist entry with no security gain" is false per lines 541-546; B leaves the new read accepted in the worktree and any folder.
2. **B, item 6 residual.** B keeps 1024 and accepts that a JWT over 1 KiB split at a block edge is missed; its commit 6 is labelled "refactor" while changing behaviour (256 to 1024).
3. **B, gap 1 still refuses real-host examples** (`github.com` lines, U-005) and adds a non-trivial host-exemption regex whose RFC basis B itself marks UNVERIFIED.
4. **C, X-003.** Routing `first_secret` (line 3603) through a URL-aware `file_has_secret` refuses ordinary `.dev` notes; the seed brief in this worktree holds `postgres://user:pass@localhost`, which `_URL_CREDENTIAL_PATTERN` (2434-2436) matches.
5. **C, gap 1 exemption too narrow.** Only the literal `postgres://user:pass@localhost` is exempt, so edits near this repo's own `example.invalid` fixtures (`test_archive.py:1155`, `1994`) refuse.
6. **C, gap 3** changes `_git_object_hit`'s return contract and both callers in one step, skips directory entries (looser than today, X-005), and leaves the gap 3/4 reason strings unspecified, so tests cannot pin them.
7. **C, item 6** lengthens `file_has_secret`'s tail via delegation with no test.

## Concessions

1. **Gap 1 fails the brief.** A has no failing-first test for gap 1 and escalates instead; the brief makes that test mandatory. P4 also overstates safety: copying a pushed credential into the evidence repo can widen its readership, and the `--remotes` trust A itself flags (A-006) weakens "shared". B's URL-only rule with documentation hosts exempt is the better answer.
2. **Folder rule is wrong (X-005).** `rev-list --objects` prints directory paths and line 2687 checks them, so a reachable `secrets` folder refuses today. A's `name + "/_"` rule and its "folder does not refuse" test would make dangling trees looser. B's "check every entry name" is exact and simpler.
3. **Gap 2 over-builds.** Named pattern sets and rewiring lines 2716 and 3030 are not needed for the gap; B's direct `_scan_stream` call plus folding `file_has_secret`'s loop gives one reader with less change.
4. **A's dangling fixture** (`reset --hard`, `reflog expire`, relying on `ORIG_HEAD` not being walked) is weaker than B's `commit-tree` plumbing with no ref.
5. A's second gap 1 test leaves its push helper UNVERIFIED.

## Shared assumptions

- **A-001: QUALIFY.** Keep tokens added-only because of the pin at `test_archive.py:1841` and the many fake-token fixtures, but state it as a false-positive trade, not as "shared text is safe".
- **A-002: ACCEPT.** Verified for blobs (test at 1211); require a precondition assert in the dangling-tree fixture.
- **A-003: QUALIFY.** Equivalence holds only if every entry, directories included, goes through `SECRET_NAME_RE` (B's rule); A's and C's directory handling breaks it.
- **A-004: QUALIFY.** Same exposure class as the existing `--indexed-objects` index read; still UNVERIFIED and the spec should say so.
- **A-005: ACCEPT.** Staged paths differing from `HEAD` are name-checked at 3026; equal ones are `HEAD` content.
- **A-006: QUALIFY.** Pre-existing assumption of issue 881; adopting B's gap 1 reduces dependence on it; keep as a follow-up.
- **A-007: ACCEPT.** Only with in-fixture precondition asserts (B's style) in every red test.

## Per-point verdicts

| ID | Superior approach | Confidence | Reason |
|---|---|---|---|
| S-001 | HYBRID (A requirement IDs + B fact list F1-F9) | 65 | IDs aid traceability; fact list shows why each decision holds. |
| S-002 | B | 70 | Behaviour-preserving extraction commits, no rewiring of lines the gaps do not need. |
| S-003 | HYBRID (B order, commit 6 relabelled fix) | 60 | B's gaps-first slicing is right; its refactor label hides a behaviour change. |
| S-004 | HYBRID (B follow-ups + A `--remotes` risk and `.dev` URL note) | 65 | Both lists name real residuals; gap 1 escalation is moot once B's rule adopted. |
| C-001 | HYBRID (B mechanism + A invariant comment and local-commit pin test) | 70 | Meets failing-first rule; A's pin documents the bundle-scan path. |
| C-002 | B | 75 | Doc-host exemption, token-only untracked scan, exact directory rule. |
| C-003 | B | 70 | Smallest change; one reader via folding; untracked scan unchanged. |
| C-004 | HYBRID (A/B separate parser + B all-entry rule + A parity test) | 75 | Keeps `_git_object_hit` contract; exact rule; regex drift guarded. |
| C-005 | HYBRID (A/B read and reason + B precondition assert) | 70 | Identical check; precondition proves the hidden name in the fixture. |
| C-006 | A | 85 | Nested-tail entry confines the read; A lists every test-list edit. |
| C-007 | A | 55 | Same dispositions; A records item 7 limit in the existing `shortcut:` text. |
| C-008 | A | 70 | Only A fixes JWTs over 1 KiB at a block edge, with a red test. |
| C-009 | A | 65 | Fail-closed unquote removes a false refusal with no new git surface. |
| C-010 | HYBRID (A mocks for 9a/9b + bind with defaults + C spy control) | 70 | Deterministic red tests; control proves the spy fix itself. |
| C-011 | HYBRID (A precise "rules 1 to 5" wording + C keep shared block verbatim) | 60 | Accurate wording without breaking the `RULES_UNDER_AS` parity test. |
| C-012 | HYBRID (B preconditions + C controls + A parity unit test) | 75 | Self-proving red tests, non-vacuous controls, regex drift guard. |
| X-001 | B | 65 | Policy call; URL-only with doc hosts meets brief and limits false refusals. |
| X-002 | B | 85 | Brief requires a failing-first test for every gap; A has none for gap 1. |
| X-003 | HYBRID (A G2-R2 = B R2.2) | 92 | C's widening refuses this worktree's own notes; A and B agree. |
| X-004 | A | 90 | Lines 541-546 confine nested tails; B's no-gain claim is false. |
| X-005 | B | 85 | Reachable `secrets` folder refuses today; checking every entry name matches it. |
| X-006 | HYBRID (no new test required + C verbatim-block constraint) | 60 | Docs-only change; parity test already guards the shared block. |

### Variant B Advocate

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

### Variant C Advocate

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


## Round 2: Rebuttals

### Variant A Advocate

# Round 2: advocate for variant A (architect), rebuttal

## 1. Response to criticisms

1. **"A's gap 1 has no test that fails first" (B weakness 1, C weakness 1).** Conceded in full. The brief's success criterion (seed-brief line 40) is explicit. Section 3 also removes A's main reason for escalating: the false-refusal cost of a refusal rule is measurably small in this repo.
2. **"A's G3-R2 accepts a folder named `secrets`, looser than today" (B weakness 2; C on A-003).** Conceded. `rev-list --objects` prints directory paths and lines 2683-2688 name-check them, so `name + "/_"` would make dangling trees looser than reachable ones. Adopt B's "every entry name". A's parity test survives, restated: the per-entry rule must refuse exactly what the full-path rule refuses, folders and `.env.d/x` descendants included (U-001).
3. **"A's P2 rewrites the inline pattern pairs at 2459, 2716, 3030" (B weakness 3).** Conceded. B's `_scan_stream(path, *, urls=)` keyword reaches the same single reader without touching lines the gaps do not need. Drop P2.
4. **"A's long-token fix has no completeness basis" (C weakness 3).** Partly conceded. Counter-evidence: A's 3000-byte JWT test fails today for both readers and passes at 64 KiB, so it is a real improvement, not cosmetic. But C is right that calling it a "fix" is wrong when the JWT shape (line 2332) is unbounded, and the case needs a file over 1 MiB with a JWT over 1 KiB straddling a block edge. A 64x larger overlap for that edge is not worth the extra reading. I move to B's fold to 1024 plus C's residual statement, recorded as a `shortcut:` comment.
5. **"A and B omit documentation regression protection" (C weakness 4).** Conceded on new evidence: the brief's success criterion (seed-brief line 41) says items 5 to 12 get "fix with test, or accept with a one-line reason". A docs fix with no test fits neither branch. A's placement "after the `--as` changes" is also ambiguous (diff analysis X-006); the sentence "For `retire --as` the other rules apply as written." must stay the tail of the shared block at `docs/user-guide/commands.md:657`.
6. **Weaker dangling fixture; push helper of the second gap 1 test UNVERIFIED.** Already conceded in Round 1; B's `commit-tree` plumbing replaces both.

Points A still holds, unchallenged in Round 1: the nested-tail entry confines `ls-files -z --cached` (X-004, lines 541-546), the `\.env(\..*)?` slash correction (U-001), and deterministic reply interception for item 9.

## 2. Updated assessment

**B, steelman.** B is the only spec that meets the fail-first rule without new false refusals, and its F7 inventory is borne out: outside `.dev/`, only 3 tracked files hold a non-documentation URL password (section 3). Its fact-driven layout and behaviour-preserving extractions make it the right base for the merge. Its one real defect is the host boundary of its exemption. "Ends at `:`, `/`, whitespace or end of text" both misses ordinary examples (a host followed by `"`, `?` or `)` is refused) and lets a crafted password through (`https://u:pw@localhost:5432@evil.net/`: Python's `urlsplit` gives host `evil.net`, password `pw@localhost:5432`, yet B exempts it). Both are fixed by a tighter boundary with zero change on this repo's data (section 3).

**C, steelman.** C's controls (clean, negative, positive-payload, no-evidence-write, secret-absent-from-output) are what make the merged red tests trustworthy, and its republication argument ("the saved patch still republishes it") is the honest reason for gap 1's rule, which A's P4 got wrong. Its single-literal exemption and its widening of `first_secret` (X-003) remain wrong; C already concedes both. On X-006 and C-011 the brief's own wording now favours C.

## 3. New evidence: residual risk of the gap 1 refusal rule

**Method.** `git grep -I -n -P` over all tracked files at this checkout with the exact `_URL_CREDENTIAL_PATTERN` (line 2435), then each line classified by a Python regex implementing B's documentation-host list. Two exemption versions were compared: B as written (host ends at `:`, `/`, whitespace or end), and a hybrid boundary (below). Side effect to disclose: the first `uv run` created the gitignored `.venv/` in this worktree (`.gitignore:56`); nothing tracked changed.

**Counts.**

- 65,735 tracked files; 56 hold a URL-password match (87 lines); 52 files (64 lines) have a non-documentation host. B's version and the hybrid give identical results on all 87 lines (0 differences either way).
- 49 of the 52 files are under `.dev/` (task logs, archived plans, pytest logs that echo test ids): write-once artifacts that are rarely edited.
- Only 3 offenders sit outside `.dev/`, 1 line each: `scripts/worktree_cleanup.py:2433` (the comment `scheme://user:password@host,` above the pattern itself), `tests/issue_watch/test_origin_parity.py:55`, `tests/unit/test_ccsession_tag.py:3733`.
- Top offenders by count (all 2 lines each, all `.dev/`): `.dev/tasks/archive/TASK-WF-regenerateSource-20261203-133034/artifacts/retries/T6/prompt-3-1.md`; `.dev/tasks/done/TASK-WF-issue774Fixes-20261203-141325/artifacts/t16-make-test.log`; `.dev/tasks/done/TASK-WF-issueSummary-20261126-044758/artifacts/T2-full-tests.log`; `.dev/tasks/done/TASK-WF-issueSummary-20261128-133222/artifacts/t7-make-test-run1-2-failed.log`; `.dev/tasks/done/TASK-WF-issueSummary-20261128-133222/artifacts/t7-make-test.log`; `.dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/t3-full-pytest.log`; `.dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/full-pytest.log`; `.dev/tasks/done/TASK-WF-refactorAllMcpTo-20261108-150855/artifacts/t16-rerun-make-test.log`; `.dev/tasks/done/TASK-WF-regenerateSource-20261203-145732/artifacts/retries/T6/prompt-3-1.md`; `.dev/tasks/to-do/TASK-RF-issue-watcher-20261107-150955/phase-outputs/test-results/p8-g3-raw.txt`.

**How often an edit would be refused.** Across the 52 files, 426 of 326,336 lines (0.13%) lie within 3 lines of an offender. Per source file, a one-line edit hits the window with probability 7/L: `test_ccsession_tag.py` 0.10% (7,281 lines, 52 commits in 90 days), `test_origin_parity.py` 3.3% (210 lines, 2 commits), `worktree_cleanup.py` 0.14% (4,923 lines, 6 commits). That gives well under one hit per quarter on ordinary work. It is further reduced because the patches are working tree against `HEAD` (`_PATCH_TAIL`, line 298): only an edit still uncommitted at archive time counts, and the refusal keeps the worktree, so the remedy (commit and push) loses nothing. The exception is this issue itself: the new regex goes beside line 2438, and an uncommitted edit to lines 2434-2436 carries line 2433 as context. The merged spec should reword that comment to a documentation host (`scheme://user:password@host.example`). Caveat: `_DIFF_BASE` (lines 289-291) does not pin `-U`, so a user's `diff.context` setting may widen the window (UNVERIFIED by run).

**Exemption probes** (refuse = True):

| Probe | B as written | Hybrid |
|---|---|---|
| `https://u:pw@localhost.evil.net/x` | refuse | refuse |
| `https://user:pass@localhost@evil.net/x` | refuse | refuse |
| `postgres://u:pw@LOCALHOST/db` (uppercase) | exempt | exempt |
| `postgres://u:pw@localhost:5432/db` (port) | exempt | exempt |
| `https://u:pw@localhost:5432@evil.net/` | **exempt (bypass: real host `evil.net`)** | refuse |
| `"postgres://u:pw@localhost"` (quoted) | **refuse (false refusal)** | exempt |
| `https://u:pw@localhost?x=1` | **refuse (false refusal)** | exempt |
| `(https://u:pw@db.example.test)` | **refuse (false refusal)** | exempt |
| `127.0.0.1.evil.net`, `example.com.evil.net` | refuse | refuse |
| `api.example.com` | exempt | exempt |
| `127.0.0.2`, `0.0.0.0`, `localhost.` | refuse | refuse (accepted false refusals) |

The hybrid boundary: after the documentation host, an optional `:` plus 1-5 digits, then a character that is not a host character, `@` or `:` (`(?::\d{1,5})?(?![A-Za-z0-9._~%@:-])`), case-insensitive. B's claim that the lookahead "cannot be dodged by backtracking" holds for the match position, but not against an unencoded `@` in the password, because URL parsers take the last `@`.

## 4. Contested points

| ID | Your final position | Confidence | Concrete wording the merged spec should use |
|---|---|---|---|
| S-003 | HYBRID: B's order (extraction commits separate, one commit per gap), commit 6 labelled `fix`, C's mutate-then-restore red/green evidence | 70 | Each extraction is a behaviour-preserving commit; each gap fix is one commit whose test was observed failing before it, recorded in the PR body. |
| C-007 | HYBRID: A (item 5 fix, item 7 sentence in the `shortcut:` text) + C's link controls | 70 | Item 5: name-check links outside `objects/`; keep `objects/` links refused and a benign link accepted. Item 7: accept, noted in `_unread_git_data`'s `shortcut:` comment. |
| C-008 | Move to HYBRID: B (fold to one reader, 1024 tail) + C (residual stated) + A's `shortcut:` comment | 75 | Both scanners keep a 1024-byte tail, tested with a 500-byte JWT segment; tokens longer than 1 KiB across a 1 MiB edge are an accepted, commented limit. |
| C-009 | Move to HYBRID: C (accept) + record A's `_c_unquote` design as a follow-up | 60 | Item 8 accepted: a quoted non-ASCII staged binary path fails closed with the path named; parser fix listed as a follow-up. |
| C-010 | HYBRID: A/C reply interception for 9a and 9b + C's control for the spy | 70 | 9a and 9b alter one runner reply in the fake; 9c binds with `inspect.signature(...).bind` plus defaults, with an inert positional-reason control test. |
| C-011 | Move to HYBRID: A's precise wording + shared block verbatim + C's test | 70 | Line 654: "`archive` stops only for rules 1 to 5, plus a process inside under `--as`; idle floor and pinning never block a save." |
| X-006 | Move to C (add one test) | 65 | One assertion in `tests/commands/test_worktrees_command.py` pins the item 12 sentence; the `RULES_UNDER_AS` block stays verbatim. |
| A-003 | Move to REJECT | 90 | Equivalence is false: check every tree-entry name, folders included, and keep a no-git parity test against the full-path rule. |
| A-007 | Move to QUALIFY (C) | 80 | Every red test asserts its fixture precondition in the test and is observed red on 94f406cbd; claimed git behaviour alone is not evidence. |

New point for the merge (gap 1, from section 3): adopt B's rule with the hybrid host boundary, add probes for `localhost:5432@evil.net` (refuse) and a quoted `"...@localhost"` (exempt), and reword the comment at `scripts/worktree_cleanup.py:2433` to a documentation host.

### Variant B Advocate

# Round 2: advocate for variant B (refactorer), rebuttal

## 1. Response to criticisms

1. **"B, X-004 is a fact error ... B leaves the new read accepted in the worktree and any folder" (A R1 weakness 1; C R1 weakness 2).** Conceded, as in my Round 1. `_check_git_save` raises at lines 541-546 before the generic table is read. The merged spec registers `("ls-files", ("-z", "--cached"))` in `_NESTED_READ_TAILS` and updates the `test_runner.py` lists as A lists them. B's "no new git read shape" line is withdrawn.
2. **"B keeps 1024 and accepts that a JWT over 1 KiB split at a block edge is missed; commit 6 is labelled refactor while changing behaviour" (A R1 weakness 2).** The label is conceded: commit 6 is a `fix`. The residual is held, and A has now moved to it (A R2 item 4).
3. **"B, gap 1 still refuses real-host examples ... whose RFC basis B itself marks UNVERIFIED" (A R1 weakness 3).** Partly held. The real-host cost is measured: outside `.dev/`, 3 lines refuse (section 3a), and a refusal keeps the worktree. The RFC numbers stay UNVERIFIED (from memory). The host list does not depend on them, because each name is also listed literally in the spec.
4. **"Its host exemption needs controls against second credentials and misleading host suffixes" (C R1 steelman of B).** Accepted. The probe table in section 3a becomes the test list.
5. **"A and B omit documentation regression protection" (C R1 weakness 4).** Conceded. The brief allows only "fix with test, or accept" for items 5 to 12, so item 12 gets one assertion.
6. **"`https://u:pw@localhost:5432@evil.net/` ... B exempts it", plus false refusals for quoted, `?` and `)` hosts (A R2 section 3).** Conceded and reproduced (section 3a). A's hybrid boundary has the same flaw one character later: `localhost"@evil.net`, `localhost\@evil.net` and `localhost)@evil.net` are all exempt under it, yet `urllib.parse.urlsplit` gives host `evil.net` for each. The cause is shared: any `@` before the end of the address part makes parsers take the last `@`. Section 3a closes the hole.
7. **Self-raised in Round 1: the gap 2 call `_scan_stream(full)` drops `file_has_secret`'s link branch.** This is resolved by the unanimous C-003 hybrid. `file_has_secret(path, *, urls=False)` keeps its link branch, checks URLs on link text when `urls=True`, and delegates regular files to `_scan_stream(path, urls=urls)`. Gap 2 calls it with `urls=True`.

## 2. Updated assessment

**A, steelman.** A's Round 2 is the most useful new evidence in the debate. It turns gap 1's false-refusal risk from opinion into a count, finds a real bypass, and drops every A position the evidence went against. Its remaining distinct points hold and belong in the merge: the nested-tail entry, the `\.env(\..*)?` correction, the parity test, deterministic reply interception, and rewording line 2433. Its hybrid boundary is better than B's but not yet sound.

**C, steelman.** C's controls (clean, negative, a payload-present check, no evidence write, secret absent from output) are what make every red test prove something. Its reading of the brief on items 9 and 12 is right. Its malformed-tree list is the starting point for section 3b. What I still reject: the single-literal exemption and widening `first_secret`, both of which C has already conceded.

## 3. New evidence

### 3a. Gap 1 claims, checked again independently

**Method.** `git grep -I -n -P` over all tracked files with the exact `_URL_CREDENTIAL_PATTERN` (`scripts/worktree_cleanup.py:2434-2436`), then each line was classified in Python. Nothing tracked changed.

**Result: A reproduced.** 87 matching lines in 56 files; 64 lines refuse; all three regexes (B, A's hybrid, the recommended one below) agree on every repo line. Outside `.dev/` there are 12 matching lines, of which exactly 3 refuse, 1 line each: `scripts/worktree_cleanup.py:2433`, `tests/issue_watch/test_origin_parity.py:55` and `tests/unit/test_ccsession_tag.py:3733`. The other 9 are `example.invalid`, `db.example.test` and similar.

**Recommended exemption** (bytes, `re.IGNORECASE`, appended to `_URL_CREDENTIAL_PATTERN`). Every quantifier is bounded, as the comment at line 2433 requires:

```
(?!(?:localhost|127\.0\.0\.1|\[::1\]
   |(?:[a-z0-9-]{1,63}\.){0,8}[a-z0-9-]{1,63}\.(?:example|invalid|test|localhost)
   |(?:[a-z0-9-]{1,63}\.){0,8}example\.(?:com|net|org))
   (?::\d{1,5})?(?![A-Za-z0-9._~%@:\\-])[^@/?#\s]{0,256}(?:[/?#\s]|$))
```

(Line breaks are for reading only.) In words: a documentation host, an optional port, then a character that cannot continue a host, then no `@` before the address part ends at `/`, `?`, `#`, whitespace or the end of the text.

| Probe | `urlsplit` host | B | A hybrid | Recommended |
|---|---|---|---|---|
| `https://u:pw@localhost:5432@evil.net/` | evil.net | exempt (bypass) | refuse | refuse |
| `https://u:pw@localhost"@evil.net/` | evil.net | refuse | **exempt (bypass)** | refuse |
| `https://u:pw@localhost\@evil.net/` | evil.net | refuse | **exempt (bypass)** | refuse |
| `https://u:pw@localhost)@evil.net/` | evil.net | refuse | **exempt (bypass)** | refuse |
| `"postgres://u:pw@localhost"` | (quoted example) | refuse (false) | exempt | exempt |
| `https://u:pw@localhost?x=1`, `...@localhost#frag` | localhost | refuse (false) | exempt | exempt |
| `(https://u:pw@db.example.test)` | (bracketed example) | refuse (false) | exempt | exempt |
| `postgres://u:pw@LOCALHOST/db`, `...@localhost:5432/db`, `...@[::1]:8080/` | doc host | exempt | exempt | exempt |
| `localhost.evil.net`, `127.0.0.1.evil.net`, `example.com.evil.net`, `localhost@evil.net` | real host | refuse | refuse | refuse |
| `a https://u:pw@localhost/ b https://u:pw@evil.net/` (second credential) | evil.net | refuse | refuse | refuse |
| `{"a":"postgres://u:pw@localhost","b":"x@y.z/"}` | | refuse | exempt | refuse (accepted false refusal) |
| `0.0.0.0`, `127.0.0.2`, `localhost.` | | refuse | refuse | refuse (accepted false refusals) |

All 20 probes give the expected result under the recommended regex. Three crafted long inputs (10 KB to 200 KB) showed no slowdown. That was not a full analysis of slow-input risk. A's rewording of line 2433 to `scheme://user:password@host.example` is adopted: the recommended regex exempts it.

### 3b. Tree-body parser contract (gap 3)

The contract was checked against real SHA-1 and SHA-256 stores in a scratch folder under `/tmp`, made with `hash-object`, `update-index --cacheinfo`, `write-tree` and a tag ref (no commit was made).

- **Input.** For each record whose header is `<oid> <type> <size>` with `type == b"tree"`, the body is `data[start:stop]`. `_batch_objects` provides this, and `_git_object_hit` runs first, so the framing is already proven readable.
- **Entry grammar.** One entry is `mode SP name NUL id`. `mode` is 1 to 6 octal digits (git writes `40000`; older repos may hold `040000`). `name` is one or more bytes with no `/` and no NUL. `id` is raw binary of fixed width. An empty body is a valid empty tree.
- **Id width.** The width is `{40: 20, 64: 32}[len(oid)]`, taken from the record's own header id. Any other length makes the tree unreadable. Observed: a 40-hex header has 20-byte ids and a 64-hex header has 32-byte ids. A 64-hex header over a 20-byte id reads as truncated.
- **Unreadable tree** (raise `ValueError`, refuse with R3.2 naming the folder only). Any of these makes a tree unreadable: no SP before `stop`; a mode that is empty or not octal; no NUL before `stop`; an empty name or a name holding `/`; `nul + 1 + width > stop` (a truncated id). Trailing bytes after the last whole entry fail the next entry's parse, so they need no separate rule (confirmed: `100644 x\0<20 bytes>10` reads as unreadable).
- **Name check.** Every entry is checked, directories (`40000`) and gitlinks (`160000`) included (X-005). The check is `any(SECRET_NAME_RE.search(part) for part in os.fsdecode(name).split("\n"))`. Splitting on newline is required for parity with today. `rev-list --objects` printed entry `id_rsa\nx` as `id_rsa`, so today's line-split loop (2683-2688) refuses it when it is reachable. A whole-name `search` misses it, because `$` without MULTILINE matches only at the end or before a final newline. The reason names the matching **part**, so a reason never carries a raw newline and stays a single path-only line.
- **Placement.** In `scan_nested_repos`, after the `history` loop (line 2692) and before `_scan_git_folder` (2693), on `objects.stdout_bytes`, which has already been read. No new read is made. Output stays under the runner's existing `SAVE_MAX_BYTES` cap: `OutputTooLarge` subclasses `RefusedCommand` (line 162) and is already caught at 2670. Parsing is one linear pass. R3.3 order holds: reachable names keep their existing reason strings.
- **Tests.** The first-hit order follows id order (on SHA-256 it differed from SHA-1), so each fixture holds one secret name. The malformed fixtures cover: 5 junk bytes, no NUL, a non-octal mode, a truncated id, trailing bytes, and a 64-hex header over a 20-byte id. One good `40000 secrets` directory entry must refuse.

## 4. Contested points

| ID | Your final position | Confidence | Concrete wording the merged spec should use |
|---|---|---|---|
| S-003 | HYBRID: B order, commit 6 labelled `fix`, C mutate-then-restore evidence | 70 | One behaviour-preserving commit per extraction, one commit per gap fix; each test's observed red run on 94f406cbd recorded in the PR body. |
| C-007 | HYBRID: B/A item 5 fix + C link controls; item 7 accepted in the `shortcut:` text | 75 | Item 5: refuse secret-named links outside `objects/`; tests keep `objects/` links refused and a benign link accepted. Item 7 accepted in `_unread_git_data`'s shortcut comment. |
| C-008 | B fold to 1024 + C residual + A `shortcut:` comment | 85 | One reader with a 1024-byte tail, tested with a 500-byte JWT segment at a block edge; longer JWTs across a 1 MiB edge are an accepted limit. |
| C-009 | Move to C (accept); `_c_unquote` as a follow-up | 70 | Item 8 accepted: a quoted non-ASCII staged binary path fails closed, naming the path; parser fix listed as a follow-up. |
| C-010 | Move to A/C reply interception + C spy control | 70 | 9a and 9b change one runner reply in the fake; 9c binds with `inspect.signature().bind` plus defaults; an inert positional-reason control proves the spy. |
| C-011 | HYBRID: A wording, shared block verbatim | 70 | Line 654 adds: "`archive` stops only for rules 1 to 5, plus a process inside under `--as`; idle floor and pinning never block a save." |
| X-006 | Move to C (one test) | 70 | One assertion in `tests/commands/test_worktrees_command.py` pins the item 12 sentence; the `RULES_UNDER_AS` block stays verbatim. |
| A-003 | REJECT | 92 | Equivalence is false: check every tree-entry name, folders included, split on newline, with a no-git parity test against the full-path rule. |
| A-007 | QUALIFY (C) | 85 | Every red test asserts its fixture precondition in the test and is observed red on 94f406cbd; claimed git behaviour is not evidence. |

New point for the merge: use the section 3a regex in place of both B's and A's boundaries, and turn its probe table into a parametrized no-git unit test.

### Variant C Advocate

# Round 2: Advocate C, QA rebuttal

## 1. Response to criticisms

- **“C widens `first_secret` to URLs”** (A/B Round 1; reiterated in both Round 2 assessments): conceded. Ordinary saved notes must remain token-only. Use `file_has_secret(path, *, urls=False)` and opt in only for changed tracked binaries; preserve link-text handling.
- **“Gap 1 exemption too narrow”** (A/B Round 1; both Round 2): conceded. Replace the single literal with documentation hosts. B's Round 2 strengthens A's hybrid boundary against another `@` before the address ends. Adopt that refinement with the entire probe table, including its admitted false refusal on adjacent JSON text. Neither inventory nor probes were independently run here.
- **“Changes `_git_object_hit`'s return contract”** (A Round 1; B's strength comparison): conceded. Extract batch iteration without changing the triple returned to existing callers; add a separate tree-name parser.
- **“Skips directory entries”** (A/B Round 1): conceded. Check directories and gitlinks too. B's Round 2 adds newline-bearing names: retain that conservative compatibility check, but test it against reachable-history behavior rather than asserting general basename/full-path equivalence.
- **“Reason strings unspecified”** (A/B Round 1): conceded. Pin `possible secret in <folder>: a secret-named path in its history (<entry>)` and `possible secret in <folder>: a secret-named path in its index (<path>)`; preserve older diagnostic precedence.
- **“Lengthens ... tail ... with no test”** (A/B Round 1): conceded. Add B's longer-than-256-byte crossing-token regression; accept and document the remaining unbounded-pattern limit.
- **“A test that pins prose has low value”** (B Round 1, disputed by A/B Round 2): both now concede the brief requires protection. Keep one focused guide assertion and the existing shared-block parity test.

## 2. Updated assessment

**A, steelman first:** A supplies the correct nested-command confinement, the regex-drift warning and deterministic race isolation. Its Round 2 abandons the unnecessary 64 KiB overlap and quoting-parser expansion. Adopt its diagnostic-preservation order and shortcut comments. Its first host-boundary repair is superseded by B's stronger second-`@` control; do not carry its estimated edit frequency forward as measured user behavior.

**B, steelman first:** B remains the best production mechanism: narrow scanner opt-in, stable object-reader contract and existing-byte tree parsing. Its Round 2 moves to nested registration, deterministic replies, an accepted quoted-path limitation and a guide test. Adopt those changes. The refined exemption is still a deliberate false-positive trade, not proof that documentation-host passwords are harmless; its synthetic probes need runnable regression tests.

## 3. New evidence
### Feasibility

All four failing-first fixtures are feasible by source inspection; none was executed here. Plumbing writes belong only inside temporary test repositories, not the checkout. The existing generic `git_in` helper accepts extra arguments, so no production command permission is needed for fixture construction.

| Gap | Existing fixture evidence | Construction and required plumbing |
|---|---|---|
| 1, patch URL | `prep`, `raw_git`, `refused`: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1638-1693`; staged-restored pattern at 1743-1748 | Add a new main-repository file before `prep` so its URL becomes shared; do not overwrite a filename `prep` itself populates. Edit neighbor/delete URL; cross staged/working with context/removed. No object plumbing. Use a non-documentation host, not C's original `example.invalid`. |
| 2, binary URL | NUL baselines in `prep`, and working/staged-restored token fixture: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1645-1669`, 1923-1935 | Append a password URL to `bin2.dat`; assert binary numstat. No plumbing beyond optional staging. Add block-crossing and clean controls. |
| 3, dangling name | `make_nested`, `scan`, existing unreachable `hash-object` case: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1102-1113`, 1211-1217 | `hash-object -w` on a harmless temporary file; `update-index --add --cacheinfo`; `write-tree`; optionally `commit-tree` without updating refs. Restore the index using `read-tree HEAD`. Assert history/index omit the name and all-object output includes the tree/commit. |
| 4, shared-blob index name | Duplicate-content history fixture: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1240-1252` | `make_nested`; `hash-object` on its committed `a.txt`; `update-index --add --cacheinfo` for `secrets.json`, with no working file. No `write-tree` or `commit-tree`: either would undermine the index-only isolation. Assert index contains both names and old listings hide the secret name. |

Malformed-tree fixtures reuse `Case(..., replies=...)` at `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1479-1497`. They need synthetic batch bytes, not a special Git installation. Include both widths, empty trees, invalid modes, missing separators, truncated IDs and trailing bytes.

`refused` checks the reason and worktree snapshot, not publication: its empty `partial` directory is unrelated to the archive clone. Add explicit clone absence, unchanged evidence refs and secret-free captured stdout/stderr/notes, following `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1153-1162`.

### Traceability

These are planned checks, not existing green results. Rows marked **NO TEST** are explicit acceptances, not omitted fixes.

| Issue Done-when criterion | Merged test or decision | Coverage status |
|---|---|---|
| 1, fix plus failing test | Four-way context/removed and working/staged URL regression; documentation-host and second-credential controls | Proposed red/green |
| 2, fix plus failing test | Unstaged binary URL, staged-restored guard, block-boundary URL and clean binary | Proposed red/green |
| 3, fix plus failing test | Dangling commit and tree name; directory/newline/parity controls; malformed and both-width parser fixtures | Proposed red/green |
| 4, fix plus failing test | Index-only shared blob; clean duplicate; index-read failure/cap; registered-folder confinement | Proposed red/green |
| 5, fixed or reason | Secret-named Git symlink refuses; benign link passes; objects links remain refused | Proposed failing-first fix |
| 6, fixed or reason | 500-byte JWT crossing test demonstrates 256-to-1024 improvement; unbounded residual explicitly accepted | Partial fix; **NO TEST proving completeness** |
| 7, fixed or reason | Accept hostile loose-object shadowing as outside the accidental-secret/object-integrity contract; document residual in shortcut | **NO TEST**, acceptance |
| 8, fixed or reason | Accept quoted binary-path refusal because it prevents publication; parser repair deferred | **NO NEW TEST**, acceptance |
| 9, fixed or reason | Isolate second object-list reply and final HEAD reply; bind spy plus inert positional-reason control; mutation proofs | Proposed tests of existing protections |
| 10, fixed or reason | Accept absent empty paths file: reader treats absence as empty | **NO NEW TEST**, acceptance; existing local-only save coverage at 1791-1821 above |
| 11, fixed or reason | Accept conservative preservation of untracked/tracked generated-ignore state | **NO NEW TEST**, acceptance |
| 12, fixed or reason | Guide assertion distinguishes save from removal; shared block unchanged | Proposed failing-first docs check |
| Required pytest gate | `uv run pytest tests/worktree_cleanup tests/commands` | Not run; record actual skips |
| Required lint gate | `uv run ruff check` | Not run |
| Required formatting gate | `uv run ruff format --check src/ tests/` | Not run |

For item 9, the comparisons really are distinct: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:3147-3151` and 3180-3184. Assert the injected reply was consumed and earlier checks stayed unchanged; otherwise the wrong refusal could make the test pass.

### Regression risk

| Existing test surface and location | Required protection or update |
|---|---|
| `test_the_secret_check_finds_a_token_split_across_read_blocks`, `test_other_token_shapes_are_found`, ordinary-text control: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:482-546` | Keep default `file_has_secret` token-only; add a plain URL-bearing ordinary-note control and the longer crossing-token case. Existing short-token coverage cannot prove the larger tail. |
| `test_a_link_is_scanned_by_its_text_and_a_folder_is_skipped_without_raising`: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1010-1024`; folder `first_secret` regression at 1512-1514; `_scan_stream` block/pipe test at 1517-1529 | Preserve no-follow, dangling-link and non-regular behavior; test `urls=True` on link text separately from the token-only default. |
| Historical-name tests, clean packed-store test, unreadable-list and nested-shape tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1240-1265`, 1288-1302, 1445-1509 | Tree parsing must keep exact historical reasons and packed-store acceptance. Extend failing-command handler, not just its parameter list, for `ls-files`; observe the actual new call beside `indexed-objects`. |
| `test_a_link_under_objects_refuses_the_save` and `test_a_link_outside_objects_is_scanned_by_its_text_only`: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1372-1402` | Keep both existing outcomes while adding the secret-name branch. |
| `test_an_edit_next_to_an_existing_token_fixture_is_not_refused`, marker/header tests, binary deletion/token tests, added-URL tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1841-1935`, 1994-2020 | Context tokens still pass; added `example.invalid` URLs still refuse. The exemption must be context/removal-only. Preserve deleted-binary name-only behavior and staged-restored scanning. |
| `NESTED_READS`, added-flag rejection and registered-folder tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_runner.py:600-613`, 647-700, 729-745 | Add the exact cached-index shape to nested acceptance and worktree rejection. Do not add generic acceptance or widen other `ls-files` forms. |
| Prune test: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_verbs.py:1146-1165` | Replace kwargs-only capture; retain real removal expectations and add the inert positional-reason control. |
| Shared-rules parity: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/commands/test_worktrees_command.py:164-168` | Append clarification outside the shared block; add the focused guide assertion without rewriting the command mirror. |

The hybrid exemption needs additional negative probes for quote/backslash/parenthesis before a second `@`, plus positive quoted, port, query and fragment examples. Keep regex timing claims limited: B reports probes, not a full worst-case analysis.

## 4. Contested points

| ID | Your final position | Confidence 50-99 | Concrete wording the merged spec should use (25 words or fewer) |
|---|---|---:|---|
| S-003 | Move from C's three mandatory slices to B's ordered, reviewable commits | 94 | Separate behavior-preserving extractions from fixes; keep tests beside each fix and record observed red/green results, restoring every mutation before completion. |
| C-007 | A's shortcut location plus C's link controls | 97 | Fix secret-named links outside objects; retain benign-link acceptance and objects-link refusal. Accept crafted-object residuals explicitly in the existing shortcut comment. |
| C-008 | B's improvement test plus C's residual limit | 98 | Share one reader with a 1024-byte tail; test improvement beyond 256 bytes; explicitly accept unbounded-pattern misses rather than claiming completeness. |
| C-009 | Retain C acceptance, now supported by both other advocates | 96 | Accept quoted staged-binary path refusal because it fails closed; record quoting-parser repair as follow-up, not part of this security change. |
| C-010 | A/C deterministic replies and C spy control | 98 | Inject only the target comparison reply; assert consumption and exact refusal. Bind spy arguments with defaults; prove positional capture using an inert callable. |
| C-011 | A's precise blocking language plus C's guide test | 97 | Archive stops for rules 1-5 and a process inside under --as; idle-floor and pinning never block saving. Preserve the shared rules block. |
| X-006 | Retain C focused guide regression | 97 | Add one focused guide test covering both clarification locations; keep the existing shared-block parity assertion unchanged. |
| A-003 | Reject unconditional equivalence; use B's all-entry/newline correction with parity tests | 96 | Check every entry, directories included; test newline-bearing names and .env descendants against existing history behavior, not an assumed basename equivalence. |
| A-007 | Retain C qualification | 99 | Assert each fixture's hidden-name or payload preconditions; require observed failing-first runs on the baseline and passing runs after fixes. |

No tests, Git experiments or model inventory runs were executed here. Accepted long-token, crafted-object and quoted-path limits remain; fixture feasibility is inspected, not demonstrated.

## Round 2.5: Invariant Probe

Full table in invariant-probe.md (23 findings).

# Invariant Probe Results

## Round 2.5 - Fault-Finder Analysis

Scope: the emerging consensus after Round 2 (rounds/round2-advocate-A.md, -B.md, -C.md, convergence-round1.md, ../diff-analysis.md, ../../seed-brief.md), checked against `scripts/worktree_cleanup.py` and `tests/worktree_cleanup/test_archive.py` at this checkout (94f406cbd plus untracked notes). Nothing was run that changes state; git behaviour that was not run here is marked UNVERIFIED by run.

| ID | Category | Assumption | Status | Severity | Evidence |
|---|---|---|---|---|---|
| INV-001 | sufficiency_challenge | Gap 1 is closed by scanning context and removed hunk lines; the `@@` line is only a state switch ("enter at `@@`"). | UNADDRESSED | HIGH | Branch trace: `_added_text` (worktree_cleanup.py:2941-2948) sets `in_hunk` on a line starting `@@` and never reads the rest of it; the consensus iterator copies that rule (round2-advocate-C.md and diff-analysis C-001: "reset at `diff --git`, enter at `@@`"). git writes a function-context text after the second `@@` of each hunk header: by default the nearest earlier line of the old file that starts with a letter, `_` or `$`, up to 80 bytes (xdiff `func_line.buf[80]`; UNVERIFIED by run). `_PATCH_TAIL` (298) and `_DIFF_BASE` (289-291) do not turn it off, and no git option can. So `DATABASE_URL=postgres://app:pw@prod.db/x`, sitting more than 3 lines above an edit, is saved inside `tracked-changes.patch` (written verbatim at 3246-3251) on a line that is neither context, removed nor added, and no scan reads it. A truncated header can also leak part of a password without the `@`, which the URL pattern then misses. No test covers it: the only `@@` test (test_archive.py:1852-1863) has an empty header tail. |
| INV-002 | sufficiency_challenge | Once gaps 1 to 4 are closed, no saved file kind reaches the evidence repo with only a token-shape scan. | UNADDRESSED | HIGH | Enumeration of saved kinds: (a) the patches: tokens on added lines, URLs on all hunk lines after the fix; (b) the bundle: names plus tokens plus URLs (3124-3137); (c) nested `.git` files: name, tokens and URLs (`_scan_git_folder` 2725, `_git_object_hit` 2576-2579); (d) **untracked and ignored saved files, nested working files included**: `first_secret` (3603-3605), which is name plus tokens only (2399-2422); the consensus keeps this on purpose ("`first_secret` ... stays token-only"). So a real-host URL password in a `.dev` note or an ignored config file is copied (3712-3719) or archived (3727) with no URL check. Only variant A records this, as an "out of scope ... follow-up" note (blind/variant-A.md:200); the consensus list does not carry it. The reason for keeping it (X-003: this worktree's seed brief holds `postgres://user:pass@localhost`) no longer holds once the documentation-host exemption exists, because that exemption lets `localhost` through. |
| INV-003 | sufficiency_challenge | The URL policy of gap 1 ("the saved patch republishes HEAD text, so refuse it") is applied to all HEAD text the patch republishes. | UNADDRESSED | MEDIUM | With `--binary` (298), git writes both directions of a binary change. A modified binary file's reverse hunk holds HEAD bytes, and a deleted binary file's reverse `literal` holds the whole HEAD blob (git format; UNVERIFIED by run). The consensus scans only the working-tree file (gap 2, 3036-3041) and the new index blob (`_staged_binary_hit` 3000-3016, new id only, 2993-2996). A deleted binary is never read ("its name is checked, it is never read", 3037). So a shared HEAD binary that holds a real-host URL password is republished in base85, while the same text in a text file refuses under gap 1. The policy is inconsistent and the debate never states this case. |
| INV-004 | collection_boundaries | Gap 4: running the unchanged `SECRET_NAME_RE` over each full `ls-files -z --cached` path gives the same verdict as today's reachable rule. | UNADDRESSED | MEDIUM | `SECRET_NAME_RE` (2316-2320) is anchored with `$`, so the full path `secrets/a.txt` does not match. Today a reachable folder named `secrets` refuses because `rev-list --objects` prints tree paths (2683-2688; diff-analysis X-005), and gap 3's parser checks every directory entry (round2-advocate-B.md 3b). An index-only `secrets/a.txt` (or `x.pem/a.txt`, `credentials/a`) that shares a blob is not refused. The fixture's `update-index --add` also invalidates the cache tree, so `--indexed-objects` does not name the folder either (UNVERIFIED by run). Names that hold a newline behave the same way: `docs\n.env` does not match as a whole (`$` without MULTILINE, and `(^|/)` does not fire after a newline). B applies the newline split only to tree entries, not to index paths, and an index path that holds a newline would also put a raw newline into the reason. |
| INV-005 | sufficiency_challenge | `ls-files --cached` lists every name the index holds. | UNADDRESSED | LOW | It lists cache entries only. The index's resolve-undo extension keeps the path and stage blob ids of a resolved conflict, and `ls-files --cached` does not print them. Whether `rev-list --indexed-objects` (2655-2666) names those blobs, and under which path, is UNVERIFIED. The blobs stay in `objects/` and get a token and URL scan (2678-2682), and gap 3's tree parser still sees the name while the conflict's trees exist. The name hides only after the trees are pruned and the resolve-undo blobs are kept, which is a rare case. Record it as an accepted residual. |
| INV-006 | sufficiency_challenge | A-005 holds: the worktree side has no hole where a shared blob hides a name, so only the nested side needs gap 4. | UNADDRESSED | MEDIUM | `_LOCAL_PATHS_TAIL` (303-306) and `_NESTED_PATHS_TAIL` (338-340) have no `--root`. The runner passes the user's environment and config through (`_env_for` 817-831), so with `log.showRoot=false` `git log` does not list the files of a root commit (git documentation; UNVERIFIED by run). For a local orphan root commit holding `a.txt` and a byte-identical `.env`, `rev-list --objects` names the blob once (comment at 301-302), and the name check at 3126-3128 misses `.env`, which is then saved in the bundle. On the nested side, gap 3's tree parser covers the same case (it checks every tree), but the worktree bundle has no tree parse. |
| INV-007 | interaction_effects | The documentation-host exemption applies only to context and removed lines; added lines keep the plain rule. | UNADDRESSED | MEDIUM | round2-advocate-B.md:27 describes the regex as "appended to `_URL_CREDENTIAL_PATTERN`". That one constant feeds `_URL_CREDENTIAL_BYTES_RE` (2438), which the added-line check (3030), `_scan_stream` (2459, nested `.git` files and the gap 2 binaries), `_git_object_hit` (2578, nested objects, staged binaries, the bundle) and the link-text check (2716) all use. If the regex is added to that constant, `postgres://u:pw@db.example.test` passes every scanner. The added-line tests (test_archive.py:1997-2013) would catch the patch case only. The consensus states the rule for added lines but not for the other three users. |
| INV-008 | count_divergence | The window of context lines that can cause a refusal is 3 lines (A's estimate "within 3 lines of an offender"). | UNADDRESSED | LOW | `_DIFF_BASE` (289-291) pins neither `-U` nor `--inter-hunk-context`, and the user's `diff.context` and `diff.interHunkContext` settings apply through the inherited config (817-831). A wider window raises false refusals only and leaks nothing. A flags it as UNVERIFIED in round2-advocate-A.md:31, and the consensus does not decide it. Pinning `-U3` would change the existing `_PATCH_TAIL` entry, not add a new read shape. |
| INV-009 | state_variables | The hunk iterator's state stays correct across `diff --git` sections and the `GIT binary patch` base85 block. | ADDRESSED | LOW | The state is driven by markers, not counts: reset at `diff --git `, enter at `@@` (2943-2946 and the consensus iterator). A base85 line begins with a length letter A-Z or a-z, so it never starts with `@@`, ` `, `+` or `-`, and a binary section never enters hunk mode. Inside a hunk, every line that comes from file content carries a one-character prefix, so content cannot mimic `diff --git`. With `diff.suppressBlankEmpty` an empty context line has no prefix, but its payload is empty and leaving it out cannot hide a URL. Pinned by test_archive.py:1852-1863. The no-newline marker `\` is skipped (C). |
| INV-010 | state_variables | The bytes scanned for gap 2 are the bytes saved in the patch. | ADDRESSED | LOW | The scan reads the file from disk (3036-3041), while the saved forward base85 comes from the patch read at 3158. The re-read at 3180-3184 refuses when either patch changed, so only an A-to-B-to-A swap during the save escapes. The same holds when numstat (3032) and the patch disagree about whether a file is binary. That is outside the accidental-secret threat model. |
| INV-011 | state_variables | Nested files do not change between the name check, the git scans (now including `ls-files`) and the copy. | ADDRESSED | LOW | Digests are taken before any scan (3596-3599), and the copy is compared with them (3720-3721, 3737-3742), so a change after the digest refuses. `GIT_OPTIONAL_LOCKS=0` (821) stops the read verbs from refreshing an index. The new read is a reader, not a writer. |
| INV-012 | guard_conditions | The new `ls-files` read inherits the cap, refused-command and return-code handling, and its failure test cannot pass vacuously. | ADDRESSED | LOW | `OutputTooLarge` subclasses `RefusedCommand` (162) and is caught at 2670. B's spec puts the read inside that `try` and in the return-code check at 2672-2677 (blind/variant-B.md:109). The existing failure handler (test_archive.py:1449-1451) matches only `--indexed-objects` or `--batch`, so adding `ls-files` to the parametrize alone would fail loudly. C requires extending the handler (round2-advocate-C.md:65). |
| INV-013 | interaction_effects | Malformed and well-formed tree fixtures can both go through `Case(..., replies=...)` with synthetic batch bytes (round2-advocate-C.md:31: "Include both widths, empty trees ..."). | UNADDRESSED | MEDIUM | `make_nested` commits (test_archive.py:1102-1109), so loose objects exist on disk. A synthetic batch reply leaves their ids out of `ids`, and `_scan_git_folder` then refuses through `_unread_git_data` (2612-2614, 2622, 2727) with "git data in .git/objects that git did not read". Any case that expects acceptance (both widths valid, empty tree) therefore fails for an unrelated reason. A refusal case passes only because the tree check sits before `_scan_git_folder` (2693), which makes the test depend on that order. A valid 64-hex reply inside a SHA-1 store is also unrealistic. |
| INV-014 | count_divergence | Tree id width and entry bounds are computed correctly. | ADDRESSED | LOW | Width is `{40: 20, 64: 32}` from the record's own header id (`head[0]`, 2567-2574), and any other length is unreadable. An entry is unreadable when `nul + 1 + width > stop`. An empty body is a valid empty tree, and trailing bytes fail the next entry's parse (round2-advocate-B.md:59-62). The framing is checked first by `_git_object_hit` (2568-2573). |
| INV-015 | count_divergence | A 1024-byte tail is longer than every bounded shape, so a block edge hides only the accepted JWT residual. | ADDRESSED | LOW | The longest URL match is 1+30 (scheme) + 3 + 256 + 1 + 256 + 1 = 548 bytes (2435), which is under 1024. The token shapes at 2325-2330 need only a bounded prefix to match. Two shapes are unbounded: the JWT (2332) and `-----BEGIN [A-Z ]*PRIVATE KEY-----` (2331, `[A-Z ]*`). The consensus states the residual for the JWT only (C-008). The private-key header in real use is under 40 bytes, so naming it in the same `shortcut:` comment is enough. |
| INV-016 | sufficiency_challenge | Gap 3's parser covers a dangling commit whose tree exists only in a pack. | ADDRESSED | LOW | Branch trace: `cat-file --batch-all-objects --batch` (2650-2654) lists the objects of every pack that has an index, plus the loose objects. A pack without a regular `.idx` refuses (2615-2621). An odd loose or pack name refuses (2612-2622). Alternates, `modules` and `worktrees` refuse (2640-2648). Reachable packed objects are already scanned (diff-analysis C-012 cites the clean packed-store test). Unreachable packed trees are UNVERIFIED by run, so a `repack -a -d --keep-unreachable` variant of the dangling fixture is advised. As a side effect, the parser also covers nested root commits hidden by `log.showRoot`, grafts and shallow cut points. |
| INV-017 | interaction_effects | The new tree parser and the shared reader leave the existing early-return order and URL coverage unchanged. | ADDRESSED | LOW | `_git_object_hit` returns at the first content hit (2580), and that refusal comes before any name check (2681-2682). The tree parse runs only on output already proven readable (2679-2680). The shared `_scan_stream(path, *, urls=...)` must keep URL checks on for `_scan_git_folder` (2725). If the default flipped, test_archive.py:1153 (remote URL with a password) and 1329 (URL under `objects/`) would fail. B's contract keeps `_git_object_hit`'s triple (convergence-round1.md S-002). |
| INV-018 | count_divergence | Item 9b can target "the third `rev-parse HEAD`" by counting. | ADDRESSED | LOW | The facts read also runs `rev-parse HEAD` through the runner (1398, text mode), before the three save-time calls (3177, 3148 in `_bundle_local_commits`, 3182). A count that ignores 1398 hits the wrong call. C requires the test to assert that the injected reply was consumed and that the exact refusal appears (round2-advocate-C.md:57), and either check catches a wrong target. |
| INV-019 | guard_conditions | One more read inside an untrusted nested repo is no riskier than the reads made there today (A-004). | ADDRESSED | LOW | `rev-list --indexed-objects` (2655-2666) already reads the nested index, so `ls-files --cached` adds no new kind of index read. The runner passes the user's environment through and the nested repo's own `.git/config` applies (817-831). Whether an index read can start an fsmonitor or other hook stays UNVERIFIED, as recorded (diff-analysis A-004, round1-advocate-B.md:47). |
| INV-020 | sufficiency_challenge | The patch text is stored or echoed nowhere except the two patch files. | ADDRESSED | LOW | Enumeration of what the save writes: patches (3246-3251), `tracked-paths.txt` with names only, each already name-checked at 3023-3027 (3253), the bundle with scanned objects (3254, 3124-3137), `saved-paths.txt` with names only (3751-3757), and `MANIFEST.md` with metadata and checksums only (3492-3531). Refusal reasons carry a path or patch name only (3031, 3041, 3045). The one unscanned exception is inside the patch files themselves (INV-001). |
| INV-021 | count_divergence | The per-entry name check is never looser than the full-path check. | ADDRESSED | LOW | Every full-path match of `SECRET_NAME_RE` (2316-2320) is also a match on some single entry name. A `\.env(\..*)?` match that crosses a slash begins in a component that itself matches `.env.<x>`. The `.*\.(pem\|key\|...)$` branch matches only when the last component ends in that suffix. Directory entries are checked. The parity test and the rejection of the equivalence claim are adopted (round2-advocate-B.md:78, A-003). |
| INV-022 | collection_boundaries | Empty and single-element inputs behave. | ADDRESSED | LOW | An empty object list gives `(None, True, set())` (2563-2582). An empty tree body is valid (B 3b). An empty index gives empty `ls-files` output, so there are no names. An empty patch writes no file (3246-3251), and the iterator does nothing on `b""`. `_binary_paths` skips empty records (2924-2925). A single-entry tree takes the same parse path. |
| INV-023 | guard_conditions | The gap 2 call handles a symlink or a vanished file in the binary list. | ADDRESSED | LOW | A type change can put a link at a binary path. `file_has_secret` keeps its link branch and checks URLs on link text when `urls=True` (consensus; current branch at 2409-2411). A file that disappears between `lexists` (3038) and `lstat` (2409) raises `OSError`, and the save is refused at 3208-3209. |

## Summary

- Total findings: 23
- By status: UNADDRESSED 9 (INV-001 to INV-008, INV-013); ADDRESSED 14
- By severity: HIGH 2 (INV-001, INV-002); MEDIUM 5 (INV-003, INV-004, INV-006, INV-007, INV-013); LOW 16
- Categories covered: state_variables 3, guard_conditions 3, count_divergence 5, collection_boundaries 2, interaction_effects 3, sufficiency_challenge 7

### Proposed amendments

- INV-001 (HIGH): Gap 1 shall also scan the text after the second `@@` of every hunk header in both patches, under the context and removed rule (URL password, documentation-host exemption), with a red test that puts a password URL on a function-context line more than 3 lines above an edit.
- INV-002 (HIGH): The merged spec shall state that untracked and ignored saved files (and nested working files) get no URL-password check. It shall either add the URL check with the documentation-host exemption to `first_secret`, with the seed brief kept as a clean control, or record this as an accepted residual with a follow-up issue.
- INV-003 (MEDIUM): The spec shall decide whether HEAD-side binary content in the patches (the reverse hunk of a changed binary, the full literal of a deleted binary) gets the context and removed URL rule, through `cat-file --batch` on the `index <old>..` ids (an existing read shape). If not, it shall record the inconsistency as an accepted residual.
- INV-004 (MEDIUM): Gap 4 shall check every `/`-separated component of each index path and each newline-separated part of it, the same rule as tree entries, and the reason shall name the matching part. Add tests for an index-only `secrets/a.txt` and a newline-bearing name.
- INV-006 (MEDIUM): Add `--root` to `_LOCAL_PATHS_TAIL` and `_NESTED_PATHS_TAIL` (same tuples, no new shape), or list as a follow-up that a local orphan root commit under `log.showRoot=false` can hide a byte-identical secret-named path, and correct A-005 to match.
- INV-007 (MEDIUM): Compile the exemption as a separate pattern used only by the context and removed scan, leave `_URL_CREDENTIAL_PATTERN` and `_URL_CREDENTIAL_BYTES_RE` unchanged, and add one test showing that a documentation-host password in a nested `.git` file or a staged binary still refuses.
- INV-013 (MEDIUM): Accepting parser cases (both id widths, empty tree, `40000` directory) shall be no-git unit tests of the parser. `Case(..., replies=...)` shall be used only for refusal cases, and each shall assert the exact tree reason.
- INV-005 and INV-008 are LOW: record resolve-undo names as an accepted residual and keep the `diff.context` caveat in the risk list. No amendment is required.

## Round 3: Invariant Resolution

### Variant A Advocate

# Round 3: advocate for variant A (architect), invariant resolution

## Verification of the findings

All line numbers are `scripts/worktree_cleanup.py` at this checkout unless a test file is named. Read-only commands only; nothing tracked changed.

- **INV-001: confirmed.** `_added_text` sets `in_hunk` on any line starting `@@` and never reads the rest of it (2945-2946). `_PATCH_TAIL` (298) and `_DIFF_BASE` (289-291) carry nothing that drops the function-context text. The only `@@` test has an empty tail (`tests/worktree_cleanup/test_archive.py:1863`). The orchestrator verified that git writes the text. The 80-byte cut is UNVERIFIED by run.
- **INV-002: confirmed, and narrower than stated.** The save copies only `untracked_dev` and `ignored_dev` (3565-3574), and the state reader fills those only for paths whose first part is `.dev` or `.superclaude` (1280-1287). `first_secret` (2425-2430) calls `file_has_secret` (2403-2422), which checks tokens only. So every file this finding covers is under `.dev/` or `.superclaude/`.
- **INV-003: confirmed.** `--binary` is in `_PATCH_TAIL` (298). A deleted working-tree binary is never read (3036-3041), a staged deletion is skipped (3010-3013), and `_new_blob_ids` keeps only the new id (2994-2996). That the reverse `literal` holds the whole HEAD blob comes from the git patch format and is UNVERIFIED by run.
- **INV-004: confirmed.** `SECRET_NAME_RE` (2316-2320) ends in `$` with no MULTILINE flag, so `secrets/a.txt` matches no branch. The same full-path rule already applies to changed tracked paths (3026) and saved `.dev` files (2428). That is older behaviour, outside gap 4, and not reopened here.
- **INV-006: confirmed as a conditional hole; the probe's example is wrong.** Neither tail has `--root` (303-306, 338-340), and `_env_for` passes the user's environment through (817-831), so user git config applies. `log.showRoot` defaults to true (git documentation, from memory), so only a user who sets it to false is exposed. The example fails as written: `rev-list --objects` walks tree entries in name order, and `.env` sorts before `a.txt`, so the shared blob gets the name `.env` and is refused at 3126-3128. A red fixture has to pair the benign file with a secret name that sorts after it (`a.txt` plus `secrets.json`).
- **INV-007: confirmed.** The single constant `_URL_CREDENTIAL_PATTERN` (2434-2438) feeds 2459, 2578, 2716 and 3030. B's Round 2 says the exemption is "appended to `_URL_CREDENTIAL_PATTERN`" (`round2-advocate-B.md:27`).
- **INV-013: confirmed.** `make_nested` makes a commit (`test_archive.py:1102-1109`), so loose objects exist. A synthetic `--batch-all-objects` reply leaves their ids out of `ids`, so `_unread_git_data` (2612-2614, 2622) refuses at 2727. That refusal comes after the planned tree check (2693) but before any case could be accepted.

## Stances

| ID | Stance | Confidence | Concrete wording for the merged spec (30 words or fewer) |
|---|---|---|---|
| INV-001 | ADOPT-MODIFIED | 80 | Scan the text after the second `@@` of every hunk header in both patches under the context rule. A tail at git's cut length that ends inside URL userinfo also refuses. |
| INV-002 | ACCEPT-AS-RESIDUAL | 75 | Saved `.dev` and `.superclaude` files get name and token checks only, with no URL-password check. Record this in a `shortcut:` comment on `first_secret` and file a follow-up issue. |
| INV-003 | ADOPT-MODIFIED | 65 | For each binary section, scan the old blob from `index <old>..` under the context rule, read through the existing `cat-file --batch`. An all-zero id is skipped. |
| INV-004 | ADOPT | 85 | Gap 4 checks every part of each `ls-files -z --cached` path, split on `/` and newline. The tree parser shares the helper, and the reason names only the matching part. |
| INV-006 | ADOPT-MODIFIED | 75 | Add `--root` to `_LOCAL_PATHS_TAIL` only, updating its pinned shape in `test_runner.py`. The nested side is covered by gap 3's tree parser. Correct A-005 for `log.showRoot=false`. |
| INV-007 | ADOPT | 92 | Leave `_URL_CREDENTIAL_PATTERN` unchanged. Compile the exemption as a separate context-only pattern, used only for context lines, removed lines, header tails and old binary blobs. |
| INV-013 | ADOPT | 90 | Test the accepting parser cases (both id widths, empty tree, `40000` entry) as no-git unit tests. Use `Case(replies=...)` only for refusals, and assert the exact tree reason. |

Reasons for the modifications:

- **INV-001.** A truncated tail can hold `scheme://user:` plus part of the password with no `@` (the cut is UNVERIFIED by run). Applying the no-`@` rule to every tail would falsely refuse ordinary lines such as `REDIS = "redis://cache:6379"`. So the rule applies only at the cut length, which the red test measures.
- **Why INV-001 does not strip the tails.** Rewriting the saved patch to remove the tails would close the hole with no false refusals. It would also change the saved bytes that the removal step checks against `patch_digests` (3850, 4130), which is outside the save step. Rejected for scope.
- **INV-003.** Without this change the merged policy refuses a real-host password on a HEAD text line but republishes the same text inside a deleted HEAD binary, and that inconsistency is what invites the next gap report. The change adds roughly ten lines: `_new_blob_ids` also returns the old ids, and `_git_object_hit` takes the URL pattern as a keyword that keeps its current default. It needs no new read shape. Confidence is lower because a large deleted binary now counts against the read cap.
- **INV-006.** On the nested side, a `--root` test cannot fail without the change once gap 3 parses every tree, so that half would break the rule that every new rule has a red test.

## INV-002 decision and evidence

- **"Add it except under `.dev/`" is the same as not adding it.** Every saved file sits under `.dev/` or `.superclaude/` (1280-1287, 3565-3574).
- **Measurement method.** Read-only. In each of the 27 worktrees under `/home/coder/workspaces/worktrees/IronClaude/`, `git --no-optional-locks ls-files -z --others [--ignored] --exclude-standard -- .dev .superclaude` listed the candidate files, leaving out `__pycache__`, `node_modules` and `.venv`. `grep -P -I` then searched them with the exact pattern at 2435 and a lookahead that skips documentation hosts.
- **Result.** 6,269 candidate files (one worktree capped at 5,000). 18 files in 3 worktrees hold a non-documentation URL password: `issue-1168` 5 of 29, `issue-881` 12 of 33, and `Coordinator` 1 (its content was not read or classified). The 5 files here are this debate's own notes (probe hosts such as `db.corp.internal`, `evil.net` and `prod.db`).
- **Ignored files outside `.dev/` are never saved.** This worktree has 2,199 of them, mostly `.venv`.
- **Cost of adding the check.** Today it would refuse `archive` and `retire` for 3 of 27 worktrees (11%). At least 2 of those are the worktrees doing this scanner work, and a refusal blocks removal. Gap 1's cost was about 0.13% of lines, and only for uncommitted edits.
- **The probe's argument holds only for the seed brief.** The seed brief's `localhost` example now passes, but every measured hit names a real-looking host.
- **Decision.** Accept this as a residual risk, stated in the spec and in a `shortcut:` comment. File a follow-up issue to choose between refusing, warning and a per-note allow marker. The residual: a real password pasted into a `.dev` note is copied to the evidence repo.

## Test impact

- **INV-001:** a red test with a real-host password URL on a letter-initial line at least 4 lines above an edit; its precondition asserts the URL appears only in a header tail. A second red test covers a truncated tail and asserts the observed tail length. A control shows a documentation-host tail passes.
- **INV-003:** red tests for a deleted committed binary whose HEAD blob holds a real-host URL password, in a working-tree variant and a staged variant. Controls show a clean deleted binary and a documentation-host binary pass.
- **INV-004:** a red test for a nested index-only `secrets/a.txt` that shares `a.txt`'s blob. A second test shows a newline-bearing index name refuses with a single-line reason.
- **INV-006:** a red test with a local orphan root commit holding `a.txt` and a byte-identical `secrets.json`, with `log.showRoot=false` set in the repo config. Its precondition asserts that `rev-list` names the blob `a.txt` only. The `test_runner.py` shape lists are updated.
- **INV-007:** tests show that a documentation-host password in a nested `.git` file, and in a staged binary, still refuses. The existing added-line `example.invalid` tests stay red if the change is reverted.
- **INV-013:** the parser's accepting cases move to no-git unit tests. No behaviour test is added.
- **INV-002:** none, since it is accepted as a residual and goes to the follow-up issue.

### Variant B Advocate

# Round 3: advocate for variant B (refactorer), invariant resolution

## Verification of the findings and of A's claims

Line numbers are `scripts/worktree_cleanup.py` at this checkout unless a test file is named. Only reads, `sed -n`, grep and `git grep` were run; nothing changed.

- **INV-001: confirmed.** `_added_text` switches `in_hunk` on any `@@` line and never reads the rest of it (2945-2946); `_PATCH_TAIL` (298) and `_DIFF_BASE` (289-291) cannot turn the header text off. The orchestrator verified that git writes the text. The 80-byte cut is UNVERIFIED by run. I did not re-read the `@@` test A cites (test_archive.py:1863).
- **INV-002: confirmed, and A's narrowing is correct.** The state reader puts a path in `untracked_dev`/`ignored_dev` only when its first part is `.dev` or `.superclaude` (1280-1287), and the save takes only those two lists (3565-3574); nested working files come from `expand_nested` over the same lists (3582-3583). `file_has_secret` checks tokens only (2403-2422). A's 27-worktree measurement was not re-run by me (UNVERIFIED here).
- **INV-003: confirmed, narrower than stated, and A's design does not do what A's wording says.** Narrower: a HEAD blob introduced by an unpushed commit is already listed by `_local_objects` and read through `_object_hit` with tokens and the plain URL rule (3124-3137), so the unscanned case is a HEAD binary already reachable from a remote, republished into the evidence repo. Gap 1's adopted republication policy counts that as an exposure, so the inconsistency is real. A's flaw: a URL-pattern keyword on `_git_object_hit` leaves the token loop (2576-2578) running, so the old blob gets tokens plus the URL rule, not "the context rule" (which allows tokens: diff-analysis line 115). Either tokens stay on (stricter, which plain reuse already gives) or a second keyword is needed. Measured cost of the stricter reading: `git grep -P` with the token and URL-password shapes printed no `Binary file ... matches` line over all tracked files, so no tracked binary here would newly refuse.
- **INV-004: confirmed.** `SECRET_NAME_RE` ends `)$` with no MULTILINE (2316-2320), so `secrets/a.txt` matches nothing, while the reachable side refuses the folder through the tree path `rev-list --objects` prints (2683-2688).
- **INV-006: confirmed as a conditional hole; A's correction of the example is correct.** Neither tail has `--root` (303-306, 338-340). `.env` (0x2E) sorts before `a.txt` (0x61) in a tree, so the blob is first named `.env` and refused at 3126-3128; the red fixture needs a later-sorting secret name (`secrets.json`). Two limits A did not state: it needs `log.showRoot=false` (default true per git documentation, from memory) and a root commit not reachable from a remote (`HEAD --not --remotes`, 303-306), that is an orphan branch or a repo with no remote history.
- **INV-007: confirmed; the defect is my own Round 2 wording** (`round2-advocate-B.md:27`, "appended to `_URL_CREDENTIAL_PATTERN`"). That constant (2434-2438) feeds 2459, 2578, 2716 and 3030. Conceded.
- **INV-013: confirmed.** `make_nested` commits (test_archive.py:1102-1109), and a `replies` handler replaces the whole batch output (1479-1497), so loose objects missing from `ids` refuse through `_unread_git_data` (2612-2614, 2622) at 2727.

## Stances

| ID | Stance | Confidence | Concrete wording for the merged spec (30 words or fewer) |
|---|---|---|---|
| INV-001 | ADOPT-MODIFIED | 75 | The gap 1 iterator's `@@` branch also yields the text after the second `@@` under the context rule. A tail at git's measured cut length ending inside URL userinfo refuses. |
| INV-002 | ACCEPT-AS-RESIDUAL | 80 | Saved `.dev` and `.superclaude` files get name and token checks only, no URL-password check: recorded in a `shortcut:` comment on `first_secret`, with a follow-up issue. |
| INV-003 | ADOPT-MODIFIED | 60 | `_new_blob_ids` returns old and new ids for both patches; old ids of binary paths join the existing `_object_hit` call unchanged (tokens plus plain URL rule). All-zero ids skipped. |
| INV-004 | ADOPT | 85 | One helper checks each part of a name split on `/` and newline; gap 4's `ls-files` paths and the tree parser both use it; the reason names the matching part. |
| INV-006 | ADOPT-MODIFIED | 75 | Add `--root` to `_LOCAL_PATHS_TAIL` only and its pinned list in `test_runner.py`. Gap 3's tree parser covers the nested side. A-005 corrected for `log.showRoot=false`. |
| INV-007 | ADOPT | 92 | `_URL_CREDENTIAL_PATTERN` stays unchanged. The exemption is a separate compiled pattern used only by the gap 1 iterator (context lines, removed lines, header tails). |
| INV-013 | ADOPT-MODIFIED | 88 | Every tree-parser case, accepting and malformed, is a no-git unit test of the parser. The real-git dangling fixture is the only integration test; no `Case(replies=...)` tree cases. |

Reasons, read through smallest diff and lowest risk:

- **INV-001.** The smallest closure needs no new function: the consensus iterator already has an `@@` branch, and yielding `line.split(b"@@", 2)[2]` there sends the tail through the same context scanner. The `@@ -a,b +c,d @@ ` prefix cannot start a URL or token match (a scheme needs a letter before `://`; userinfo excludes spaces). The truncated-tail rule is the stricter option and I adopt it anyway: a cut tail can publish 40 or more bytes of a long generated password with no `@`, which is a real partial leak. It is one anchored pattern applied only at the measured cut length, so `REDIS = "redis://cache:6379"` in a short tail still passes. Stripping tails from the saved patch is rejected: it mutates evidence bytes.
- **INV-002.** Adding the URL check means a `urls=True` call in `first_secret` (one token), but A measured 3 of 27 worktrees refusing, and the brief's false-refusal constraint (seed-brief line 34) weighs against a rule that blocks removal for notes about this very scanner. The residual is honest and the follow-up issue holds the policy choice.
- **INV-003.** Plain reuse is the smallest closure: about 5 changed lines in `_new_blob_ids` and `_scan_tracked`, no new keyword, no new read shape (`cat-file --batch` is `_CAT_FILE_TAIL`). It is stricter than the text context rule (tokens refuse), which I accept because no tracked binary here matches and a refusal keeps the worktree. Lower confidence because a large, highly compressible deleted binary may now hit the read cap and refuse (fails closed).
- **INV-004.** The helper is shared with the tree parser that Round 2 already specified (B section 3b), so this adds a caller, not a function.
- **INV-006.** One token in production. Adding it to `_NESTED_PATHS_TAIL` too would add a shape change with no red test, since the tree parser already refuses that case.
- **INV-013.** Pure-function tests are smaller and faster than `Case` fixtures and cannot depend on the order of the tree check and `_scan_git_folder` (2693), which is the order dependence the probe names.

## Diff budget

Estimates for the whole merged design (Round 2 consensus plus my stances above), not measured diffs.

| Item | Round 2 consensus | Added by Round 3 (my stances) | Total |
|---|---|---|---|
| New functions | 3: hunk-payload iterator, shared batch-object reader, tree-entry parser | 1: per-part name helper (shared by tree parser and `ls-files`) | 4 |
| New keywords on existing functions | 2: `file_has_secret(urls=)`, `_scan_stream(urls=)` | 0 (INV-003 reuses `_object_hit` unchanged; A's design adds 1 or 2) | 2 |
| New module constants | 1: exemption regex | 1: truncated-tail pattern; INV-007 makes the exemption its own compiled pattern (no extra count) | 2 |
| New git read shapes | 1: nested `ls-files -z --cached` | 0 new; 1 changed: `_LOCAL_PATHS_TAIL` gains `--root` | 1 new, 1 changed |
| New tests (red plus controls) | about 16 (four gaps, items 5, 6, 9, 12, probe table) | about 9 (list below) | about 25 |

## Test impact

- **INV-001:** one red test with a real-host password URL on a letter-initial line at least 4 lines above an edit (precondition: the URL appears only in a header tail); one red test for a cut tail that asserts the observed tail length; one control with a documentation-host tail.
- **INV-003:** one red test for a deleted committed binary whose HEAD blob holds a real-host URL password, parametrized over working-tree and staged deletion (the HEAD commit must be reachable from the remote, else the bundle scan refuses first); one clean deleted-binary control.
- **INV-004:** one red test for a nested index-only `secrets/a.txt` sharing `a.txt`'s blob (precondition: `rev-list` and `log` omit the name); one newline-name case added to the existing parametrized parser unit test, asserting a single-line reason.
- **INV-006:** one red test: local orphan root commit with `a.txt` and byte-identical `secrets.json`, `log.showRoot=false` in the repo config, precondition that `rev-list` names the blob `a.txt` only. Fixture feasibility of an orphan HEAD through `archive` is UNVERIFIED. `test_runner.py:576-587` and the bad-flag entry at 663-675 gain `--root`.
- **INV-007:** one test parametrized over a nested `.git` file and a staged binary, each holding a documentation-host password, both refusing. Existing added-line `example.invalid` tests stay as they are.
- **INV-013:** no new behaviour test; the planned `Case(replies=...)` tree cases become parser unit tests.
- **INV-002:** none; the residual goes to the follow-up issue.

### Variant C Advocate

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

## Scoring Matrix

Winner = the variant whose approach prevails in the merged resolution (convergence-round2.md and the Round 3 stances); HYBRID names the parts. Confidence follows the debate rules: no 100% unless every advocate explicitly conceded; unanimous and strong evidence 90-99%; majority 70-89%.

| Diff point | Winner | Confidence | Evidence summary |
|---|---|---|---|
| S-001 | HYBRID A (requirement IDs) + B (verified-fact list) | 85% | All three accepted both parts; C adds controls |
| S-002 | B | 88% | Separate behaviour-preserving extractions; C and A conceded the return contract of `_git_object_hit` |
| S-003 | B | 88% | B's gap-ordered commits; commit 6 relabelled as a fix; C moved from 3 slices to B |
| S-004 | B + A (`--remotes` freshness caveat) | 85% | Follow-up list plus the caveat |
| C-001 | B | 92% | URL-only refusal on context/removed lines; A abandoned "already covered" after quantifying the cost |
| C-002 | B | 92% | Documentation-host exemption, token-only `first_secret`; regex refined in Round 2 |
| C-003 | B | 92% | Binary loop calls the shared scanner; `urls=` keyword; link branch kept |
| C-004 | B | 90% | Tree parser over the existing batch bytes, every entry checked; A parity test and C malformed fixtures added |
| C-005 | A = B | 85% | Identical `ls-files -z --cached` check; only ordering differed |
| C-006 | A (C equal) | 92% | Nested-only entry; B withdrew its "no new shape" line |
| C-007 | A | 88% | Item 5 fix with C's controls; item 7 in the `shortcut:` text |
| C-008 | B | 90% | One reader, 1024 tail, residual stated; A moved off the 64 KiB overlap |
| C-009 | C | 85% | Item 8 accepted (fails closed), parser repair a follow-up; A moved to C |
| C-010 | A / C | 85% | Deterministic reply interception, spy bound by signature plus an inert-callable control; B moved |
| C-011 | A wording + C test | 85% | Exact blocking wording with the shared block verbatim, one guide test |
| C-012 | HYBRID B + C + A | 92% | Self-proving preconditions, controls, parity test |
| X-001 | B | 88% | Refusing a republished URL; A's "shared text" premise dropped after cost data (0.13% of lines) |
| X-002 | B (C equal) | 95% | The brief requires a failing-first test for gap 1; A conceded |
| X-003 | B (A equal) | 96% | `first_secret` stays token-only; C conceded |
| X-004 | A (C equal) | 96% | Lines 541-546 confine nested tails; B conceded |
| X-005 | B | 96% | Every entry name checked, directories included; A and C conceded |
| X-006 | C | 85% | One focused guide test; A and B moved |
| A-001 | QUALIFY (all) | 90% | Tokens stay added-only as a stated trade |
| A-002 | ACCEPT (all) | 92% | |
| A-003 | REJECT (all) | 94% | Equivalence false; check every entry, split on newline |
| A-004 | QUALIFY (all) | 90% | Stays UNVERIFIED |
| A-005 | ACCEPT then corrected by INV-006 | 80% | Worktree side has a conditional hole under `log.showRoot=false` |
| A-006 | QUALIFY (all) | 90% | Pre-existing assumption; follow-up |
| A-007 | QUALIFY (all) | 92% | In-test precondition asserts plus observed red runs |

Points won (approach adopted as the lead): B 14 (S-002, S-003, S-004, C-001, C-002, C-003, C-004, C-008, X-001, X-002, X-003, X-005, plus C-005 and C-012 shared), A 4 (C-006, C-007, X-004, plus shared C-005), C 3 (C-009, X-006, plus shared C-012); hybrids S-001, C-010, C-011.

## Convergence Assessment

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

# Convergence tracking after Round 2

Source: the "Contested points" tables of `round2-advocate-A.md`, `round2-advocate-B.md`, `round2-advocate-C.md`. The 20 points that were already unanimous after Round 1 were not re-opened and no Round 2 text moved them (A and B restated C-003, C-006, X-003, X-004, X-005 and A-001, A-002, A-004, A-005, A-006 as settled; B's section 3b adds precision to C-004 without changing it).

| Point | A (R2) | B (R2) | C (R2) | Unanimous now | Merged resolution |
|---|---|---|---|---|---|
| S-003 | B order, commit 6 labelled fix, C mutate-restore | same | moves to B's ordered commits | yes | one behaviour-preserving commit per extraction, one commit per gap fix, red run recorded in the PR body |
| C-007 | item 5 fix + C link controls, item 7 in the `shortcut:` text | same | same | yes | item 5 FIX with controls; item 7 accepted in `_unread_git_data`'s shortcut comment |
| C-008 | moves to B fold + residual | B fold + residual | same | yes | one reader, 1024-byte tail, 500-byte JWT test, longer tokens an accepted limit |
| C-009 | moves to C (accept) | moves to C | C | yes | item 8 accepted (fails closed); `_c_unquote` a follow-up |
| C-010 | A/C reply interception + C spy control | moves to A/C | same | yes | deterministic reply interception for 9a and 9b; bound spy plus inert-callable control |
| C-011 | A wording + verbatim block + C test | A wording, verbatim | same | yes | "`archive` stops only for rules 1 to 5, plus a process inside under `--as`; ..." |
| X-006 | moves to C (one test) | moves to C | C | yes | one assertion in `tests/commands/test_worktrees_command.py` |
| A-003 | REJECT | REJECT | REJECT | yes | check every entry, split on newline, parity test |
| A-007 | QUALIFY | QUALIFY | QUALIFY | yes | in-test precondition asserts plus observed red runs |

New merged decisions from Round 2 (not diff points, carried into scoring and the merge): the gap 1 exemption regex of `round2-advocate-B.md` section 3a with its probe table as a no-git test; reword `scripts/worktree_cleanup.py:2433` to a documentation host; the tree-parser contract of B section 3b; commit 6 is a fix; the C feasibility, traceability and regression tables.

Result: 29 of 29 points unanimous (100%) after Round 2; 100% after Round 1 by the majority rule. Threshold 0.75 held in two consecutive rounds and all three taxonomy levels are covered, so Round 3 is skipped (log: "Round 3 skipped: convergence 100% >= 75%"). Status before the invariant gate: CONVERGED.

- Round 3 convergence gate: after Round 3 every invariant finding has a recorded stance; INV-001, INV-004, INV-007 adopted; INV-003, INV-006, INV-013 adopted with modifications; INV-002 accepted as a residual with a follow-up; no HIGH item remains unaddressed. Status: CONVERGED.
