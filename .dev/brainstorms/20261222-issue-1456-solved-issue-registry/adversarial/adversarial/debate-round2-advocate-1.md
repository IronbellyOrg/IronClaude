---
round: 2
role: advocate
variant: 1
persona: architect
model: opus
issue: 1456
---

# Round 2 rebuttal, advocate for Variant 1 (architect)

## 1. Response to criticisms
Already conceded in Round 1 and kept: the 100-line `closeout.md` pin, skipping the standard/deep validation worker (R14), the cache, marker-only repeat safety, the 7-hex commit, association-only trust, the `--precedent` flag.
- **V2: the reader cannot re-derive a session-local verdict (C-003).** Rejected. `scan_marker` never re-derives the verdict behind a done marker either: it counts the marker because its author can close the issue (settle.sh 383-408). A precedent note by an author who passes the same test is the same class of evidence, held on GitHub. V2's own gate (a counting done marker) cannot fire on a merge-closed issue, because `cmd_issue` returns at line 866, before `scan_marker` at line 870.
- **V2: the kinds file couples closeout to the issue skill, and the plugin gets `other` silently.** Partly conceded. Verified: `plugins/superclaude/skills/` holds `sc-closeout-protocol` but no `sc-issue-protocol`. But a plugin-only user has no `/sc:issue` reader either, so an `other` entry loses nothing there. Fix: the `PRECEDENT` line says `kind=other why=no_table` (not silent), and the reader reclassifies an `other` or unknown kind from the entry's summary and file names at read time.
- **V2/V3: a cache has no lock and no eviction for reopened issues.** Moot: no cache. The reader re-reads every candidate issue's state on every lookup.
- **V3: "tracked" is not "a regular file".** Conceded; decision 11 checks the tree entry's mode.
- **V3: old flags are not fresh reasoning.** Partly conceded. A flag is filled only from a `named` or `kind` match, never from a `candidate`, and `flags.md` says `Chosen from precedent #<M> (PR #<P>)`. Flags the person gave still get the Wave 2 check. V2's schema has no `area` field, so V2 cannot fill `--type` at all. The merged schema must keep V1's `mode` and `area`.
- **V3: a threshold config file is not needed (C-014).** Conceded: the thresholds become constants in the script, and the data file keeps only kinds and their keywords.

