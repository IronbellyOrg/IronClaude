# Round 2: Variant 2 Rebuttal (sonnet:analyzer)

## Response to criticisms

1. **CONCEDE, with a fix.** `DOCS_SYNC_ARGS` gains `--output docs/testing/vX.Y.Z/`. The command already takes `--output` (`sc-post-release-protocol/SKILL.md:65`), so this is no new flag. With a given directory the `.dev/releases/current/` fallback (`:219`) and the "confirm the directory" question (`:221`) are not reached. The boundary text allows a commit or install on "standing authorization" (`:336`), so the prep call line also says the prep run is that authorization. Nothing else in the nested run needs a question: `--anchor` skips the tag lookup, and `--install defer` runs no install.

2. **COUNTER on `--anchor` and `--protect`, CONCEDE the cost of `--install defer`.** `--anchor` is the owner's "chosen code anchor" (`.dev/issues/1374/issue-summary.md:70`, REQ-1374002) made explicit. The only test on flags checks that `--base` is absent (`tests/skills/test_post_release_base_branch.py:120`), and V1 conceded that. `--protect` stays because it prevents the sync from editing the five paths. Without it, workstream C's own surface (`pyproject.toml`, `SKILL.md:119`) means a legitimate C edit would stop every prep run. On `--install defer`: the fifth value `deferred` is a real cost. The edit it lets through is not unrun forever, because release testing installs the staging head that holds it (V2 §9). V1's smoke (`refs/workstream-playbook.md:95`) is the smaller route for this repo's package class. For a `vm-e2e` class (`:93`) it needs a VM, which the sync may not provision without confirmation (`SKILL.md:336`). So I now call C a HYBRID, and it stays a flip row.

3. **CONCEDE.** REQ-1374006 says "Nested skill choices use shared parameters with defaults, not fixed names" (`issue-summary.md:74`). Prep names `/sc:pr-submit` in two places (prep `SKILL.md:16,27`). I add a `PR_OPEN` row, default `/sc:pr-submit --monitor 3`. The cost is one line (prep skill 77 of 80) and the assertion at `tests/skills/test_release_prep_protocol.py:91`, which becomes `set()`.

4. **CONCEDE.** On the `--anchor` route, a version read from `git show <anchor>:pyproject.toml` that is not `<version>` is a STOP. The tagged route keeps its WARN (`SKILL.md:72`). This closes the ad hoc snapshot use of the one earlier untagged run, whose code said 6.1.0 while it was named `master-51f0c9a1` (`docs/testing/master-51f0c9a1/post-release-manifest.json:4,8`). That use never needed a nested prep run.

5. **CONCEDE the restore.** The caller runs `git diff --quiet HEAD -- <the five paths>` after every sync (not only on `CHECK_FAILED`) and STOPs `E-SYNC` on any difference, leaving the tree for a person. `--protect` is the prevention, the diff is the detection, and the second `check` is dropped as redundant. That settles A-004.

6. **CONCEDE the stage line, but V1's replacement does not work (FC-1).** `workstream_results` holds counts (`SKILL.md:268`, `:290`). The contract names only `report_path` and `manifest_path` as paths (`:288-289`). Exact paths would mean parsing the manifest, which V1 itself faulted in V3. My fix: the tree is clean at the prep commit, so `git add --update` takes every tracked edit, including B's tracked notes under `.dev/` (`:118`). Then `git add --all -- . ':(exclude).dev'` takes new files, and `git add .dev/tasks` follows `CLAUDE.md:35-37`.

7. **CONCEDE.** `DOCS_SYNC = none` is dropped. A parameter swaps the skill, it does not switch the step off. If the installed copy is stale (A-002) a missing `status` counts as `failed`, and the owner passes another value or repairs the install.

8. **CONCEDE: §2 and §6 disagree, and §6 is wrong.** §2 says the next diff `<previous_anchor>..<this_anchor>` covers every commit. §6 prefers the tag once it exists. FC-2 shows why that fails. `release-procedure.md:85` defines the reviewed head as the `integration` head at release time, and `:121` equates the merge commit's tree with it. That head can be later than the anchor, which my own R3 admits. So `<tag>..<new anchor>` skips what merged between the old anchor and the tag, the missed delta of `refs/additive-diff.md:61`. §6's sentence that the diff sees the same code either way is false. New rule: `<prev_ref>` is the manifest's `anchor_commit` when it records one, else its tag. I adopt V1's field name (`master-51f0c9a1/post-release-manifest.json:7`).

