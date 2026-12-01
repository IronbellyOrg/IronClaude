# Registry per claim, snapshot 4ee616f7a807

This file compares, for every completed claim of a public repository with a linked merged pull request, the recorded complexity word with the structural word of the draft subsystem registry (`.dev/estimation/subsystems.json`, sha256 51e25c5a2e2c767aee7deaaaf5794ae3167c9ac2170aa5a0c900e71b9e1dcabf). The registry is a draft proposal for Clay, and the granularity of the registry decides routes: the structural word is `complex` when two or more entries are touched or the security or data-migration flag is set. No complexity cutoff, band or floor is chosen here. The structural word is shown beside the recorded word; it replaces nothing. Every number is computed from the dataset of the snapshot by `.dev/estimation/tools/per_claim.py`.

## Where the launch level, the chain row and the flag come from

Read from `~/.claude/skills/sc-issue-protocol/refs/claim.md` (sha256 b07c5c867c16995a153fce8783f523c71fc29c7ed5f5d4243cbd6df44dc76a71) and `~/.claude/skills/sc-issue-protocol/refs/chains.md` (sha256 ce0e795f89b88273dc4d5d8727ee5d532967fb258d366617b05fcce26743ed76). The recorded complexity word is the word the claim comment holds (`simple`, `medium` or `complex`). The skill's rubric row for it, verbatim:

> | complex | over 16 hours, or more than one subsystem, or a security or data-migration change |

The rule that turns the type, the complexity word and the effort estimate into a launch level (Wave 5 step 3), verbatim:

