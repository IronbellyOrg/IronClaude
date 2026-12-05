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
