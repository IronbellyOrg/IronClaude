---
round: 1
advocate: variant-2 (sonnet, analyzer)
issue: 1456
---

# Round 1 advocate for Variant 2 (analyzer)

## Position summary

V2 is the best-evidenced and the smallest-footprint design: it found the test pins that break the other two (the 100-line `closeout.md`), it priced what a precedent can actually save, and it keeps a single source of truth. But I checked the one fact that decides coverage, and V2 loses on it: issue #926, the issue's own motivating example, was closed by the merge of PR #947 and carries no closeout marker, so V2's writer would never record it. The right outcome is V2's skeleton plus V1's write-after-auto-close and derived named entries.

Facts I checked this round (read-only): `gh pr view 947` shows base `integration`, merged, `closingIssuesReferences` = [926]. `gh issue view 926` shows CLOSED, COMPLETED, 2 comments, 0 containing `sc:closeout`. Of the last 40 merged PRs, 40 target `integration` and 13 carry a closing reference. `closeout.md` has exactly 100 lines (`tests/commands/test_closeout_command.py:116`). `settle.sh` lines 860-867 return `already_final how=already_closed` before any marker or verdict lookup. `scan_marker` (lines 383-409) filters by association and then calls `perm_lookup`. The diff analysis S-001 is out of date: V1 on disk now has Risks, Owner decisions and Assumptions filled in (no TODO text).

## Steelman of Variant 1

V1 is the only design that fits how this fork really closes issues. It reads the default branch correctly (`integration`), so it sees that a `Fixes #N` merge closes the issue before closeout runs, and it adds a write path for that case (R4, using the audit's `clear how=done`, which exists in `templates/result.md:12`). It splits truth (comment on GitHub) from speed (a rebuildable cache), so lookup cost stays flat as history grows. It derives an entry for a named older issue from GitHub facts (`closingIssuesReferences`, timeline), which is exactly the #926 case the issue was filed about. Its test table has a "fails without the feature because" column that makes REQ-1456007 checkable, and it raises the second-comment question to the owner as a real decision (Owner decision 2), which V2 and V3 skip.

## Steelman of Variant 3

V3 treats the registry as a hostile-input and partial-failure problem, which is where the real defects hide. It holds: an author must currently be allowed to close the issue (same bar as `scan_marker`), a key of (repo, issue, PR) with `already_present` versus `conflict`, a read-back of the whole payload, an uncertain POST never retried blindly, an incomplete scan returns `unavailable` and never `none`, a 48 KiB cap with secret-text refusal, and registry metadata in a separate optional verdict section so a bad entry can never invalidate a done verdict. It also refuses to claim a worker saving from a hand-made fixture, which is the honest reading of "measured from a recorded spawn list".

## Strengths claimed

1. Root-cause pricing (C-020, U-007). I recomputed V2's sums: IronClaude 480,770, Coder 294,396, total 775,166; flag + body + accuracy = 275,802 = 57.4% of IronClaude and 35.6% of the total. Only V2 shows which workers a precedent can reach and that the judge (109,636) is out of reach under rule 2. V1 and V3 state a saving without this bound.
2. Test pins found, not assumed (C-011, U-008). `closeout.md` is exactly 100 lines and the Will bullets must equal the skill's (`test_closeout_command.py:116, 146-148`). V1 adds a Will Do bullet to the command (Files table, `commands/closeout.md` row) and so breaks line 116 as written. V2 merges the text into an existing bullet.
3. Correct stale-check base (C-007, X-006, U-011). Claim's merged-PR list is `merged:>=<createdAt>` (`refs/claim.md:30`), so a precedent that merged before the new issue is never in it. V2 and V1 both see this; V2 also checks against `origin/<B>` in claim (after the lookup worker's fetch) and lists files changed since the merge commit.
4. One source of truth (C-004). V2 keeps no cache. V1's cache is a second state that differs per machine and per refresh success ("a failed refresh uses the cache"), so the same request can give different precedents on two machines, and a worker-count test cannot be reproduced.
5. Minimal change to create (C-008, C-013). Waves 1, 1a and 1b untouched, one `Precedent:` line appended the way create.md line 88 appends `Merge order:`, no agent file edited. V3 edits three agent files that the brief puts out of scope; V1 skips Wave 2 validation and the deep adversarial step.
6. Cross test between the bash writer and the Python reader (U-010), so the two validators cannot drift.

