# Round 1 advocate statement: Variant A (architect lens: maintainability and extension scaffolding)

Facts re-read on base `7efa22639` in this worktree on 2026-12-22. Paths are repo-relative.

## Position summary
Variant A has the best structure for code that has to last: one place enforces citations (the per-finding checker), a strict call reports every failure in the row shape the command already renders, and a pins-only first commit proves the baseline before any edit. A is wrong about the 13 recorded manifests and about staging `.dev/issues`. The merge should take B's and C's manifest work and B's staging rule, and keep A's engine design.

## Steelman

### Variant B
B is the smallest correct diff, and it reads the code best. It applies the shadow exit script's own rule (`scripts/reflect_shadow_exit.py:209-222`: `pre-*/panel/manifest.json`, `t2_engine_effective == "shadow"`, `state == "published"`) and finds exactly 13 manifests. My `jq` count over the 31 tracked `.dev/reflect/*/panel/manifest.json` files agrees: 13 shadow published, 1 shadow clustered, 17 panel published. B's staged set (6 paths plus `.dev/tasks`, never `.dev/issues/`) matches the story's step 9 (`.dev/iterations/iteration-4/stories/1041.md:49`). Building the refusal text from `LENSES` gives the list a single runtime source. B also cites the story's decided block (`stories/1041.md:23,27`). B makes the same engine choices as A (hard_fail only on `check_finding_citations`, every failure reported, a `failures` row list), and that agreement supports them.

### Variant C
C has the strongest evidence discipline. It names the 13 manifest paths (shadow03 to shadow15) and excludes shadow02 because its state is `clustered`. It refuses moving file patterns (globs) and skips that count as passes, and it has an explicit blocked route if the files' origin cannot be shown. It pins report bytes for every fixture, tests an unreadable file with a controlled read failure (so the test still works when run as root), and maps REQ-1041001 to 006 to their evidence. On X-002 C follows the story's literal words: "extending `check_citation_file`" and "`check_citation_file` is the function to extend, not a second copy" (`stories/1041.md:28,30`). C's strict mode raises on a malformed citation before reading any file, which is the safest order.

