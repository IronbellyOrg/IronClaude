# Diff Analysis: spec Comparison

## Metadata
- Generated: 2026-12-25T14:10:00Z
- Variants compared: 3 (V1 = variant-1-opus-architect, V2 = variant-2-sonnet-refactorer, V3 = variant-3-haiku-qa)
- Total differences found: 37
- Categories: structural (3), content (17), contradictions (6), unique (8), shared assumptions (3)
- Taxonomy level per point is given in brackets: L1 surface, L2 structure, L3 state and guard rules.

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|------|----|----|----|----------|
| S-001 [L1] | Document shape | 7 sections with numbered subsections and tables | 9 sections (0 to 8), short bullets per decision | 5 sections of dense numbered paragraphs, absolute paths | Low |
| S-002 [L2] | Deliverable cut | 7: rules; claim list and collector; labels and stop; decision function; scorer; 60 cases (second collection); freeze and run | 7: plan; collector; one-time collection; labels and stop; decision function; scorer; freeze and run | 6: contract; evidence bundle; labels and stop; decision engine; freeze and scorer; result | Medium |
| S-003 [L2] | Code files | `collect.py`, `preflight.py`, `score.py`, plus `pass_rule.json` | `collect.py`, `preflight.py`, `score.py`; rules live in `plan.md` | `collect.py` and one `runner.py` holding A, B, scorer and hash checks | Medium |

## Content Differences