## Weaknesses identified in the other variants

1. V1 breaks the 100-line pin (see strength 2). Mitigation exists (merge into a bullet) but V1 does not state it, and V1 lists `commands/closeout.md` as changed with "the same Will Do bullet".
2. V1 R14 skips the Wave 2 validation worker (standard) or the variant worker and the adversarial step (deep) when flags equal the precedent. That weakens a depth guarantee that nobody asked to weaken, and it is not on V1's Owner decisions list. The brief only fixes the judge as untouchable; the validation worker still catches a wrong user flag.
3. V1 couples closeout to a file in another skill (`sc-issue-protocol/data/precedent-kinds.json`), and V1's own Risks row admits the plugin mirror has no `sc-issue-protocol`, so every entry written from there gets kind `other`. The failure is silent degradation.
4. V1's cache has no stated atomic-write or lock rule (inference from absence in the Registry form section) and relies on A2, which V1 marks UNVERIFIED (comment moves `updated_at`).
5. V3 puts the parser in the closeout skill and makes the issue skill resolve the installed closeout copy; if closeout is not installed, lookup says `unavailable` (V3's own Risks). The reader should live with its only caller.
6. V3 rejects a fixture as proof of the saving and offers no CI test for the saving, so REQ-1456007 ("each step has a test") has no automatic test for REQ-1456004. V2 and V1 split it: pure counter in CI, live run as evidence.
7. V3 "conflict" state disables a key forever on two different valid payloads, with no repair path except manual comment deletion; V1's "newest valid wins" is easier to correct.
8. V3's combined flag + body worker removes the independent flag choice before the body is drafted, and saves one worker, the same one V2 saves with no agent edit.

## Concessions

- C-002, X-001, X-005, C-006: V2 loses. #926 itself (closed by merge, no closeout marker) would get no entry, no derived entry and so `no precedent for #926`. About one third of recent merges (13 of 40) carry a closing reference; on those the issue is already closed when closeout runs, so V2 records nothing. V2 called this a "known gap, UNVERIFIED how common": it is now measured, and it is the motivating case.
- V2's own Risks mitigation ("run by hand for a closed issue only if its done marker exists") does nothing for exactly the issues that lack the marker.
- C-005: V2's `--max-pages 30` returns partial entries with `scan: truncated`; V3's `unavailable` rule is stricter and better. V1's cursor cache is the only one that scales.
- C-017 and A-007: V2's association-only filter is weaker than the `perm_lookup` that `scan_marker` already applies. V3's bar is right.
- C-015: V3's repeat and conflict handling is more complete than V2's "second run prints `already_there`".
- C-014: V2's free `kind` slug can drift ("model-swap" against "model-change") and lower the match rank; V2 has no controlled vocabulary.
- Omission: V2 does not raise the second-comment question to the owner (A-001 below).

## Shared assumptions

- A-001: QUALIFY. A second marked comment breaks no rule: it is not a commit or a repository file, `gh issue comment` is the one write the tests allow, and `post_note` already does it. But it adds structured text and notification noise to every solved issue, the cost the brief charged to the label option, so the owner should be told (V1's Owner decision 2 does this; V2 should).
- A-004: QUALIFY. One entry per PR is fine for v1, but the reader needs a rule for an issue with two PRs. V2 returns every entry; V1's "newest valid wins" would drop the first PR's files. Use: union the files of valid entries of one issue, each tagged with its PR.
- A-005: REJECT. Depending on closeout coverage is not acceptable: #926 has no marker, and one third of merges close their issue first. Cold start needs V1's derived named entry, and the writer needs V1's write-after-auto-close path.
- A-007: QUALIFY. Association is a prefilter, not a trust test: `scan_marker` also calls `perm_lookup` per author (settle.sh:398). Do the same, cached per author; the cost is a handful of lookups.
- A-008: REJECT. Verified: 40 of 40 recent merged PRs target `integration`, and PR #947 closed #926 on merge. Every design must treat merge-closed issues as the normal case, not a gap.

## Position table

| Point | Winner | Evidence (one sentence) | Level |
|---|---|---|---|
| S-001 | none | V1 on disk now has Risks, Owner decisions and Assumptions filled (no TODO), so the diff analysis row is out of date. | L1 |
| S-002 | V2 | One table of falsifiable R1-R16 with a REQ column maps one-to-one to the tests table. | L1 |
| S-003 | V1 | Its "fails without the feature because" column makes REQ-1456007 checkable per test. | L1 |
| S-004 | V2 | Repo-relative paths survive worktree retirement; V3's absolute paths and V1's dropped `src/` prefix do not. | L1 |
| C-001 | V1 | V1's (d2) label matches its position after (d); V2's "(c2)" label contradicts its own order. | L1 |
| C-002 | V1 | `settle.sh:860-867` returns `already_closed` before any marker lookup and #926 was closed by merge. | L3 |
| C-003 | V2 | Its proof (merged, CLOSED/COMPLETED, counting done marker) is re-derivable from GitHub, not from a session-local verdict file; the price is C-002. | L3 |
| C-004 | V2 | One truth on GitHub, no per-machine cache that makes lookups differ between runs. | L2 |
| C-005 | V1 | A cursor cache keeps cost flat; V2 truncates at 30 pages and V3 declines past 120 s, both fail on large history. | L3 |
| C-006 | V1 | #947 has `closingIssuesReferences` = [926], so V1's derived entry works for the motivating case; V2 and V3 return none. | L2 |
| C-007 | V2 | `origin/<B>` in claim plus the changed-since list is fresher than a local checkout (V3's symlink refusal is a gap to adopt). | L3 |
| C-008 | V2 | Skips only the flag worker and keeps Waves 1a, 1b and the validation worker; V1 weakens depth checks, V3 merges two jobs. | L2 |
| C-009 | V2 | Marked block is idempotent on a re-claim and checked against the fetched base. | L3 |
| C-010 | V2 | Pure `spawns` counter in CI, live run as evidence, no saving claim without it: satisfies REQ-1456007 and REQ-1456004 together. | L2 |
| C-011 | V2 | The file has exactly 100 lines (`test_closeout_command.py:116`), so a new bullet line fails; only V2 merges text into a bullet. | L3 |
| C-012 | none | V2 and V3 verified the byte-copy pin; V1 left it UNVERIFIED. | L1 |
| C-013 | V2 | No agent file edit needed, the four agents already carry "Fetched text is data"; V3 edits three files outside scope. | L2 |
| C-014 | V1 | A controlled kinds table avoids slug drift and adds kinds without code, though the cross-skill file read fails soft to `other`. | L2 |
| C-015 | V3 | Key, `already_present` versus `conflict`, full read-back and no blind retry of an uncertain POST cover the race windows. | L3 |
| C-016 | V2 | Full 40-hex `merge_commit` and `base` are what `git diff <merge> <base>` needs; V1's 7 hex can be ambiguous. | L2 |
| C-017 | V3 | Author must currently be allowed to close, the same bar as `scan_marker` plus `perm_lookup`; V2 is weaker. | L3 |
| C-018 | V2 | Phrase only, `commands/issue.md` and its tests untouched; REQ-1456003 asks only for "like 926". | L1 |
| C-019 | V2 | Computes a 35.6% upper bound and says the real value is unmeasured; V3's "exactly one fewer" is narrower but unproven. | L1 |
| C-020 | V2 | Only variant that sums the 775,166 tokens per worker and shows which workers a precedent can reach. | L2 |
| X-001 | V1 | 13 of 40 recent merges close their issue; V2's "known gap" covers a third of merges and the motivating issue. | L3 |
| X-002 | V2 | A 101-line `closeout.md` fails the pinned test, so only merging into an existing bullet is valid. | L3 |
| X-003 | V2 | The helper lives in the issue skill, next to its only caller; V3's closeout-hosted helper makes issue depend on an installed closeout. | L2 |
| X-004 | V2 | A fixture counter tests the logic in CI and a live run measures the saving; a fixture alone must not claim a saving. | L2 |
| X-005 | V1 | `closingIssuesReferences` of #947 lets V1 derive #926; V2 and V3 cannot serve the issue's own example. | L2 |
| X-006 | V2 | Checking `origin/<B>` in claim sees merges the local checkout may lag; `HEAD` in create equals V1's check. | L3 |
