---
round: 2
role: advocate
variant: 2
persona: analyzer
model: sonnet
issue: 1456
---

# Round 2 rebuttal, advocate for Variant 2 (analyzer)

## 1. Response to criticisms
Conceded outright (V1, V3 and my own Round 1 all agree): the done-marker-only gate misses merge-closed issues (C-002, X-001, X-005, C-006); association-only author trust; `--max-pages 30` returning partial data; marker-only repeat safety; V2's "known gap" Owner decision 2.
- **V1: V2 has no `area`, so it cannot fill `--type`.** Conceded, and it is worse than V1 said. `--type` is the area enum (`cicd`, `command`, `skill`, ... `other`, `commands/issue.md:42`), and `refs/create.md:49` runs the flag worker for any missing flag. V2's `mode`-only entry could never skip that worker when `--type` was missing, so R10 was wrong. Fix: add V1's `area` (the 11 enum values) and skip only when both `mode` and `area` are known.
- **V1: V2's Owner decision 2 says an audit-verdict write "changes the audit's writes-nothing rule".** Withdrawn. V1 R4 puts the write in a separate step (d2) that reads the verdict file; the audit itself is unchanged.
- **V3: a truncated file list stays usable (V2 Risks).** Defended. `cmd_evidence` already caps at 100 files and sets `files_truncated` (`settle.sh:1087-1096`). Refusing those PRs (V3) leaves large changes with no entry at all. Keep the entry, set `files_truncated`, and the reader labels the list "partial starting set", never complete.
- **V3: `git cat-file -e <base>:<path>` checks a commit tree, not the file the worker reads.** Partly conceded: use `git ls-tree` mode (regular file, not `120000`) on `origin/<B>` or `HEAD` as V1 now proposes, then the worker reads the file fresh. A symlink or an uncommitted deletion is then caught or harmless.
- **V1: free `kind` slug drifts ("model-swap" vs "model-change").** Defended in part. The slug only feeds a rank; the reader also scores description words against summary words and file-path words (my R7), so drift lowers rank, it does not hide the entry. V1's own Round 2 now reclassifies `other` at read time, which makes its data file redundant. See section 6 (C-014).
- **V1: V2's cost claim and `spawns.txt` written by the orchestrator.** Conceded (V1 A5, V3 X-004): a log the session writes itself is an instruction, not a record. See section 4.
- **V1: no cache means a full scan each run.** Answered with a measurement, section 3.