| # | Topic | V1 Approach | V2 Approach | V3 Approach | Severity |
|---|-------|-------------|-------------|-------------|----------|
| C-001 [L2] | Side A extras | Four stops; also reports, without deciding anything, how many wasted starts had an `out_of_date` accuracy check | Four stops only; one side A | Four stops only; result must say it does not compare with the manual gate | Low |
| C-002 [L3] | Which issue paths count | Full path in title or body that existed on `integration` at T | Any text with a slash; matches a changed file that equals it or ends with it | Literal safe paths from a trustworthy pre-claim text snapshot only, resolved against the tree at claim time | Medium |
| C-003 [L2] | Folders left out of the overlap check | `.dev/` and `.claude/` | `.dev/` | Only `.dev/tasks/` and `.dev/eval-workspaces/` | Low |
| C-004 [L3] | Merged before T gives "close as fixed" when | Dated cross-reference plus closing words, issue not reopened; branch name alone gives "needs a look" | Branch-name rule or closing-word rule | A qualifying covering pull request proven merged before the claim | Medium |
| C-005 [L3] | Case whose past cannot be rebuilt | Stays in; answer "unknown"; a wasted start answered "unknown" counts as missed | Left out before the freeze only when the issue or timeline read failed or the issue text changed after the claim; a force-pushed pull request gives "needs a look" | Stays in; each affected check is "unknown"; never replaced by an easier case | High |
| C-006 [L3] | Claim time T | Claimer's last assignment event in the two hours before the claim comment, else the comment's creation time | Creation time of the first claim comment | Creation time of each claim comment | Medium |
| C-007 [L2] | Case unit and period | One case per issue (earliest claim); claims under 7 days old left out | One case per issue (first claim); claims under 7 days old left out | One case per claim comment, grouped by issue in the report; fixed cutoff 2026-12-25T13:56:01Z; no age rule | Medium |
| C-008 [L2] | How many claims are read | Outcome filter flags candidates; both readers read the flagged ones plus 20 random unflagged; good starts drawn from all claims; at most 30 wasted cases | "Presumed good" when the claim's own branch merged; the rest are read; 30 presumed-good claims checked, one miss drops the filter | Every candidate claim, in batches of 60 | High |
| C-009 [L2] | Label questions | Question 1: did the claim's own work deliver? Then good. Wasted questions follow. | Wasted questions first; "lost later" and "cannot tell" are not scored; good is question 5 | Prose definitions; partial coverage that left useful work is good; unresolved is excluded | Medium |
| C-010 [L3] | Extra pass rule line | New line 4: side B may hold at most one quarter of good starts (holds from lost history not counted) | No new line; "unknown" on a good start counts as a refusal | No new line; every answer other than "claim" on a good start counts as a refusal | High |
| C-011 [L2] | How the 60 seconds is measured | Sum of recorded times of the reads a live check would need, plus the decision | Collector's seconds for that issue, plus one timed read of open pull requests with files, plus the decision | Offline wall time of the replay only; stated as not a promise about live latency | Medium |
| C-012 [L2] | Freeze stages | Rules hashed first (written at top of the labels file); full manifest before the scored run; `sha256sum -c` | Plan hash written to `progress.md` before any collection; full manifest later; `collect.py` frozen as part of side B | One manifest plus a separately recorded root hash; raw evidence included; verified three times | Low |
| C-013 [L2] | Collection in one or two rounds | Round 1 collects the claim list and histories only; pull request details are collected for the 60 cases after GO | One collection of everything before labelling | One collection of everything before labelling | Medium |
| C-014 [L2] | Reader trial | 6 claims first; a person checks labels and tokens | 5 cases also labelled by a person; 2 or more misses replaces that reader with the person | No paid test; human readers | Low |
| C-015 [L3] | Repeat runs | Every case run three times; any difference makes the run invalid | Single run | Single run; reordering input rows must not change answers (test) | Low |
| C-016 [L2] | Where the pass numbers live | `pass_rule.json` | In `plan.md` and `score.py` | In the plan and the runner; no configuration file | Low |
| C-017 [L2] | Early stop output | `result.md` with lines 2 to 5 "not measured: stopped early", ends FAIL; deliverables 4 to 7 closed | Same idea; owner must accept "not measured" for REQ-1673004 | Same idea; also FAIL when the sample is unsuitable (over 60 wasted or under 60 labelled) | Low |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | V3 Position | Impact |
|---|-------------------|-------------|-------------|-------------|--------|
| X-001 [L3] | "Unknown" on a good start | Not a refusal; limited only by the new one-quarter hold line ("side B stops at most 1") | Counts as a refusal ("skip, close as fixed or unknown") | Counts as a refusal, and so does "needs a look" | High |
| X-002 [L3] | A branch named `issue-<N>` alone, open at T | Covers: skip | Covers: skip | Not enough: needs a look; cover needs the branch plus a dated cross-reference, or a proven closing relation | High |
| X-003 [L3] | Is "needs a look" a catch on a wasted start? | No ("holds earn side B no credit") | No ("needs a look earns no catch") | Yes, when its evidenced reason matches the waste category | High |
| X-004 [L2] | Who the two readers are | Claude Haiku and GPT 6 Luna with read-only tools; a person settles splits | Two small models of different families with no tools; a person settles splits and checks every "wasted" | Two people; no model reader | High |
| X-005 [L3] | Issue names no file | "Files not compared"; not "unknown"; the script goes on | "File check not run"; not a failed read | The overlap check is "unknown" | Medium |
| X-006 [L3] | Files a pull request had changed by T | Commits with author date at or before T, files from local git | Commits dated before the claim moment | Commit dates do not prove when a commit reached the branch; needs evidence of the branch head at T, else "unknown" | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | A versioned "state record" as the one seam, and checks as an ordered list of small functions | Medium |
| U-002 | V1 | Good starts drawn from all claims, flagged or not, so the sample keeps the good starts side B is most likely to refuse | High |
| U-003 | V1 | The result says whether changing one label would change the verdict | Medium |
| U-004 | V2 | Opening statement that side A catches almost nothing by construction, so the refusal limit is the bar that matters | High |
| U-005 | V2 | The result lists any catch whose pull request appeared within an hour before the claim comment | Medium |
| U-006 | V2 | Two rules that read text live in the collector, which is therefore frozen as part of side B | Medium |
| U-007 | V3 | Boundary tests for the scorer (2 versus 3 catches of 6, 3 versus 4 of 7, 1 versus 2 refusals, 59.999 versus 60 seconds, zero missed waste) | High |
| U-008 | V3 | Reopened pull requests replayed as open intervals; events with the same timestamp make the affected check "unknown"; path safety rules (no absolute paths, no `..`, no wildcards) | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 [L3] | The files of a pull request that was open at T can be obtained for every such pull request, including ones later closed without a merge (their commits are not in the local history of `integration`) | All three compare issue paths with files of pull requests open at T (C-002, X-006) | High: without them the overlap check is "unknown" for exactly the abandoned work it is meant to find | UNSTATED, promoted |
| A-002 [L3] | Every claim comment marks a worker start. A claim made at a level that starts no worker, or whose worker never ran, is still treated as a "start" | All three use the claim comment as the case unit (C-006, C-007) | Medium: such claims can be neither wasted nor good starts and would dilute the sample | UNSTATED, promoted |
| A-003 [L2] | Later history records clearly enough why a start was wasted for readers to label it with dated evidence | All three require dated evidence for a "wasted" label | High: if records are thin, wasted starts fall into "neither" or "unresolved" and the count drops under 6 | UNSTATED, promoted |

Stated assumptions, not promoted: GitHub dates closed, assigned and cross-reference events (V1, V2 state it); the coordinator may run the collector (all three state it); side A lets nearly every case through (V1, V2 state it).

## Summary
- Total structural differences: 3
- Total content differences: 17
- Total contradictions: 6
- Total unique contributions: 8
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 3, CONTRADICTED: 0)
- Highest-severity items: C-005, C-008, C-010, X-001, X-002, X-003, X-004, X-006, A-001, A-003
- Debated points (the convergence denominator): 3 + 17 + 6 + 3 = 29