## 2. Updated assessment of Variants 2 and 3
- **V2** is still the best on evidence and file surface. Its own advocate measured the coverage gap (13 of 40 recent merges close their issue, and #926 has no marker) and gave up the done-marker-only gate, so V2's remaining weak points are a schema with no `area` and a free `kind` slug.
- **V3** is still the best on state rules (key, conflict, read-back, `unavailable` instead of `none`, author permission). Its advocate conceded the first-run auto-close case and the agent-file scope. What remains V3-only and should stay out: the combined flag-and-body worker, the three agent-file edits, the 1000-file cap, and the verdict-file registry section (decision 4 takes `kind`, `area` and `summary` as `settle.sh` arguments, as `--what` is passed today).

## 3. New evidence
1. `settle.sh` 1485-1490 (terminal, gate 8) already makes fresh reads of `mergedAt` and of `state`/`stateReason` (`CLOSED` and not `NOT_PLANNED`). The precedent step copies those reads and tightens them to `COMPLETED`. Closeout's own close uses `--reason completed` (line 744).
2. `post_note` (settle.sh 710-733) already posts once and reads the comment back with `scan_marker`. The writer reuses it for posting and read-back, and adds only V3's payload compare.
3. `cmd_evidence` (settle.sh 1087-1097) already lists at most 100 files and sets `files_truncated` from `changedFiles`. The entry uses that same rule; V3's 1000-file cap matches nothing in the code.
4. `PROVENANCE.md` line 75: when closeout was adopted, `jq` replaced the embedded `python3` on purpose. A Python parser shared with `settle.sh` (V3, X-003) would undo that decision. So the writer validates with `jq`, the reader is Python, and V2's cross test stops them drifting.
5. `perm_lookup` (settle.sh 352-378) counts `admin`, `maintain`, `write` and `triage` as able to close, caches one answer per login, and in strict mode turns a failed lookup into a stop (line 405). The reader copies that role set, and a failed lookup gives `unavailable`.
6. `refs/create.md` lines 53-55: when a flag is missing, one worker chooses it at every depth (`issue-worker-t2` at quick, `issue-worker-t1` at standard, and `t1` with `/sc:analyze` at deep). So filling a missing flag from a precedent saves exactly one spawn at every depth, without touching the judge.
7. Closeout `SKILL.md` line 66, step (d): the audit runs whenever `links=closing`, "already closed (by the merge ...)" included, and it fills `done-verdict.md`. So the verdict V1's R4 needs exists in exactly the merge-close case.
8. Negative evidence: searching `src/**/*.py` for `subagent_type` finds nothing, so no existing tool counts real spawns. The measurement rule below names its source of spawn data.

## 4. Final positions on C-003 and C-010
**C-003 (eligibility proof), merged rule.** The writer `settle.sh precedent` posts only when every check below passes, each read fresh by the step itself:
(a) `--match` is not `differs`; (b) the PR's `mergedAt` is not empty and `mergeCommit.oid` is 40 hex characters; (c) the issue is `CLOSED` with `stateReason` `COMPLETED`; (d) the issue is the `n=` of this run's `ISSUE` line, which `find_issue` resolved from `closingIssuesReferences` or `--issue`; (e) either a done verdict of this run passes `verdict_load` (step b or d), or a done marker for this PR counts under `scan_marker`. Proof (e) has two forms: V1's verdict covers the merge-close case, and V2's marker covers a rerun after `closed_now`. Otherwise it prints `not_written why=<token>`.
The reader then accepts an entry only when the comment's author passes association and `perm_lookup`, `repo` equals origin, the issue is `CLOSED`/`COMPLETED` now, the PR is merged now, the marker's `pr=` equals the payload's `pr`, and the schema is exact. Any lookup failure gives `unavailable`.

**C-010 (measuring the saving), merged rule.** There are two layers, and they never stand in for each other.
- CI: a pure `count_spawns` over (wave, subagent_type, job) records, tested on fixtures, plus pins on the wave text. These prove the counting rule and the route text only, and the plan must not cite them as meeting REQ-1456004.
- Acceptance: one live pair of `/sc:issue --create` runs on one frozen description with the same depth and flags, with and without "like 926". Each run's spawn list comes from the session's own record of Agent calls, not from a log the orchestrator writes itself (V1's A5 admits that log is only an instruction). It passes only when the screen and judge counts are equal and there are strictly fewer non-judge spawns. The PR reports that count; V2's 35.6 percent is quoted as a ceiling and never as the saving. Where the session record is stored is UNVERIFIED here, so the plan's first step must locate it.

## 5. Decisions for the merged requirements
1. **Writer step (V1).** A new `settle.sh precedent` step (d2) runs after the audit and before terminal. It is not an item: the `ISSUE`, `TASK`, `CHECK` and `TERMINAL` lines and the `gh issue close` argv stay byte-identical with or without it. It writes after `closed_now` and after `already_closed` alike (the C-003 rule).
2. **Store (V2/V3): one marked comment, no cache.** A scan is either complete or `unavailable`, never `none`, with V3's limits of 30 s per request and 120 s in total. The scan starts at `REGISTRY_EPOCH` (V1) through `since=`, only if the plan's first step confirms that a new comment moves the issue's `updated_at` (V1 A2); otherwise the scan covers the full history.
3. **Entry (V2 JSON, with V1 fields).** `v`, `repo`, `issue`, `pr`, a 40-hex `merge_commit`, `base` (V2); `kind`, `mode`, `area` (V1); `summary` of at most 25 words, checked by `text_refused` (V1); `files` (at most 100) and `files_truncated` from `changedFiles`, as `cmd_evidence` does; `tests` as a subset of `files`; `other_merged_prs` (integers only, new). The whole comment is capped at 48 KiB and goes through the secret-like-text refusal (V3).
4. **Inputs (V1).** `--kind`, `--area` and `--what` are `settle.sh` arguments, like the `--what` of today. There is no registry section in the verdict file (V3's is dropped), so the verdict template is unchanged.
5. **Repeat safety (V3, reusing `post_note`).** The key is (repo, issue, pr). An identical payload gives `already_present`, a different one gives `conflict` and posts nothing, and the comment is read back after posting. A POST whose result is unknown is read again before any retry. The reader skips a key in conflict and reports it; a person repairs it, because closeout never deletes a comment.
6. **An issue with two PRs (new; settles A-004).** There is one entry per PR that closeout carried to a done proof. A PR that merged earlier while the issue stayed open gets no entry of its own; the later entry lists it by number in `other_merged_prs`, taken from the evidence file's merged PR headers. When an issue matches, the reader returns all its valid entries as one precedent, with each file tagged by its PR, and prints `precedent other PRs: #X (files not recorded)`. Nothing is called the complete solution.
7. **Who may author an entry (V3, the exact `settle.sh` rule).** Association `OWNER`, `MEMBER` or `COLLABORATOR` first, then `perm_lookup` with role `admin`, `maintain`, `write` or `triage`, cached once per login. A failed lookup gives `unavailable`.
8. **Kinds (V1, amended).** `sc-issue-protocol/data/precedent-kinds.json` holds kinds and their keywords only, and the thresholds are constants in the script. The writer reads the installed copy, then the project copy, else uses `kind=other why=no_table`. The reader reclassifies an `other` or unknown kind at read time.
9. **Naming a precedent (V2).** Only the phrase `like #<M>` / `like <M>` names one; there is no `--precedent` flag, and `commands/issue.md` is unchanged. A named issue with no note gets V1's derived entry, built read-only from its merged closing PRs and run through the same reader checks.
10. **Create (V2 route, V1 body).** Waves 1, 1a and 1b do not change. A `named` or `kind` match fills only a missing flag, so it skips only that flag worker. The Wave 2 validation and the deep variant step still run on flags the person gave, so V1's R14 skip is dropped. V3's combined worker is dropped, and no agent file is edited. A script appends `Precedent:`, `Precedent files:`, `Precedent tests:` and `Precedent dropped:` to `## Fix approach` (V1 `render`).
11. **Stale check (V2 + V3).** A path is kept only if `git ls-tree <ref> -- <path>` shows mode `100644` or `100755` (a regular file, never `120000`, a symlink) and it passes V1's safe-path rule. `<ref>` is `origin/<B>` in claim and `HEAD` in create. V2's changed-since list is added. Claim's summary block is marked and replaced on a re-claim (V2).
12. **Placement and checks (V2).** The helper is `sc-issue-protocol/scripts/solved_registry.py`, next to its only caller. The writer validates with `jq`, and V2's cross test feeds real `settle.sh` renders into the reader. The closeout text is folded into an existing Will Do bullet in both `closeout.md` and `SKILL.md` (the 100-line pin), and the plugin mirror is regenerated with `make build-plugin`. The saving is measured by the C-010 rule.

## 6. Changed positions
| Id | Round 1 winner | New winner | Reason |
|---|---|---|---|
| X-003 | V3 | V2 | `PROVENANCE.md` line 75: closeout swapped `python3` for `jq` on purpose, so the writer cannot share a Python parser; the reader stays with its caller, and the cross test guards against drift. |
| C-003 | V1 | merged (V1 + V2) | A verdict from this run or a counting done marker is the proof, plus `COMPLETED` and a fresh merge read (settle.sh 1485-1490). |
| C-007 / X-006 | V2 | merged (V2 + V3) | `git ls-tree` mode checks both the base ref (V2) and that the path is a regular file and not a symlink (V3) in one read. |
| C-010 / X-004 | V1 | V3 for acceptance, V1 for CI | A log the orchestrator writes itself is an instruction, not a record (V1 A5). Acceptance needs the session's own record of Agent calls. |
| C-014 | V1 | V1, amended | The thresholds move to code (V3's point), and the reader reclassifies `other` at read time (V2's plugin point). |