> 3. Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`.

The default chain rows (`refs/chains.md`), verbatim (the chain column is cut to the row name and tier line here; the file has the full chains):

> Feature, simple | `/model claude-gw-tier2`
> Feature, medium | `/model claude-gw-tier1b`
> Feature, complex | `/model claude-gw-tier1b`
> Bug, simple | `/model claude-gw-tier2`
> Bug, medium | `/model claude-gw-tier1b`
> Bug, complex | `/model claude-gw-tier1b`

How the structural word is mapped onto these rules, and where the skill gives no mapping:

- The skill's launch rule reads the type, the complexity word and the hours. A launch level for the structural word uses the same rule with the structural word in place of the recorded word. The skill has no word `not-complex`; it is treated as `simple` or `medium`, which the launch rule treats alike.
- Chain rows exist for the types Feature and Bug and the words simple, medium and complex. The structural word `complex` gives the row of that word. The word `not-complex` gives no single row: it stands for two rows, simple or medium, and the file says so instead of picking one. This mapping cannot be taken from the skill.
- A type other than Feature or Bug (Task, or no type) is not one of the allowed words, so the rule gives `worktree` and there is no chain row. A claim whose effort is a range has no single number of hours and also gives `worktree`.
- The effort in hours is the claim-time estimate in the record, and the type is the GitHub issue type in the record. The skill's rule reads both from the issue summary, which the dataset does not hold, so an issue with no GitHub issue type shows type none here and gets `worktree`, which can differ from the level the skill gave at the time.

## Source of the security and data-migration flag (UNVERIFIED)

The flag is read from the issue labels security, data-migration. UNVERIFIED: the skill's rubric says "a security or data-migration change" but names no label, so these two label names are an assumption until Clay or the owner confirms them. The raw data of the public repositories holds 198 issues; the labels on them are:

| Label | Issues |
| --- | --- |
| enhancement | 64 |
| bug | 31 |
| issue-watch:trigger | 8 |
| documentation | 2 |

Issues of public repositories that carry one of the two labels: 0; claims in this table whose flag is set: 0. Claims of non-public repositories whose flag is set: 0 of 7 (counts only).

## Counts for public repositories

Claims with a linked merged pull request: 50. Structural word `complex`: 38; `not-complex`: 12. Recorded word `complex`: 24. Claims where the two words differ: 16 (complex against complex, and simple or medium against not-complex, count as the same word).

| Recorded word | Structural not-complex | Structural complex |
| --- | --- | --- |
| simple | 3 | 4 |
| medium | 8 | 11 |
| complex | 1 | 23 |

Paths of these claims' pull requests: 8023 acquired; 852 mapped to an entry (10.62 percent); 7169 ignored under `.dev/` or `.claude/` (89.36 percent); 2 unmapped (0.02 percent). Accounting check per pull request (mapped plus ignored plus unmapped equals acquired): 64 pass, 0 fail, 0 counted separately because their file list is truncated (not counted as passing).

Unmapped paths by top folder (claims that touch one): unmapped:scripts 1; unmapped:tests 1.

## Completed complex claims whose paths map to one entry

Fixed list for this snapshot: claims of public repositories whose recorded word is `complex` and whose paths touch exactly one entry. n 1 of 24 recorded complex claims with a linked merged pull request.

| Claim | Entry | Structural word |
| --- | --- | --- |
| ironbellyorg/ironclaude#450 | issue-watcher | not-complex |

## Claims where the structural word differs from the recorded word

n 16 of 50. Each is also marked DIFFERS in the table below; none is left out.

| Claim | Entries | Recorded word | Structural word |
| --- | --- | --- | --- |
| ironbellyorg/ironclaude#289 | 3 | medium | complex |
| ironbellyorg/ironclaude#290 | 3 | medium | complex |
| ironbellyorg/ironclaude#375 | 2 | medium | complex |
| ironbellyorg/ironclaude#389 | 3 | medium | complex |
| ironbellyorg/ironclaude#450 | 1 | complex | not-complex |
| ironbellyorg/ironclaude#517 | 2 | medium | complex |
| ironbellyorg/ironclaude#599 | 2 | medium | complex |
| ironbellyorg/ironclaude#610 | 2 | simple | complex |
| ironbellyorg/ironclaude#676 | 3 | medium | complex |
| ironbellyorg/ironclaude#703 | 3 | medium | complex |
| ironbellyorg/ironclaude#737 | 2 | medium | complex |
| ironbellyorg/ironclaude#758 | 3 | simple | complex |
| ironbellyorg/ironclaude#834 | 2 | medium | complex |
| ironbellyorg/ironclaude#848 | 8 | medium | complex |
| ironbellyorg/ironclaude#922 | 3 | simple | complex |
| ironbellyorg/ironclaude#926 | 6 | simple | complex |

## Non-public repositories (counts only)

Per-claim rows of non-public repositories are not in this file; they are in a local file that is never committed.

| Repository | Records | Claims with a linked merged pull request | Paths mapped | Paths ignored | Paths unmapped |
| --- | --- | --- | --- | --- | --- |
| (non-public repositories, aggregate) | 7 | 7 | 20 | 109 | 30 |

## Per-claim table

n 50 claims of public repositories with a linked merged pull request. 5 further records have no linked merged pull request and are not listed (they have no changed paths). `Words` says DIFFERS when the structural word differs from the recorded word.

| Claim | Type | Entries | Recorded word | Structural word | Words | Launch level, recorded word | Launch level, structural word | Chain row, recorded word | Chain row, structural word |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ironbellyorg/ironclaude#289 | none | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#290 | none | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#315 | Bug | 4 | complex | complex | same | full (bug) | full (bug) | Bug, complex | Bug, complex |
| ironbellyorg/ironclaude#326 | Feature | 7 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#331 | Feature | 3 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#346 | none | 3 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#352 | none | 1 | medium | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#361 | none | 2 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#375 | Feature | 2 | medium | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, medium | Feature, complex |
| ironbellyorg/ironclaude#384 | none | 8 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#389 | none | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#390 | none | 3 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#393 | none | 1 | medium | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#394 | none | 3 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#438 | none | 5 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#440 | none | 1 | medium | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#441 | none | 2 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#443 | none | 1 | medium | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#450 | none | 1 | complex | not-complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#454 | none | 15 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#472 | none | 1 | simple | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#473 | none | 1 | simple | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#504 | Feature | 3 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#512 | Feature | 3 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#517 | Bug | 2 | medium | complex | DIFFERS | full (bug) | full (bug) | Bug, medium | Bug, complex |
| ironbellyorg/ironclaude#597 | Bug | 1 | simple | not-complex | same | full (bug) | full (bug) | Bug, simple | Bug, simple or medium (the skill has no row for not-complex) |
| ironbellyorg/ironclaude#599 | Feature | 2 | medium | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, medium | Feature, complex |
| ironbellyorg/ironclaude#606 | Feature | 2 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#610 | Task | 2 | simple | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type Task) | no row (type Task) |
| ironbellyorg/ironclaude#624 | Feature | 5 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#638 | Feature | 2 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#651 | Feature | 1 | medium | not-complex | same | full (simple or medium feature of 16 hours or less) | full (simple or medium feature of 16 hours or less) | Feature, medium | Feature, simple or medium (the skill has no row for not-complex) |
| ironbellyorg/ironclaude#668 | Feature | 5 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#669 | Feature | 1 | medium | not-complex | same | full (simple or medium feature of 16 hours or less) | full (simple or medium feature of 16 hours or less) | Feature, medium | Feature, simple or medium (the skill has no row for not-complex) |
| ironbellyorg/ironclaude#676 | none | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#687 | Feature | 5 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#698 | Bug | 3 | complex | complex | same | full (bug) | full (bug) | Bug, complex | Bug, complex |
| ironbellyorg/ironclaude#703 | Task | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type Task) | no row (type Task) |
| ironbellyorg/ironclaude#737 | Bug | 2 | medium | complex | DIFFERS | full (bug) | full (bug) | Bug, medium | Bug, complex |
| ironbellyorg/ironclaude#751 | Bug | 1 | medium | not-complex | same | full (bug) | full (bug) | Bug, medium | Bug, simple or medium (the skill has no row for not-complex) |
| ironbellyorg/ironclaude#758 | Feature | 3 | simple | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, simple | Feature, complex |
| ironbellyorg/ironclaude#764 | Bug | 2 | complex | complex | same | full (bug) | full (bug) | Bug, complex | Bug, complex |
| ironbellyorg/ironclaude#780 | Bug | 1 | medium | not-complex | same | full (bug) | full (bug) | Bug, medium | Bug, simple or medium (the skill has no row for not-complex) |
| ironbellyorg/ironclaude#826 | Feature | 6 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
| ironbellyorg/ironclaude#834 | Feature | 2 | medium | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, medium | Feature, complex |
| ironbellyorg/ironclaude#838 | none | 3 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#848 | Feature | 8 | medium | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, medium | Feature, complex |
| ironbellyorg/ironclaude#879 | none | 2 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
| ironbellyorg/ironclaude#922 | Task | 3 | simple | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type Task) | no row (type Task) |
| ironbellyorg/ironclaude#926 | Feature | 6 | simple | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, simple | Feature, complex |
