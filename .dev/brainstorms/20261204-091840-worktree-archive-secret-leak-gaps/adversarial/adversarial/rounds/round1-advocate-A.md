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