## Strengths claimed
1. **One place enforces.** `check_citation_file` keeps its "Advisory, never raises" contract (`findings.py:167`), and only `check_finding_citations` (`findings.py:201-216`) raises. That function is the only one that knows the citation number (`enumerate(..., 1)` at `:209`), so the failure report can name the citation. If a flag is added to the primitive later, strict callers stop on it with no further edit (A section 2).
2. **Every failure in one pass, in the existing row shape.** `failures` holds `(number, citation, flag, reason)`, the same tuple the function already returns (`:203`) and that `verify_cmd.py:103-117` turns into report rows, so Decide can reuse that rendering. After a strict call the cache holds exactly what a default call leaves (A 5.3b). B agrees (X-001).
3. **Drift scaffold for the next lens.** Test 5.1c checks that the refusal text names every member of `LENSES`. Issues 1043, 1040 and 1115 all expect more lenses (`stories/1041.md:27-29`), and each one costs two literal edits plus a test that fails and names the line still to change. The module stays in its literal style (`findings_v2.py:109`, `:115-117`).
4. **A boundary test for manifests.** 6c asserts that `manifest.py` imports neither findings module. Its imports today are only the standard library (`manifest.py:31-36`). This explains why neither edit can reach manifest output, rather than only observing that output did not change. The repo already has a test of the same form (`test_review_cluster.py:783-784`).
5. **The baseline is proved first.** Commit 1 holds only pins (6a-6c, 5.3e) with constants captured on the base. Commits 2 and 3 share no file and match the story's order ("land the one-line lens edit first, then the `hard_fail` switch", `stories/1041.md:23`). Each can be reverted on its own.
6. **Default output pinned by hash.** 5.3e takes the sha256 of `precheck.json`, which is written with `sort_keys` and relative row paths (`verify_cmd.py:134-138`). That checks every value, not only the key names (contrast B's T9), and it leaves out the stdout line that carries the absolute path.
7. **A correction to the issue.** The first citation does become the primary when a lens has no role (`cluster.py:133-134`). The issue's "no primary citation" drawback is wrong, and A's test 5.2 pins the real behaviour.

## Weaknesses identified in the other variants
1. **C: one failure per call (X-001).** "raises on the first failing citation ... Do not accumulate all failures". A Decide caller would have to fix and re-run once for each unfounded citation. Because C stops "without reading later files", the cache afterwards differs from the cache a default call leaves, so reusing it changes answers, a risk C itself admits in section 8.
2. **C: the exception does not say which citation failed.** It carries only `flag` and `reason`, with text `"{flag}: {reason}"`. When it is raised from `check_finding_citations`, the caller cannot tell which of the up to 8 citations failed. Of the per-finding row fields (number, citation, flag, reason; `findings.py:203`), only flag and reason survive.
3. **C: two places enforce, and a promise breaks (X-002).** Adding `hard_fail` to `check_citation_file` contradicts its docstring "Advisory, never raises" (`findings.py:167`). Future enforcement rules must then be kept the same in two functions, which is the kind of split the story warns against ("not a second copy", `stories/1041.md:30`).
4. **C: the list-shape check is repeated (X-010).** Strict mode raising on a non-list or a count outside 1 to 8 repeats `check_anchor_or_citations` (`findings.py:156-157`), which the block parser already runs (`findings_v2.py:96`). That gives two copies of one rule that can drift apart.
5. **C: no commit proves the baseline (X-008).** C says to freeze output "before either production edit", but its commit 1 also adds the `decide` lens. So no commit in the history shows the guards passing on untouched code.
6. **C: fragile pins.** Raw-byte digests of `.dev/reflect` files break when someone trims process records: `git log -- .dev/reflect` shows `9c9f8ebc6` (2026-12-22) trimming files there. Exact console-byte pins include the absolute `written` path (`verify_cmd.py:139-144`), so they need a fixed output folder that C never specifies.
7. **B: the manifest pin moves (X-004).** G3 uses a file pattern and asserts `>= 13`. If one of the original 13 is deleted and a new shadow run is added, the test still passes. It also calls `pytest.skip` when `.dev/reflect` is missing, so in that case nothing is checked.
8. **B: the default-output pin is too weak (C-011).** T9 checks only key sets, but B section 2 promises output that is "byte-identical". A changed value under the same key would pass.
9. **B: inconsistent flag name (X-007).** `malformed` does not follow the descriptive pattern of the existing flags (`missing-file`, `out-of-range`, `quote-not-found`). A and C agree on `malformed-citation`.

## Concessions
1. **The 13 manifests (X-003): A is wrong.** A never applied the filter in `reflect_shadow_exit.py:209-222`. With it, exactly 13 are found (confirmed with `jq`: 13 shadow published, 1 shadow clustered, 17 panel). A's "which 13 is meant is not established" is too pessimistic. Only "these are the same 13 the spec meant" remains an inference.
2. **A's claim that "no test under `tests/review` reads real `.dev/` data today" is false.** `tests/review/test_reflect_cluster_pairs.py:19-22` reads a `.dev/tasks/.../cluster-pairs-50.csv` file, and `tests/review/decide/eval/test_report.py:34` reads `.dev/issues/917/tracks/track-a`. A's reason for not reading `.dev/reflect` loses that support.
3. **Staging (X-009): A is wrong.** A's commit 4 stages `.dev/issues/1041`, but the story's step 9 says "never anything under `.claude/` or `.dev/issues/`" (`stories/1041.md:49`). B is right.
4. **Story wording (X-002).** The story says to extend `check_citation_file` (`stories/1041.md:28,30`). A departs from the literal wording. If A's design is kept, the PR body must say so and give the reason.
5. **Recording who builds the edits (A-003).** The decided block requires the builder to "record it in the pull request" (`stories/1041.md:23`). Only B carries that block into the PR body, and A must add it.
6. **The refusal text is still a hand-kept copy.** Test 5.1c catches drift between the tuple and the text, but B's text built from the tuple removes the copy at run time.

## Shared assumptions
- A-001 ACCEPT: `cluster.py:133-134` falls back to `cits[0]` when `PRIMARY_ROLES.get(lens, ())` returns nothing, and `PRIMARY_ROLES` (`:67-71`) has no `decide` key, so no `cluster.py` edit is needed.
- A-002 QUALIFY: no code under `cli/review/decide/` calls the checker yet. Skipping a CLI option is right only if the PR body records the future `--strict` contract (A and B both write it down) and states that Decide will call the function directly, in the same process.
- A-003 QUALIFY: the decided block assigns both edits to 1041 but requires the builder to "record it in the pull request" (`stories/1041.md:23`). Accept only with that block in the PR body, as B does.
- A-004 QUALIFY: the story's own block names `findings.py` and `check_citation_file` as the place to extend (`stories/1041.md:28,30`), which approves the new file list. It still has to be written into the plan before any edit and into the PR body.
- A-005 ACCEPT: the only `except ValueError` (`verify_cmd.py:94`) wraps `coverage_context`, and no caller passes `hard_fail`.
- A-006 ACCEPT: strict mode is opt-in, and the default rows keep `advisory: true` for quote misses (`verify_cmd.py:115`).
- A-007 QUALIFY: the `precheck.json` content and `new_manifest` have no clock or random value. Pin the file content or its hash, never stdout, unless the absolute `written` path (`verify_cmd.py:141`) is first replaced by a fixed value.
- A-008 QUALIFY: the pins are trustworthy only if a full `uv run pytest tests/review tests/cli/reflect -q` run on the base is recorded before the constants are captured. That run belongs in commit 1.
- A-009 ACCEPT: one PR with `Refs #1041`. The issue asked for two PRs, and a manifest criterion rests on inference.

## Per-point positions
| ID | Superior | Conf | ID | Superior | Conf |
|---|---|---|---|---|---|
| S-001 | A | 55 | C-014 | A (pins-only first commit; story order) | 70 |
| S-002 | A (repo-relative survives worktree moves) | 60 | C-015 | combine: B's command sequence + C's "observed results only" | 70 |
| S-003 | C | 70 | C-016 | combine: all three edge-case lists | 65 |
| S-004 | combine: A + B (base commit named) | 70 | X-001 | A (= B): all failures | 80 |
| S-005 | combine: A's extension scaffold + B's out-of-scope list | 65 | X-002 | combine: A's one enforcement point + PR note on the story wording | 60 |
| C-001 | A (literal + drift test 5.1c) | 60 | X-003 | combine: B's exit-script rule + C's explicit 13-path list | 90 |
| C-002 | B | 65 | X-004 | combine: C's fixed 13 paths, pinning `mf.validate` results not raw bytes; fail (not skip) when folder exists but a path is missing | 65 |
| C-003 | A (= B) | 60 | X-005 | combine: A/B direct pin + C's parse-first assertion | 70 |
| C-004 | A (= B shape; per-line message) | 70 | X-006 | A | 55 |
| C-005 | combine: A's failure row named `malformed-citation` + C's no-read-before-shape | 65 | X-007 | A (= C): `malformed-citation` | 70 |
| C-006 | combine: A + B (record, do not build) | 60 | X-008 | A (= B) | 80 |
| C-007 | B (6 paths + `.dev/tasks`, never `.dev/issues`) | 75 | X-009 | B | 85 |
| C-008 | combine: A's 5.1c + B's literal tuple pin + C's wrong-type cases | 70 | X-010 | A (= B): no duplicate list check | 70 |
| C-009 | combine: A's 5.2 + C's parsed-block step | 70 | A-001 | ACCEPT (all agree) | 90 |
| C-010 | combine: A/B all-failure tests + C's empty-file, last-line, controlled-read cases | 70 | A-002 | QUALIFY (A and B record future contract) | 70 |
| C-011 | combine: A's base-captured hash + C's breadth over every fixture, file only | 75 | A-003 | B (decided block in PR body) | 80 |
| C-012 | combine: A's 6a-6c + B's literal 15 keys and `FROZEN_FIELDS` | 75 | A-004 | QUALIFY (story names `findings.py`) | 70 |
| C-013 | combine: B (location rule) + C (fixed list, blocked route) | 80 | A-005 | ACCEPT | 85 |
| | | | A-006 | ACCEPT | 80 |
| | | | A-007 | QUALIFY (file pins, not stdout) | 75 |
| | | | A-008 | QUALIFY (record a base run) | 70 |
| | | | A-009 | ACCEPT | 85 |