## 2. Updated assessment of Variants 1 and 3
- **V1** now has the right coverage, the right C-003 rule, and (Round 2) concedes the 100-line pin, the cache, R14 and the `--precedent` flag. Remaining V1-only weak point: the `data/precedent-kinds.json` file read at write time from a skill the plugin does not ship. Keep `area`, `mode`, derived named entries and the verdict-based writer.
- **V3** is the best state-rules source (key, `conflict`, read-back, `unavailable`, close-permission). Remaining V3-only items to reject: three agent-file edits (outside the brief's files and pinned by `tests/skills/test_issue_worker_agents.py`), the combined flag-and-body worker (saves the same single worker the flag skip saves, but drops the independent flag choice), the 1000-file cap (nothing in `settle.sh` produces more than 100), and the verdict-file registry section (a second parser for one optional field).

## 3. New evidence
1. **Scan cost is small today.** `gh issue list --state closed --limit 3000 --json number` returns 449 issues (2.5 s). One `--limit 100 --json number,comments` read took 3.7 s. A full scan is about 5 reads, so about 19 s now, and V3's 120 s budget holds to roughly 3,200 closed issues at that rate (one run, one machine, UNVERIFIED as a stable figure). So a cache is not needed for v1; add `since` only if a measured scan passes 60 s.
2. **The session's own record of Agent calls exists.** The session transcript `~/.claude/projects/<project-dir>/<session-id>.jsonl` holds one `"subagent_type"` field per Agent call (checked on this session: 18 lines, all `general-purpose`), with sub-session files under `<session-id>/subagents/`. This resolves V1's UNVERIFIED "where is the record" (V1 Round 2, point 8): the counter reads the transcript, not an orchestrator log. Skills that name `subagent_type` are pinned in tests only as prompt text (`tests/skills/test_issue_estimate_claim_wiring.py:69`), never counted.
3. **V1's `jq` point is real.** `PROVENANCE.md:75` replaces the embedded `python3` with `jq`. So the writer in `settle.sh` stays bash plus `jq`, and V3's closeout-hosted Python parser would undo that. My helper location stands.
4. **`gh search issues 'sc:closeout' --match comments`** returns issues (1346, 1347, 900) but its index of a hidden HTML-comment marker and its lag are UNVERIFIED, and a search can miss a just-written entry. Not adopted; named only as a later speed-up that must never turn "incomplete" into `none`.
5. **Plugin reach.** `plugins/superclaude/skills/` has `sc-closeout-protocol` and no `sc-issue-protocol` (Round 1 check), so a plugin-only user can write entries but not read them. The writer must never depend on an issue-skill file (against V1's kinds file).

## 4. Final positions on C-003 and C-010
**C-003.** I withdraw V2's gate and adopt V1's Round 2 rule (a) to (e) unchanged: `--match` not `differs`; `mergedAt` set and a 40-hex merge commit; issue `CLOSED` with `stateReason` `COMPLETED`, read fresh; the issue is the run's own `ISSUE n=`; and proof (e), either a done verdict of this run that passes `verdict_load`, or a counting done marker for this PR. One addition: (f) the verdict must be the one filled for this same PR in this run, never reused for another PR. The reader, not the writer, is the trust boundary (author rule below). The marker form (e) is what lets a later run repair a missing entry after `closed_now`.
**C-010.** Two layers, never mixed (V1 R2 and V3 together). CI: a pure counter over `(wave, subagent_type)` records, run on a fixture cut from a real transcript, plus pins on the wave text; the plan must not cite it as meeting REQ-1456004. Acceptance: one live pair of `/sc:issue --create` runs on one frozen description, same depth, with `--mode` and `--type` both omitted, with and without "like 926"; spawn lists come from the two session transcripts. Pass rule: screen count and judge count equal, and non-judge spawns exactly one fewer (the flag worker; more would be unexplained). Report counts, quote 35.6 percent only as a ceiling.

## 5. Decisions for the merged requirements
1. **Writer step (V1).** `settle.sh precedent` as step (d2), after the audit and before terminal; not an item; the `ISSUE`, `TASK`, `CHECK`, `TERMINAL` lines and the close argv byte-identical with and without it; runs after `closed_now` and `already_closed`; writer validates with `jq`.
2. **Eligibility (V1 rule a-e plus my f).** As in section 4.
3. **Store: one marked comment, no cache (V2, V3).** Complete scan or `unavailable`, never `none` (V3); limits 30 s per request, 120 s total (V3); no `--max-pages` truncation. A cursor cache only after a measured scan over 60 s, behind the same `find` interface.
4. **Entry (V2 JSON, V1 `area`, V3 key).** `v`, `repo`, `issue`, `pr`, 40-hex `merge_commit`, `base`, `kind` (free slug, default `uncategorized`), `mode`, `area` (enum), `files` and `tests` (at most 100), `files_truncated`, `summary` (25 words, `text_refused`), `closed_at`; comment capped at 48 KiB with secret-text refusal (V3). Inputs `--kind`, `--area`, `--what` are `settle.sh` arguments; no verdict-file section.
5. **Repeat safety (V3, via `post_note`).** Key (repo, issue, pr): same payload `already_present`, different payload `conflict` and no post, read-back of the whole payload, unknown POST result read before any retry; the reader skips and reports a conflict key.
6. **Author test for entries (V3 and V1 Round 2 exact rule).** Association OWNER, MEMBER or COLLABORATOR, then `perm_lookup` roles admin, maintain, write or triage (`settle.sh:352-378, 394-406`), cached per login, failed lookup gives `unavailable`; also `repo` equals origin, the marker `pr=` equals the payload `pr`, the issue is `CLOSED`/`COMPLETED` now and the PR is merged now.
7. **Naming a precedent (V2), and "926 without a note" (V1).** Phrase only ("like 926"); no `--precedent` flag; `commands/issue.md` unchanged. A named issue with no note gets V1's derived entry, read-only, only when the issue is `CLOSED`/`COMPLETED` and exactly one merged PR closes it; it is tagged `derived`, goes through the same reader checks, and nothing is posted. Zero or several merged PRs print `no precedent for #N why=<token>`.
8. **Create (V2 route).** Wave 1c after 1b; Waves 1, 1a, 1b untouched. A `named` or `kind` match with `mode` and `area` known skips only the flag worker; the Wave 2 validation worker and the deep variant and adversarial steps always run (V1's R14 skip dropped). V3's combined worker dropped. A script appends one `Precedent:` line to `## Fix approach` (V2, like `Merge order:`); no agent file changes.
9. **Claim and stale check (V2 plus V3).** After the lookup worker, one marked block in `issue-summary.md`, replaced on a re-claim. Path kept only if `git ls-tree` shows a regular file on `origin/<B>` in claim and `HEAD` in create, plus V1's safe-path rule; add V2's `changed since` list.
10. **Placement and pins (V2).** Reader `sc-issue-protocol/scripts/precedent_lookup.py` (standard library); writer in `settle.sh` with `jq`; closeout text merged into an existing Will Do bullet so `closeout.md` stays 100 lines (`tests/commands/test_closeout_command.py:116`); `make build-plugin`; a cross test feeds real `settle.sh` renders into the reader.
11. **Measuring the saving (merged C-010).** Section 4.
12. **Two owner decisions (V1 and V2).** (a) REQ-1456004 reworded to "fewer workers, judge kept", recommended. (b) Accept a second structured marked comment on every solved issue (V1's Owner decision 2; V2 omitted it).

## 6. Position-table changes
| Id | Old | New | Reason |
|---|---|---|---|
| C-003 | V2 | merged (V1 a-e, plus f) | V2's marker gate cannot fire on merge-closed issues (`cmd_issue` returns `already_closed` first). |
| C-005 | V1 | V3 | Complete or `unavailable`; measured 19 s scan, 449 issues, so no cache needed. |
| C-010 / X-004 | V2 | merged (V2/V1 for CI, V3 for acceptance) | Transcript is the session's own record; my `spawns.txt` was self-written. |
| C-014 | V1 | V2 | V1's read-time reclassify makes the data file redundant, and the writer must not read an issue-skill file the plugin lacks. |
| C-016 | V2 | V2 plus V1 `area` | Without `area` the flag worker can never be skipped; `settle.sh:1087-1096` caps files at 100, so V3's 1000 is unfounded. |
| C-007 / X-006 | V2 | merged (V2 and V3) | `git ls-tree` mode on the base ref catches symlinks and stale bases together. |
| C-002, X-001, X-005, C-006 | V1 | V1 | Unchanged; my Round 1 concession stands. |
