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