9. **CONCEDE the test name, COUNTER on the seed.** `--anchor` reopens an untagged route, so `test_tag_resolution_is_exact_and_untagged_route_is_gone` (`:123`) names something false under V2. Its body (`:126-137`) stays true, and I rename the test. The seed's "stop requiring an existing tag" (`seed-brief.md:17`) is met: a run with `--anchor` needs no tag. Only a bare `/sc:post-release vX.Y.Z` keeps the tag STOP, which is the message "run this after the release step" for a person who forgot the flag. V1's silent fallback to `HEAD` turns that typing error into an untagged run, and only the version STOP catches it.

## Response to the Variant 1 rebuttal

- **Exact-path staging from the return contract: REJECT.** V1 says `workstream_results` has `updated` and `created` lists (V1 R2 item 6). `SKILL.md:268` writes `"updated":N,"created":N`, which are counts (FC-1). V1's staging rule cannot be run as written.
- **Five-path byte diff that STOPs: ACCEPT** (criticism 5). V1 and I now agree. The remaining difference is that I keep `--protect` so the stop is rare, not routine.
- **"V2 keeps only a string" (X-003): ACCEPT for the test name, REJECT for the design.** Both designs open an untagged route and both rename the test. They differ on how a person asks for it. V2's is typed (`--anchor`), V1's is a silent fallback. REQ-1374002 says "the chosen code anchor" (`issue-summary.md:70`), which reads as an explicit choice.
- **Base from the recorded `anchor_commit`: ACCEPT** (criticism 8). I add one point to V1's version. V1's worry about a squash merge (`release_prep.py:620-632` takes any `mergeCommit.oid` and never checks for two parents) breaks my "not an ancestor, so ground-up" guard, not the base. A two-dot diff compares two trees and does not need the old anchor to be an ancestor. The guard becomes: if the old anchor object is missing locally, the workstream runs ground-up, which `SKILL.md:101` already prefers when in doubt.
- **V1's claim that V2 prefers a later tag to the recorded anchor: ACCEPT.** See criticism 8.
- **V1's stance that `PR_OPEN` is a clean flip: ACCEPT.** See criticism 3.

## Updated assessment of Variants 1 and 3

**Variant 1** has the smaller interface and the cleaner reading of REQ-1374006, and it now agrees with V2 on no after-tag run, zero script lines and a five-path byte diff. Its remaining weak points: the version STOP is its only link between a commit and a version, so it makes a mistyped version safe but not self-explaining; its stage rule cannot be run (FC-1); its `--output` plus implicit `HEAD` fallback drops the tag-missing message for standalone runs.

**Variant 3** stays out of scope for its script changes (V3 conceded X-007, `seed-brief.md:31-32`). Its principles survive and I adopt them in prose, with no script change: the recorded commit is the next base, a rerun skips the sync when the docs commit already exists, and an `E-SYNC` stop carries the reason. Its manifest and hash validator remains the part to cut.

## New evidence

- **Test comment limit:** the "no new flag" comment at `test_post_release_base_branch.py:119` covers a file "the release work never edits", and the assertion at `:120` only checks `--base`. A new `--anchor` flag passes it.
- **Two-dot diff and squash merges:** the baseline needs the old anchor object, not its ancestry (criticism 8). This lets one rule cover both a normal merge and a squash merge, and it removes a case V1 found.
- **The stage line has a cleaner form:** right after the prep commit, tracked files equal `HEAD` by construction (and `propose` refuses any other tracked change before edits start, `release_prep.py:350-357`), so `git add --update` sees only the sync's edits. This avoids both the `.dev` exclusion gap and manifest parsing.
- **The nested boundary text already allows "standing authorization"** (`SKILL.md:336`), which is the hook for A-001: prep's call line states it, and no flag is needed.

## Updated per-point verdicts

| ID | Round 1 verdict | Round 2 verdict | Changed? | One-line reason |
|---|---|---|---|---|
| S-001 | HYBRID V1+V2 | HYBRID V1+V2 | No | Both tag every claim |
| S-002 | V2 | V2 | No | Titles name root cause and risks |
| S-003 | V2 | V2 | No | H3 splits long sections |
| S-004 | V2 | V2 | No | Git proof of the cause |
| S-005 | HYBRID V1+V2 | HYBRID V1+V2 | No | Both cite lines per decision |
| S-006 | HYBRID V1+V2 | HYBRID V1+V2 | No | Flip rows plus risk list |
| C-001 | V2 | V2 | No | Typed `--anchor` is the "chosen anchor" (`issue-summary.md:70`); test renamed |
| C-002 | HYBRID V1+V2 | HYBRID V1+V2 | No | Nested skip, standalone check |
| C-003 | V1 | V1 | No | STOP on mismatch (criticism 4) |
| C-004 | V2 | HYBRID V1+V2 | Yes | Add `PR_OPEN` (`issue-summary.md:74`) |
| C-005 | HYBRID V1+V2 | HYBRID V1+V2 | No | V2 flags plus V1 `--output` (`SKILL.md:65`) |
| C-006 | V2 | HYBRID V1+V2 | Yes | `--protect` prevents, byte diff detects, no restore |
| C-007 | V2 | V2 | No | Options B to D rejected with lines |
| C-008 | V2 | HYBRID V2+V3 | Yes | `add --update` plus `.dev/tasks`; V3 saw the gap |
| C-009 | V2 | V2 | No | Readiness reads only version, tag, `[Unreleased]` |
| C-010 | HYBRID V1+V2 | HYBRID V1+V2 | No | `_dirty` untouched |
| C-011 | HYBRID V1+V2 | HYBRID V1+V2 | No | Zero script lines |
| C-012 | V1 | HYBRID V1+V2 | Yes | V1 smoke for package class; defer for classes needing a VM |
| C-013 | V2 | V2 | No | Nothing required after the tag |
| C-014 | HYBRID V1+V2 | HYBRID V1+V2 | No | Markers stay for `yaml:89` |
| C-015 | HYBRID V1+V2 | HYBRID V1+V2 | No | Both give line lists |
| C-016 | V2 | V2 | No | Names the `a41d1c2ed` reversal |
| C-017 | V2 | V2 | No | Step 6 as repair, `next: none` |
| C-018 | HYBRID V1+V2 | HYBRID V1+V2 | No | Fold into item 6 keeps "item 9" |
| C-019 | V2 | HYBRID V1+V3 | Yes | Base is recorded `anchor_commit` (`additive-diff.md:61`) |
| C-020 | HYBRID V1+V2 | HYBRID V1+V2 | No | Use `anchor_commit` name |
| C-021 | V2 | V2 | No | Repair path and engine only |
| C-022 | HYBRID V1+V2 | HYBRID V1+V2 | No | Only `failed` stops |
| C-023 | HYBRID V2+V3 | HYBRID V2+V3 | No | Rerun skip when docs commit exists |
| C-024 | V1 | V1 | No | `E-DOCS`/`E-SYNC` equal; V1 has more margin |
| C-025 | HYBRID V1+V2 | HYBRID V1+V2 | No | Call the command |
| X-001 | HYBRID V1+V2 | HYBRID V1+V2 | No | Both change zero script lines |
| X-002 | V1 | HYBRID V1+V2 | Yes | Same reason as C-012 |
| X-003 | V2 | HYBRID V1+V2 | Yes | Both reopen an untagged route; both rename the test |
| X-004 | V2 | V2 | No | No after-tag run, `next: none` |
| X-005 | V2 | V1 | Yes | REQ-1374006 needs `PR_OPEN` |
| X-006 | V1 | V1 | No | STOP on mismatch |
| X-007 | HYBRID V1+V2 | HYBRID V1+V2 | No | Both stay within `seed-brief.md:31-32` |
| A-001 | HYBRID V1+V2 | HYBRID V1+V2 | No | `--output` plus standing authorization (`SKILL.md:336`) |
| A-002 | NONE | NONE | No | Missing `status` counts as `failed` |
| A-003 | NONE | NONE | No | `Task` reach still unverified |
| A-004 | V2 | HYBRID V1+V2 | Yes | `--protect` plus byte diff STOP, no restore |
