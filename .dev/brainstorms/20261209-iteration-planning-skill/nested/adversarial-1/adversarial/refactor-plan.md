Status: complete

# Refactoring Plan: Merge into Base (Variant A)

## Overview

- Base: Variant A (`variant-1-opus-architect.md`, opus:architect, 680 lines, 13 sections); combined score 0.9330 and 71 of 137 debate points (`base-selection.md`).
- Incorporating strengths from: Variant B (`variant-2-sonnet-analyzer.md`, sonnet:analyzer, 41 points won) and Variant C (`variant-3-haiku-backend.md`, haiku:backend, 10 points won); 10 points no variant won; the 5 shared assumptions (1 REJECT, 4 QUALIFY); and the invariant probe (9 HIGH and 18 MEDIUM findings unaddressed by the debate).
- Planned changes: 82. Changes 1 to 53 come from debate points (every B and C point and every NONE point that needs text, plus the merge notes on points the base won); Changes 54 to 77 from the invariant probe (27 findings, three pairs merged: INV-004 with INV-016, INV-027 with INV-025, INV-028 with INV-029); Changes 78 to 82 from the shared assumptions A-001 to A-005.
- Risk level: Medium overall (30 Medium, 52 Low, none High; see "Risk Summary").

**Split between the three merge workers.** Each worker applies every change whose primary target is in its range, and every "Also touches" part of any other change that lands in its range. The table names the changes with parts in each range so nothing is missed.

| Worker | Range | Primary changes | Parts from other changes that land in this range |
|---|---|---|---|
| 1 | front matter, sections 1 to 4 | 1 to 16 | 3 (numbering of sections 1 to 4); 23 (4.2 `status` row); 30 (4.2 `writes` row); 41 (1.1 "Who may run it"); 56 (3.1 wave 10); 62 (3.1 wave R, 3.3); 63 and 64 (1.1 Resume and Usage stops; 4 opening paragraph); 66 (4.2 `handoff` rule); 67 (3.1 wave 11 "Ends when"); 70 (4.3); 78 (3.1 wave 0 "Ends when"); 80 (new 4.7); 82 (3 opening "Quiet" sentence); 36 (3.4 Dropped row "Step 9") |
| 2 | sections 5 to 9 | 17 to 43 | 3 (numbering of sections 5 to 9); 4 (7.3, 9.2 G5); 6 (7.4); 7 (7.4, 7.6); 9 (7.5 `pairs`); 10 (7.4, 7.5); 11 (6.1, 7.6); 12 (7.5); 13 (6.6); 14 (7.4, 7.5); 15 (8.2); 22 and 45 (8.2 `story.md`); 44 (7.5); 54 (7.5, 9.2 G11); 55 (9.6, 7.5); 56 (7.5); 57 (9.3, 8.2, 7.5); 58 (new 9.5a, 7.5); 60 (new 6.9, 7.6); 61 (7.5); 62 (7.5, 8.2); 63 (7.2, 7.5); 64 (7.5, 7.9); 65 (6.1 item 2a); 66 (7.4, 7.5); 67 (7.8, 9.2 G13); 68 (7.5, 6.3); 69 (5.4); 71 (7.8, 5.4); 72 (7.5, 7.9); 73 (5.5, 7.6); 74 (7.8); 76 (7.10); 77 (7.5); 78 (7.5, 8.2); 79 (5.3, 5.5); 82 (7.10) |
| 3 | sections 10 to 13 | 44 to 53 | 3 (numbering of sections 10 to 13); every edit any change names for sections 12.1 and 12.3 (most changes add one test row or code); 9 (13 Q5); 14 (13 Q8); 22 (11.1 M26, 11.2 row 5, 13 Q3); 24 (11.2 row 2, 13 Q10); 26, 27, 28, 29, 36, 55, 56, 57, 63, 72 (10.1 run folder rows); 30 (10.2, 13 Q7); 36 (11.1 M5); 37 (10.2); 40 (11.1 M20, 13 Q11); 41 (11.2 row 12); 42 (11.1 M19); 61 (new 10.4a); 69 (12.4); 75 (13 Q12, 12.3 opening); 76 and 82 (11.2 row 3) |

Every change states its source (variant, section, line numbers read for this plan, and debate point ids), its target (base section and V1 line), the approach, the rationale with the tally result and the advocates' notes, and its risk. Where a change quotes incoming text, the "Text" block is that text, adapted only where the change says so.

## Planned Changes

Reading key for every change: "V1 line N" is a line of `variant-1-opus-architect.md` (the base), "V2 line N" of `variant-2-sonnet-analyzer.md`, "V3 line N" of `variant-3-haiku-backend.md`; "R2-A", "R2-B", "R2-C" are the round 2 advocate files under `debate/`; "tally" is `debate/tally-round2.md`. Every change names its primary target section; "Also touches" lists the other sections the same change edits, with the exact edit, so the merge worker that owns that range applies that part. "Text" blocks are the exact words the merged specification must carry (adjust only markdown table pipes and the sub-section numbers of Change 3).

### Sections 1 to 4 (merge worker 1)

### Change 1: State the founding finding in the front matter (from Variant B)
- **Source**: Variant B, front matter, V2 line 5 (last sentence); debate point S-001.
- **Target**: Base front matter, the "Design stance" paragraph (V1 line 9) (append).
- **Approach**: append one sentence at the end of the Design stance paragraph.
- **Text**: "The design rests on one finding of the procedure review: the 31 failed reviews were rule and live-state failures, never mis-rankings (PR 7.1), so the skill is built from rules, checks and gates, not from scores."
- **Rationale**: S-001 won by A 3 of 3 (tally), and all three advocates' notes say "merge B's founding finding" (R2-A, R2-B, R2-C S-001 notes).
- **Risk**: Low: one added sentence.

### Change 2: Complete the citation key and name the gap each row answers (from Variant B)
- **Source**: Variant B, front matter key, V2 line 5; debate points S-002 and S-003.
- **Target**: Base front matter, source key (V1 line 7) (replace), and every requirement table with a Source column in sections 1, 2, 4, 5 and 6 (light edit).
- **Approach**: replace V1 line 7 with the text below; in each Source cell of a requirement row that answers one of the gaps M1 to M34 and does not already name it, append `; answers M<n>`. Add no new column.
- **Text** (replaces V1 line 7): "Source short names used below: **PR** = `procedure-review.md` (this folder, with section number); **M<n>** = gap n of PR section 9; **P** = `PROTOCOL-RELEASE-PLANNING.md` (427 lines); **PA** and **PB** = the PROCESS files of run A (Iteration 3) and run B (Iteration 4), with line number; **IC R<n>** = rule n of `ic-skill-rules-and-models.md`; **dA to dH** = the digests under `digests/`; **H R<n>** = Clay's ruling n in digest H; **SB** = this folder's `seed-brief.md`; **CC** = `enrichment/codebase-context.md`; **ID** = IronFlow `release-plan-20261208/briefs/01-identity-file.md`. A fact with none of these is marked UNVERIFIED."
- **Rationale**: S-002 and S-003 went to B 3 of 3 (tally): distinct short prefixes keep citations checkable, and a per-row trace lets a reviewer check each requirement against its gap. The base already uses `PB` (V1 lines 179, 184, 191, 199, 251) without defining it; this change fixes that.
- **Risk**: Low: citation text only.

### Change 3: Number the sub-parts of every section (from Variant B)
- **Source**: Variant B, numbered sub-parts 8.1 to 8.5, 10.1 to 10.5, 12.1 to 12.5; debate point S-004.
- **Target**: every section 1 to 13 of the base (restructure). Each merge worker numbers only the sections of its own range.
- **Approach**: turn each bold run-in label (for example "**Verbs**", "**Rulings**", "**At the cap.**") into an H3 heading `### <section>.<n> <label>`, using exactly the list in "Cross-Section Consistency Rules", rule 1. New sub-parts added by later changes take the number that list gives them. Cross references become "section 7.5" form.
- **Rationale**: S-004 went to B 3 of 3: "Numbered sub-parts (8.1, 10.3, 12.4) can be cited exactly; A uses bold labels" (R2-B S-004 note).
- **Risk**: Medium: touches every section; a wrong number breaks a cross reference. Mitigation: the canonical list is the only source.

### Change 4: Close the waits as four wait kinds; the review cap applies to every review target (base fix)
- **Source**: debate points C-007 (A wins, with the X-023 fix), X-023 (B wins: A has a second review-cap wait at wave 4), C-016 (A keeps the link synthesis review); R2-A item 8; R2-C C-007 note.
- **Target**: Base section 1, row "Waits" (V1 line 24) (replace the Requirement cell).
- **Text**: "every wait on the person ends with one line that starts exactly `DECISION NEEDED:`. There are four wait kinds only: **approval** (wave 10); **review cap**, which applies to every review target (the link synthesis review at wave 4, the plan and handoff review at wave 9, and a refresh review at wave R); **branch role** (wave 0, a role that resolves nowhere, section 4.6); and **publication hand-off** (wave 12). Nothing else waits on the owner; every other person-facing outcome is a stop with a code and a result block."
- **Also touches**: section 7.3, exit code 5 row: "end the message with one `DECISION NEEDED:` line (one of the four wait kinds of section 1)". Section 9.2 G5 On failure: "rulings and a rebuild; at the cap, the review-cap wait of section 9.5". Section 12.1 row `test_iteration_plan_protocol.py`: replace "`DECISION NEEDED:` named only for the four waits of section 1" with "`DECISION NEEDED:` named only for the four wait kinds of section 1, pinned by kind, never by wave number".
- **Rationale**: X-023 tally B 3 of 3: "Inside A the wave 4 review adds a cap wait outside the list (conceded); fix A by wait kinds per target" (R2-A X-023 note). C-007 stays A because a closed list is testable once kinds replace wave numbers (R2-A, R2-C C-007 notes).
- **Risk**: Low.

### Change 5: Widen the Will Not Do list (base fix with Variant B and C wording)
- **Source**: Variant B, section 1 Will Not Do (V2 line 22: "file issues; write ClickUp; ... supervise story agents"); Variant C, section 6 rule 2 (V3 line 114: "Never stop or transfer a live session automatically"); debate points C-010 (A), C-037 and X-007 (A, C's prohibition retained), C-083 (NONE).
- **Target**: Base section 1, the "**Will Not:**" bullet (V1 line 30) (append). The command's Boundaries get the same words (IC R22).
- **Text** (insert before the final period of V1 line 30): "; create an issue of any kind; write to ClickUp; start, supervise, stop, steer or hand over a story agent or a running session (a plan owner change is never an instruction to a running session)".
- **Rationale**: C-010 is A's (most complete), but the R2-C C-037 and X-007 notes say "retain V3's separate prohibition on controlling a live session"; C-083 is a non-contest in which all three leave supervision to the coordinator; B names issue filing and ClickUp, which A's list covers only indirectly.
- **Risk**: Low.

### Change 6: Canonical issue identity, with prefix keys as the display alias (from Variant C)
- **Source**: Variant C, section 2, V3 line 38; debate point C-012 (C, 3 of 3); R2-A item 20, R2-B item 17, R2-C item 21. Change 70 (INV-023) adds the repository rename and case rules; apply both.
- **Target**: Base section 2, paragraph "Identity of an issue across repositories" (V1 line 44) (replace).
- **Text**: "**Identity of an issue across repositories.** An issue's canonical identity is the pair (repository node id, issue number), with the issue's own node id stored beside it for writes; the repository's full name is kept as a display fact. The display key `<KEY>-<number>`, where `<KEY>` is the repository's key in the config (section 4), is an alias for people and file names only and never chooses an API target. One module (`lib/keys.py`) parses, formats and resolves keys and canonical identities; no other code splits or builds either. `check cards` and `build map` refuse a display key that maps to two issues, two keys for one issue, an unknown key, and an issue node id that belongs to a different repository than its pair says. Offset keys (offset plus number) are not supported: five-digit keys were read as plain numbers, and planning key 20013 was checked against the wrong repository after publication (PR 11 row "Stale outside facts"). Owner-facing text never shows a key or a number alone (Change 7)."
- **Also touches**: section 7.4 `lib/keys.py` Rule cell: "no other code splits or builds a key or a canonical identity; a node id must belong to its repository". Section 12.1 `test_keys.py`: add "a node id of another repository is refused; two keys for one issue are refused".
- **Rationale**: C-012 went to C: identity separate from display, with A's prefix scheme kept as the display alias (R2-A C-012 note; R2-C note: "drop unevidenced offset migration and display A's prefixes"). B conceded that offsets 1000 apart collide once a repository passes 1000 (R2-B New evidence 11).
- **Risk**: Medium: `lib/keys.py` changes role; tables keyed by `<KEY>-<number>` keep it as the display column.

### Change 7: A pull request reference form (from Variant B)
- **Source**: Variant B, section 2, V2 line 38; debate point C-013 (B, CHANGED for A and C).
- **Target**: Base section 7.4 `lib/render.py` row (V1 line 297) (replace the first clause) and the end of the section 2 identity paragraph (append).
- **Text**: "an issue is always `<repository> #<number> (<one-line title>)` and a pull request is always `<repository> PR <number> (<one-line title>)`; neither is ever a bare number."
- **Also touches**: section 7.6 check MAP-19 (Change 33 numbering): "No bare issue or pull request number in owner-facing text (H R52)".
- **Rationale**: C-013 tally B 3 of 3: story Scope lines name pull requests, and A's render rule covered issues only (R2-A New evidence 9).
- **Risk**: Low.

### Change 8: Read input issue types and parent chains as facts (from Variant C)
- **Source**: Variant C, section 2, V3 lines 30 to 36; debate point C-011 (A wins; R2-C note: "retain C's preservation of actual input issue types").
- **Target**: Base section 2, after the "Every repository in scope" paragraph (V1 line 46) (append).
- **Text**: "**Input issue types.** Issue types and parent chains of the input issues are read in wave 1 as facts and shown in the epic and feature files. An existing epic or feature issue may be linked from the epic or feature file; the skill never creates one, and owner epics are planning groups, not GitHub issue types."
- **Rationale**: C-011 stays A (umbrella, board item and blocked-by link named as objects) with C's preservation rule merged.
- **Risk**: Low.

### Change 9: Wave 4 ends with a logged `no-pairs` when there is no candidate pair (from Variant B)
- **Source**: Variant B, section 13 item 5, V2 line 522; debate point C-017 (B, 3 of 3); invariant probe INV-026 (ADDRESSED, with the note that `ends_4` must then skip the synthesis review).
- **Target**: Base section 3, wave 4 row, "Ends when" cell (V1 line 58) (replace).
- **Text**: "either `pairs` found no candidate pair and wrote one `no-pairs` line to `record.md` (no slice worker and no synthesis review run), or every slice report passes; adjustments are applied to plan files only; a second `apply links` changes no file; and the synthesis review passed or the review-cap wait of section 9.5 applies".
- **Also touches**: section 7.5 `pairs` row: add "with no candidate pair it writes `no-pairs` and no slice; `ends_4` then requires no report and no review". Section 13 Q5 Recommendation: replace "A small iteration simply gets one slice and one worker." with "A small iteration gets one slice and one worker; an iteration with no candidate pair ends wave 4 with a logged `no-pairs`." Section 12.1 `test_checks_cards_buckets_links.py`: add "no candidate pair gives `no-pairs` and `ends_4` passes without a review".
- **Rationale**: tally C-017 B: "A logged `no-pairs` skip is explicit and cheap; A spends a worker on an empty slice" (R2-A, R2-B notes).
- **Risk**: Low.

### Change 10: One organization, with an explicit fork-parent refusal (from Variant C)
- **Source**: Variant C, section 4, V3 lines 67 and 81; debate point C-023 (C, 3 of 3).
- **Target**: Base section 4.2 Fields: rows `organization` (V1 line 106) and `allowed_owners` (V1 line 107); JSON example line `"allowed_owners"` (V1 line 145) (replace and delete).
- **Approach**: delete the `allowed_owners` row and its example line; replace the `organization` Rule cell.
- **Text** (`organization` Rule cell): "owner of the Project and of every configured repository; owner names are compared without regard to case. At wave 0 `intake` reads each configured repository's fork parent; a repository whose owner is not `organization`, or that equals the discovered fork parent of another configured repository, is `E-ITER-REPO-REFUSED`, which keeps a fork's public parent out by construction."
- **Also touches**: section 4.2 `repositories[].repo` Rule cell: "owner equals `organization`". Section 7.4 `lib/gh.py` row: replace "refuses an owner outside `allowed_owners`" with "refuses an owner other than `organization`". Section 7.5 `intake` row: "owner not `organization`, or a fork parent (exit 4, `E-ITER-REPO-REFUSED`)". Section 12.1 `test_gh.py`: "an owner other than `organization` is refused". Section 12.3 `E-ITER-REPO-REFUSED` When cell: "a repository owner other than `organization`, or a discovered fork parent".
- **Rationale**: tally C-023 C: "One organization plus an explicit fork-parent refusal; A's owner list is unrequested generality" (R2-A, R2-B notes).
- **Risk**: Low.

### Change 11: Access per member for every repository; the stricter of config and live read binds (from Variant B)
- **Source**: Variant B, section 4 `members[].access` (V2 line 94) and section 6 rule A (V2 line 146); debate point C-026 (B, 3 of 3). Change 65 (INV-011) adds the rule for an unreadable live value; apply both.
- **Target**: Base section 4.2 row `people[].push` (V1 line 124) (replace); section 6.1 item 2 (V1 line 235) (replace).
- **Text** (field row): "`people[].access` | object | one entry for every configured repository key, each `write`, `read` or `none`; a missing or unknown repository key is `E-ITER-CONFIG-INVALID` | M2; H R47, R49, R63".
- **Text** (section 6.1 item 2): "They have `write` access to the story's repository. Access is read live at wave 0: for the writer account by `gh api repos/<owner>/<name>` (`.permissions.push`, the read that explained Ironeye#13 on 2 Dec, dD 6), for the others by the collaborator permission endpoint `gh api repos/<owner>/<name>/collaborators/<login>/permission`. The stricter of the config value and the live value binds, and every disagreement is listed in the approval brief under 'Access mismatches' (H R47: access changes during a run). When the live read fails, item 2a (Change 65) applies."
- **Also touches**: JSON example (V1 lines 155 and 157): replace `"push": ["APP", "OPS"]` with `"access": {"APP": "write", "OPS": "write"}` and `"push": ["APP"]` with `"access": {"APP": "write", "OPS": "read"}`. Section 4.3 Validation: replace "a `push` or `handoff_home` key that names no repository" with "an `access` map that misses a repository or names an unknown one, a `handoff_home` key that names no repository". Section 7.6 MAP-13: "every owner has `write` access to the story's repository (stricter of config and live)". Every other "push" wording that means this field becomes "write access".
- **Rationale**: tally C-026 B: every repository per member with the stricter of config and live read binding; A kept the config value when the live read failed (R2-B note); a config assertion is not permission evidence (R2-C note).
- **Risk**: Medium: a field rename that crosses sections 4, 6, 7 and 12.

### Change 12: A configured writer account checked at wave 0 (from Variant B)
- **Source**: Variant B, section 4 `writer` (V2 line 99), G1 (V2 line 241), `E-ITER-WRITER` (V2 line 438); debate point C-027 (B, 3 of 3).
- **Target**: Base section 4.2 (insert a row after `people[].capabilities`); section 4.3 Validation, last sentence (replace a clause).
- **Text** (new row): "`writer` | person id | the person whose login is the GitHub account that writes after approval; the account `gh` runs as is read at wave 0 and must equal that login, else `E-ITER-WRITER` (exit 4) before any other read | M2; dD 6".
- **Text** (Validation, replaces "and the authenticated account is recorded as the writer for wave 11"): "and the authenticated account equals the configured `writer`'s login (`E-ITER-WRITER`, exit 4, otherwise)."
- **Also touches**: JSON example: add `"writer": "ana",`. Section 7.5 `intake` row: add "`gh` account not the configured `writer` (exit 4, `E-ITER-WRITER`)". Section 12.1 `test_config.py`: "a `writer` that names no person is refused". The code is in the Change 49 list.
- **Rationale**: tally C-027 B: a configured writer checked against the running account stops a wrong account before any work (R2-A, R2-C notes).
- **Risk**: Low.

### Change 13: Light profile with closed exclude tags (from Variant B)
- **Source**: Variant B, section 4 `light_profile` (V2 line 96) and rule W (V2 line 152); debate point C-030 (B, 3 of 3). Invariant probe INV-018 (LOW; settled here because the field is edited anyway).
- **Target**: Base section 4.2 row `light_profile` (V1 line 128) (replace); section 6.6 (V1 line 259), the sentence that starts "A story passes the light profile" and the ceiling clause (replace).
- **Text** (row): "`light_profile` | object, required when any person is `light` | `sizes` (subset of XS to XL), `max_share_percent` (0 to 100, a ceiling and never a target), `max_stories` (integer or null), `exclude` (list from the closed set `architecture-change`, `dependency`, `shared-scope`, `security`, `permission`, `ruleset`, `worker-contract`, `design-shaping`, `owned-by-other`; an unknown tag is `E-ITER-CONFIG-INVALID`) | M3; `split4.sh` rule W (dB 3c); H R31, R43, R56, R67".
- **Text** (section 6.6): "A story passes the light profile when its size is in `sizes` and it matches no tag in `exclude`. Each tag is matched from data and defined once in `data/vocabulary.json`: `architecture-change` when the card's architecture change is not `none`; `dependency` when the story has an unmet dependency; `shared-scope` when it is in a `merge-scope` or `same-owner` pair; `permission` when its gate kind is `permission`; `owned-by-other` when its card `area` is owned by another person; `design-shaping`, `security`, `ruleset` and `worker-contract` when the card's `needs` holds a capability tag of that name (UNVERIFIED that Iteration 4's cards would have carried those tags; a team that uses one of these four declares it in `capability_tags`). The ceiling is the lower of `max_share_percent` of the selected set, rounded down, and `max_stories` when it is not null; a ceiling of 0 gives the light person no story through this rule."
- **Also touches**: JSON example: replace `"allow_dependencies": false, "allow_shared_scope": false` with `"exclude": ["dependency", "shared-scope", "design-shaping"]`. Section 12.1 `test_assign.py`: add "each exclude tag with one story it removes; 10 percent of 8 stories gives a ceiling of 0".
- **Rationale**: tally C-030 B: "Nine closed exclude tags encode Clay's light-load rulings directly" (R2-A, R2-B notes). A's two booleans become two of the tags.
- **Risk**: Medium: four tags rest on `needs` tags whose real use is UNVERIFIED.

### Change 14: Branch roles: identity file, then a config map, never the live default (from Variant B, corrected by the invariant probe)
- **Source**: Variant B, section 4 "Branch roles and the identity file" (V2 line 104); debate points C-076 and X-011 (B, 3 of 3), C-077 (A: every story's base is the `daily` role; R2-C note: do not equate daily with the default); invariant probe INV-010 (HIGH; Change 59 carries its test).
- **Target**: Base section 4.1 row "Branch names" (V1 line 97) (replace third cell); new sub-section 4.6 (insert after the shape example); section 7.4 `lib/branches.py` row (V1 line 298) (replace).
- **Text** (4.1 third cell): "each repository's identity file (ID); until a repository has one, the `repositories[].branches` map of this config, which is refused for any repository whose identity file is found, so there is never a second source".
- **Text** (new `### 4.6 Branch roles and the identity file`): "The skill's text, refs, templates and generated files use role words only (`daily`, `staging`, `release`, the vocabulary of ID; its file name and format are UNVERIFIED). `lib/branches.py` resolves each needed role of each repository in this order: (1) the repository's identity file, read as section 4.7 says (Change 80); (2) the config field `repositories[].branches`, an object from role word to branch name, allowed only while that repository has no identity file (`E-ITER-CONFIG-INVALID` when both exist); (3) an approver `branch-role` ruling recorded at the branch-role wait. A role that none of these resolves stops wave 0 with `E-ITER-ROLE-UNRESOLVED` (exit 5, the branch-role wait). The live default branch is never used as the `daily` role or any other role: it is recorded in `facts.json` as a fact and shown beside the resolved name when the two differ, because in IronClaude itself the default branch is `master` while daily work targets `integration` (R2-B New evidence 5). Every resolved name keeps its source (identity file and commit, config, or ruling id). Every story's base is its repository's `daily` role; the handoff read point is `handoff.read_role`."
- **Text** (`lib/branches.py` Rule cell): "identity file first (format UNVERIFIED), then the config `branches` map (refused when an identity file exists), then a `branch-role` ruling; never the live default branch; every resolved name keeps its source".
- **Also touches**: section 4.2: add row "`repositories[].branches` | object, optional | role word to branch name; refused for a repository whose identity file exists | M30; X-011". Section 4.4: add "Branch names appear only in the external config, in identity files and in generated files." Section 7.5 `intake` row and every other place: `E-ITER-BRANCH-UNRESOLVED` becomes `E-ITER-ROLE-UNRESOLVED`. Section 12.1 `test_branches.py`: replace "identity file, then live default for `daily` only, then a ruling" with "identity file, then config map, then a ruling; never the live default; a map plus an identity file is refused". Section 13 Q8 Recommendation: replace "else the live default branch for `daily` only, else a `branch-role` ruling from the approver at wave 0 (one wait per run until the identity file lands)" with "else the config `branches` map (refused once an identity file exists), else a `branch-role` ruling from the approver at wave 0; the live default branch is recorded but never resolves a role". Section 13 Q8 Research: replace "each repository's default branch (dG 2.4)" with "each repository's daily branch; whether each was also the default branch is UNVERIFIED, and it is not true of IronClaude today (R2-B New evidence 5)".
- **Rationale**: tally C-076 and X-011 B: a config map before any default works today and is refused once an identity file exists (R2-B, R2-C notes). C-077 stays A with the note that `daily` must not silently mean the GitHub default (R2-C). INV-010 (HIGH) shows both A and B ended their chains at the live default.
- **Risk**: Medium: a new config field and a changed resolver that rest on the identity-file format (UNVERIFIED).

### Change 15: Ship a placeholder example config, refused as shipped (from Variant B)
- **Source**: Variant B, section 4 (V2 line 77) and section 8.2 `team.example.json` row (V2 line 225); debate point C-022 (A wins; "adopt B's `team.example.json` refused as shipped", R2-A and R2-B notes).
- **Target**: Base section 4, after the shape example (V1 line 169) (append).
- **Text**: "The skill ships `templates/team.example.json` with placeholders only (`<org>`, `<login>`, `<repo>`). `lib/config.py` refuses any value that still holds a placeholder (`E-ITER-CONFIG-INVALID`), so the shipped file is refused as shipped. The default config path stays `~/.config/superclaude/iteration-plan.json`."
- **Also touches**: section 8.2 inventory: add row `team.example.json` (class: config example; filled by the person; checker: `test_config.py`). Section 12.1 `test_config.py`: add "refused as shipped; accepted after a fixture substitution".
- **Rationale**: C-022 stays A (user-level default, missing file stops) with B's example file merged.
- **Risk**: Low.

### Change 16: Tunable constants live in one data file (from Variant B)
- **Source**: Variant B, section 8.1 T5 (V2 line 195) and 11.2 C2 (V2 line 378); debate points C-086 and X-014 (B).
- **Target**: Base section 4, paragraph "Not in the config on purpose" (V1 line 133) (replace).
- **Text**: "Not in the config on purpose: the card batch size (14), the links slice size (24), the number of shared title words that makes a candidate pair (`overlap_title_words`, 3), the quiet time (90 seconds) and the worker deadline (20 minutes, Change 76) live in `data/thresholds.json`, read by the scripts and pinned by a test, because they never changed between runs (dB 3d); a maintainer may change one with its reason written next to it. There is no capacity, no weight table (section 5) and no model setting (Q11)."
- **Rationale**: one source for constants (B T5); the pair-score threshold of 6 is dropped by Change 24.
- **Risk**: Low.

### Sections 5 to 9 (merge worker 2)

### Change 17: Name the four kinds of action that replace weights (from Variant B)
- **Source**: Variant B, section 5, V2 line 112; debate point C-034 (B, CHANGED for A and C).
- **Target**: Base section 5.1 "Weights or tier rules" (V1 line 173) (insert after its first sentence).
- **Text**: "Weighing therefore has four kinds of action: **filter** (in or out, with a closed reason), **tier** (the in reasons `ready`, `after-dependency` and `answered-in-work`, which set ready order), **sort key** (order inside a feature) and **gate** (never overridden by a recommendation). No recorded defect was a mis-ranking (PR 7.1, ranks 1 to 8), so nothing here needs a score."
- **Rationale**: tally C-034 B 3 of 3: "B's four-action framing and its 'no defect was a mis-ranking' evidence (V2 line 112) is the best-argued no-weights decision" (R2-A note). B's "tier" is mapped to A's in reasons because A has no separate tier step.
- **Risk**: Low.

### Change 18: Dependency grammar with `completion`, evidence on every edge and world-state waits (from Variant C)
- **Source**: Variant C, section 5, V3 line 101; debate point C-040 (C, 3 of 3; A's own factor row credits run B with a "completion constraint", V1 line 194).
- **Target**: Base section 5.3 factor row "Dependencies", "This design" cell (V1 line 194) (replace with "one grammar, section 5.6"); new sub-section 5.6 (insert after 5.5 Order).
- **Text** (new `### 5.6 Dependency grammar`): "`refs/dependencies.md` and `data/vocabulary.json` hold one grammar. Every edge is a record `{from, to, kind, scope, condition, evidence}`, and `evidence` is required on every edge (a card line, a link report row, a live blocked-by link or a ruling id). Kinds: `hard` (a whole-story launch prerequisite; the only kind closure runs over); `partial` (`scope` names the exact part that waits; the story joins the lane with 'only <part> waits' and never gets a whole-story launch check); `conditional` (`condition` states a testable condition; skipped for order and shown until resolved); `completion` (constrains finishing, not launching: the story may start, and its story file carries a 'Finish after <reference>' line); `after-state` (a world-state wait, recorded as `{story, predicate, evidence, resolver}`, where `resolver` names the person or event that settles it; it sets the start line 'after ...'); and `planned-order` (an owner's sequencing). An unknown external prerequisite stays visible and is never marked complete without live evidence."
- **Also touches**: section 7.5 `check buckets` row: "every dependency line parses as an edge record of section 5.6 and carries evidence". Section 7.6 MAP-4: "(`conditional` and `completion` skipped)"; MAP-5: "`after-state` rows say 'after ...' and name their resolver". Section 8.2 `story.md` Output: add "a 'Finish after' line for each `completion` edge" to the start checks part. Section 12.1 `test_checks_cards_buckets_links.py`: add "an edge with no evidence is refused; a `completion` edge does not order a lane".
- **Rationale**: tally C-040 C: "Evidence on every edge plus `completion` and world-state waits with a resolver; A and B lack `completion`" (R2-B note).
- **Risk**: Low.

### Change 19: Order inside a feature: selected work first and the kind tie-break (from Variant B)
- **Source**: Variant B, section 5 "Order inside a feature" (V2 line 134); debate point C-042 (B, 3 of 3).
- **Target**: Base section 5.5 Order (V1 line 226), the sentence that starts "inside a feature" (replace).
- **Text**: "inside a feature, a same-person prerequisite or merge-scope partner first, then a selected story before any later-iteration item the feature names for context, then Priority (Urgent to Low), then the card `kind` (gap, then enhancement, then bug; H R3), then the number of issues it unblocks (more first), then Complexity (Simple to Complex), then Size (XS to XL), then the key."
- **Also touches**: section 5.2 card table: if P's 18 judgment fields do not already hold `kind` (UNVERIFIED; V2 line 134 calls it "the card `kind`"), add the row "`kind` (new) | closed `gap`, `enhancement`, `bug` or `other` | Clay's ranking by gap, enhancement, bug (H R3)" and change "21 judgment fields" to the new count everywhere (section 8.2 `card-file.md` row).
- **Rationale**: tally C-042 B: "Adds Clay's R3 kind tie-break (gap, enhancement, bug) with its citation; A omits it" (R2-A note).
- **Risk**: Low.

### Change 20: A story nobody can write leaves the plan as `no-writer` (from Variant B)
- **Source**: Variant B, section 6 rule A (V2 line 146); debate point C-045 (B, CHANGED for B; R2-B and R2-C notes: add `no-writer` to the closed reasons).
- **Target**: Base section 5.4 selection rules table (V1 lines 206 to 222) (insert a rule 15, renumber the old rule 15 to 16); section 6.1, the paragraph that starts "A story with no candidate" (V1 line 239) (replace).
- **Text** (new rule row): "| 15 | repeated over every in row, whatever its reason: no person passes the candidate filter of section 6.1 (active, `write` access, capabilities cover the card's `needs`) | out `no-writer`, with the missing access or capability per person in `detail` |". The old rule 15 becomes "| 16 | repeated to a fixpoint: an in row with a `hard` dependency on an open issue that is out | out `behind-left-out` with the key it waits on |".
- **Text** (section 6.1 paragraph): "A story with no candidate never reaches `assign`: `select` rule 15 puts it out as `no-writer`, and the approval brief lists it with the missing access or capability, so the owner can grant access instead (H R47). If `assign` still finds a selected story with no candidate (an input changed after `select`), it exits 1 with `E-ITER-NO-OWNER` and the run resumes at wave 5."
- **Also touches**: section 5.4, sentence after the table (V1 line 224): "the closure check of rule 15" becomes "the checks of rules 15 and 16". Section 7.5 `select` row Reads: add "config and `facts.json` (live access)"; `assign` row: "exit 1 `E-ITER-NO-OWNER` when a selected story has no candidate (inputs changed after `select`)". `data/vocabulary.json`: add `no-writer`. Section 9.2 G7 On failure: "`E-ITER-NO-OWNER`: resume at wave 5". Section 12.1 `test_select.py`: add "a story nobody can write is out `no-writer`, also when carried over or owner-added". Section 12.3 `E-ITER-NO-OWNER` row (Change 49).
- **Rationale**: tally C-045 B: "a listed exit with a reason code is deterministic and visible" and simpler than A's session ruling plus resume (R2-A, R2-B notes). Making it a pass over in rows keeps carried-over and owner-added issues from reaching `assign` with nobody to take them; only references to select rule 15 change number.
- **Risk**: Medium: renumbers one selection rule.

### Change 21: Keep run A's "already answered on GitHub" check (from Variant B)
- **Source**: Variant B, section 13 item 4 (V2 line 517); debate point C-081 (B, 3 of 3).
- **Target**: Base section 5.2 card table, row `open-questions` (V1 line 182) (replace Change cell); section 7.5 `check cards` row (append).
- **Text** (`open-questions` Change cell): "one line per open question: question, kind (`scope`, `design`, `safety` or `gate`), and one of: a recommended answer, `not-now`, `issue-owner-decides`, or `answered <link to the issue comment that answers it>`".
- **Text** (`check cards`, append): "; a question marked `answered` without a link to a comment on that issue".
- **Also touches**: section 8.2 `qa-checks/plan.txt` (row `prompt-qa.md`): add the check line "For a sample of cards whose questions carry a recommended answer, read the issue's comments live and confirm the question was not already answered there; record the keys sampled." Section 12.1 `test_checks_cards_buckets_links.py`: "an `answered` question with no comment link is refused".
- **Rationale**: tally C-081 B: "Keeps run A's 'already answered on GitHub' check that run B lost, inside `check cards`" (R2-B note); run A's round 1 review found decision 16 already answered on 17 Nov (V2 line 515).
- **Risk**: Low.

### Change 22: Time projections are a non-goal; the claim produces the estimate (from Variant B)
- **Source**: Variant B, section 5 "Time" (V2 line 138), section 11 M26 (V2 line 363), section 13 item 3 (V2 line 512); debate points C-080 and C-082 (B, 3 of 3); A conceded (R2-A item 10).
- **Target**: Base section 6.8 "Rule 12 against R39 and R42" (V1 line 263), the sentence that starts "This version shows no time figure" through "the approval brief may show its projection per person as information, labelled with its source and date, and `check map` still refuses it as a reason." (replace).
- **Text**: "This version shows no time figure and builds no projection: an evidence-based projection (R39, R42, issue 721) is a deliberate non-goal of this skill, and `check map` refuses a time figure as a reason. IronClaude already estimates hours per piece at claim time (`src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`, checked in this worktree), so every story file says 'the claim produces the estimate' and gives no number."
- **Also touches**: section 11.1 row M26: verdict "non-goal", cell "rule 12 governs planning; the per-story estimate belongs to the claim's estimator (section 6.8, Q3)". Section 11.2 contradiction 5: replace "whose projection may be shown as labelled information only" with "and this skill shows no projection". Section 13 Q3 Recommendation: delete "When the issue 721 estimator exists, the brief may show its projection as labelled information." and keep the ask-once to Clay. Section 8.2 `story.md`: the expected-route part carries "the claim produces the estimate".
- **Rationale**: tally C-080 and C-082 B: "Non-goal is the honest verdict and points to the claim's existing estimator; A marks M26 designed in with nothing built" (R2-B note).
- **Risk**: Low.

### Change 23: Leaving and left people: never candidates, bundles move, removals exact (from Variant C)
- **Source**: Variant C, section 6 rule 6 (V3 line 118); debate points C-046 and X-009 (C), X-008 (A: reallocation by theme bundle without a per-story ruling). Change 60 (INV-025 and INV-027) supplies the row-per-login rule.
- **Target**: Base section 6.7 "The leaving person" (V1 line 261), the sentence "After approval, `apply` writes one `assignee-remove` row for every open issue in every configured repository still assigned to that login (H R66, R68; 19 removals in run B, dD 6) and lists each removal the writer account cannot make, as run B could not remove one on a repository where the writer had only pull access (dD 6, 6 Dec row)." (replace); section 4.2 row `people[].status` (V1 line 121), Rule cell (replace).
- **Text** (section 6.7): "Removals are exact: `apply-plan.tsv` holds one `assignee-remove` row per issue and login, each listed by name in the approval brief, never a sweep. A `leaving` person's login is removed only from the stories this plan gives to someone else (Change 60). A `left` person's login gets one proposed row for every open issue in every configured repository still assigned to it (Change 60); the approver drops any one row with an `assignee-keep` ruling before approving (H R66, R68; 19 removals in run B, dD 6). Each removal the writer account cannot make goes to `restricted-writes.md` with the person who can make it, as run B could not remove one on a repository where the writer had only read access (dD 6, 6 Dec row)."
- **Text** (`people[].status` Rule cell): "`leaving` and `left` get no new story; their GitHub assignment is ignored by assignment rule 4; their removals are exact rows (section 6.7)".
- **Also touches**: section 12.1 `test_assign.py`: replace "a leaving person's assignee is ignored" with "a leaving person's assignee is ignored and their stories move by theme bundle"; `test_apply.py`: add "no removal without its own row; an `assignee-keep` ruling drops one row".
- **Rationale**: tally X-009 C: "Exact approved removals only; A blanket-removes, B removes `left` logins from every open issue" (R2-B note); A conceded (R2-A items 5 and 19). X-008 stays A: a leaving person is never a candidate and their work moves by theme bundle (R2-C item 13).
- **Risk**: Medium: the removal scope is a writes question; Change 60 settles the out-of-plan rows.

### Change 24: Candidate pairs: three shared title words or any other signal (from Variant B)
- **Source**: Variant B, section 7 `iter_prepare.py` (V2 line 171) and 11.2 C2 (V2 line 378); debate points C-086 and X-014 (B, 3 of 3); A conceded the outcome (R2-A item 14).
- **Target**: Base section 7.5 `pairs` row (V1 line 314), the clause "plus the run B score (shared path 3, identifier 2, title word 1, reference 5) at a threshold of 6 (`xlink-pairs.sh`, dB 1d)" (replace).
- **Text**: "a pair is a candidate when any one signal holds: a card declares it, one issue references the other, the two share at least `overlap_title_words` (3, `data/thresholds.json`) meaningful title words, they name the same file path, or they name the same identifier".
- **Also touches**: section 11.2 contradiction 2: "three shared title words, one constant `overlap_title_words` in `data/thresholds.json`, as one signal beside declared pairs, explicit references, shared paths and shared identifiers; no source gives the false-positive rate of two (UNVERIFIED which is better), and the person can lower it after a run". Section 13 Q10 Recommendation: replace "neither title-word threshold is kept, because the scored pair rule of wave 4 replaces both" with "three shared title words, as one signal among several, in one constant the person can lower". Section 12.1 `test_checks_cards_buckets_links.py`: "three shared title words alone make a pair; two do not".
- **Rationale**: tally C-086 and X-014 B: "A's score of 6 drops three title words plus one identifier (5)" (R2-B note).
- **Risk**: Low.

### Change 25: An exclusive run lock whose stale recovery proves no writer remains (from Variant C)
- **Source**: Variant C, section 7 (V3 line 152); debate point C-053 (C, 3 of 3). Change 63 (INV-005) widens the lock to the run and adds `--take-over`.
- **Target**: Base section 7.2, first bullet (V1 line 271), the clause "holds `<run>/run.lock` (pid and start time) for its run, and refuses with `E-ITER-RUN-LOCKED` (exit 4) while another live process holds it" (replace).
- **Text**: "holds `<run>/run.lock`, an exclusive lock created atomically that records the session id, the process id, the host and the start time, and refuses with `E-ITER-RUN-LOCKED` (exit 4) while another holder exists. A stale lock is removed only when the run can prove no writer remains (the recorded process is gone on the recorded host and every worker that session started is accounted for, Change 63); a lock is never removed because it is old."
- **Also touches**: section 12.1 `test_state.py`: add "an old lock whose process is alive is kept; a lock is never removed for age".
- **Rationale**: tally C-053 C: "an exclusive lock whose stale recovery must prove no writer remains, never by age; A's pid lock is close" (R2-A note).
- **Risk**: Low.

### Change 26: The current snapshot pointer moves only when a new snapshot is complete (from Variant C)
- **Source**: Variant C, section 7 `pull` (V3 line 133) and resume (V3 line 154); debate point C-054 (C, 3 of 3, "add A's second live count").
- **Target**: Base section 7.5 `pull` row (V1 line 306), Writes and Checks cells (append).
- **Text**: "Each pull writes a new `snapshot/<stamp>/`; `snapshot/current`, one line naming the stamp, is rewritten last and only when the second live count per repository equals the snapshot. A failed, partial or rate-limited pull leaves the previous complete snapshot current, and every later verb reads the snapshot that `snapshot/current` names."
- **Also touches**: section 10.1 run folder table, first snapshot row: add `snapshot/current`. Section 12.1 `test_pull_and_refresh.py`: add "a failed pull leaves `snapshot/current` unchanged".
- **Rationale**: tally C-054 C (R2-A, R2-B notes: "add A's second live count").
- **Risk**: Low.

### Change 27: Store each verb's result as a receipt; define the generation (from Variant C)
- **Source**: Variant C, section 7 common contract (V3 line 128); debate point C-050 (A wins; all three notes: "store results in C's per-verb receipt").
- **Target**: Base section 7.2, bullet "Wave end checks" (V1 line 275) (append).
- **Text**: "Each verb stores its result as a receipt `receipts/<stamp>-<verb>.json` holding `verb`, `generation`, `input_hashes`, `output_hashes`, `status` and `errors`, written by that verb only; `lib/state.py` rebuilds `state.json` from the receipts at the start of every verb, so no verb edits another verb's file. A **generation** is a counter that `build map` increments each time it writes a `plan/map.json` whose bytes differ from the last one; reviews, findings (Change 57) and approvals name the generation they saw."
- **Also touches**: section 10.1 run folder: add row "`receipts/` | one receipt per verb call | each verb its own file". Section 12.1 `test_state.py`: add "`state.json` rebuilt from the receipts equals the recorded one".
- **Rationale**: C-050 stays A ("one `ends_<wave>()` per row pinned by A's test"); C's receipt is "the storage format, not the acceptance predicate" (R2-C note).
- **Risk**: Low.

### Change 28: `--rebuild` backs up the old output first (from Variant B)
- **Source**: Variant B, section 7 `iter_prepare.py` (V2 line 171); debate point C-056 (B, 3 of 3).
- **Target**: Base section 7.2, third bullet (V1 line 273) (replace).
- **Text**: "A verb that builds a worker file refuses to overwrite one a worker has started (`E-ITER-OVERWRITE-REFUSED`, exit 4) unless run with `--rebuild`, which first copies the existing output to `backup/before-<verb>-<n>/` and logs the copy in `record.md` (the `prepare-xlink.sh` guard, dB 1d; run B lost four chunk reports to a re-run in the wrong mode, PR 7.2)."
- **Also touches**: section 10.1 run folder: add row "`backup/before-<verb>-<n>/` | outputs saved before a `--rebuild` | the rebuilding verb". Section 12.1 `test_checks_cards_buckets_links.py` or a new case in `test_state.py`: "a started file is not overwritten without `--rebuild`; `--rebuild` keeps the old file in `backup/`".
- **Rationale**: tally C-056 B: "`--rebuild` copies the old output first, a recovery path A lacks". The folder is named `backup/`, not B's `snapshots/before-*`, so it cannot be confused with the base's GitHub `snapshot/` folder.
- **Risk**: Low.

### Change 29: An apply journal with intent, drift and no blind retry (from Variant C)
- **Source**: Variant C, section 10, V3 lines 206 to 211; debate point C-069 (C, 3 of 3); A conceded (R2-A item 16). Change 71 (INV-024) makes assignees a set; Change 56 (INV-003) makes `apply-plan.tsv` an input written before approval.
- **Target**: Base section 7.8 "`apply`, row by row" (V1 line 338), the clause "then for each row: reads the current value, writes only when it differs, retries once, reads it back." (replace).
- **Text**: "then for each row, in the journal `apply-journal.tsv`: every row has an action id made from the generation, the canonical issue, the operation and the desired value. Before each network call `apply` appends an `intent` row; after it, the observed result. Statuses are closed: `intent`, `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed`. `apply` reads the current value first: the desired value is `already-correct` and nothing is written; the value observed at plan time (the `observed` column of `apply-plan.tsv`) is written over and read back; any third value is `drift`, is never overwritten and is listed for the person. A call that times out is never repeated blindly: `apply` reads the value again and decides by the same three cases. On resume, every action whose last journal row is `intent` is settled the same way. Independent actions continue after a failure; nothing is reversed automatically."
- **Also touches**: section 10.1 run folder row `apply-plan.tsv ...`: add `apply-journal.tsv` (writer `apply`). Section 12.1 `test_apply.py`: add "intent is written before the call; a timeout followed by a read of the desired value is `verified` with no second write; a third value is `drift` and is not overwritten; a journal cut after each call resumes safely (V3 line 290)". Section 12.3: add `E-ITER-WRITE-DRIFT` (Change 49).
- **Rationale**: tally C-069 C: "Intent persisted before each call, a third value never overwritten, no blind retry after a timeout" (R2-B note).
- **Risk**: Medium: replaces the core write loop; its set semantics come from Change 71.

### Change 30: Six write kinds, each a config switch and an approval word; blocked-by links only for hard edges (from Variant A with Variant B's switch)
- **Source**: debate point C-068 (A, CHANGED for B and C; notes: "Write `hard` edges only, with B's class switch and approval class", R2-B; "Merge B's class approval and C's journal", R2-C); Variant B, section 4 `writes` (V2 line 100) and 10.1 (V2 lines 303 to 313).
- **Target**: Base section 7.8, first sentence (V1 line 338) (replace); section 4.2 (insert a row after `handoff`).
- **Text** (section 7.8 first sentence): "`apply-plan.tsv` has one row per write, of six kinds: `board-add`, `iteration`, `assignee-add`, `assignee-remove`, `blocked-by` (a `hard` dependency between two approved stories; never `partial`, `conditional` or `completion`, never to an issue outside the plan) and `blocked-by-remove` (only a link this skill wrote, Change 74)."
- **Text** (section 4.2 row): "`writes` | object, optional | one boolean per write kind of section 7.8 (`board-add`, `iteration`, `assignee-add`, `assignee-remove`, `blocked-by`, `blocked-by-remove`), each default `true`; a kind switched off is never planned, and the approval line can drop a kind for one run (section 9.6) | U-008; Q7".
- **Also touches**: section 10.2 Board writes: the list of what `apply` writes names the six kinds. Section 13 Q7 Recommendation: append "Each kind is a config switch and a word the approval line can drop, so the person opts in twice; whether `blocked-by` is on for the first run is the person's decision (closing list of section 13)."
- **Rationale**: C-068 went to A because Clay asked for blocked-by links (procedure-review line 220) and A writes only `hard` edges between approved stories; all three notes ask for B's per-kind switch and approval class.
- **Risk**: Medium: defaults to writing links, which a wrong link turns into a claim stop (V2 line 313); the person's decision list carries it.

### Change 31: Rulings record the value they replace; no ruling lifts the review cap (from Variant C and Variant B)
- **Source**: Variant C, section 6 overrides row (V3 line 121, `before` and `after`); debate points C-047 (A wins, "merge C's before and after fields", R2-A and R2-B notes), X-003 (B: no fourth review).
- **Target**: Base section 7.5 row `ruling add` (V1 line 323), Writes cell (replace); section 7.9 rulings table (V1 lines 342 to 356) (delete one row, add one row, edit the approval row); section 7.5 row `prepare qa` (V1 line 311), Checks cell (replace).
- **Text** (`ruling add` Writes): "one appended row: id, time, kind, key, before, value, reason, source, by, supersedes; `before` is the value the ruling replaces, read from the plan when it is recorded, empty when there is none".
- **Text** (rulings table): delete the `review-extra` row. Add the row "`assignee-keep` | approver | drops one proposed `assignee-remove` row (issue and login) before approval | none (section 6.7)". Replace the approval row with "approval (`ruling approve`) | the approver's typed line (section 9.6) | wave 10; written to `approvals.tsv`, never to `rulings.tsv` (Change 55) | the chat-only approvals of both runs (dD 5)".
- **Text** (`prepare qa` Checks): "a fourth round of one target is refused (exit 5, `E-ITER-REVIEW-CAP`) with the open blocking findings listed (section 9.5); no ruling lifts the cap".
- **Also touches**: section 12.1 `test_rulings.py`: add "`before` is filled from the plan; `review-extra` is an unknown kind".
- **Rationale**: C-047 stays A (per-kind recorder rules enforced by script) with C's before and after evidence (the `value` column is the after). X-003 B 3 of 3: "No fourth review matches the IronClaude cap (HOW-WE-WORK line 60)"; A conceded (R2-A item 1).
- **Risk**: Low.

### Change 32: Every TSV has a schema read through one module (from Variant B)
- **Source**: Variant B, section 8.4 (V2 line 229) and T5 (V2 line 195); debate point C-062 (B, 3 of 3).
- **Target**: new sub-section 8.4 (insert after 8.3); section 7.4 library modules table (insert a row).
- **Text** (new `### 8.4 Data file schemas`): "Every TSV of the run has a header row and a schema in `data/tsv-schemas.json` (column names, types, closed values). `lib/tables.py` reads and writes every TSV only through that schema and refuses a row with a wrong column count or an unknown closed value; `check map` and `check handoffs` therefore never parse a TSV by position."
- **Text** (module row): "`lib/tables.py` | read and write every run-folder TSV | only through `data/tsv-schemas.json`; no other code opens a TSV (run B's TSVs had no header row, dC 6)".
- **Also touches**: section 12.1: add to `test_state.py` "a TSV row with a wrong column count is refused".
- **Rationale**: tally C-062 B: "`data/tsv-schemas.json` with every read and write going through it; A only promises header rows" (R2-A note).
- **Risk**: Low.

### Change 33: Give every producer check an id and a "From" column (from Variant B)
- **Source**: Variant B, section 9 check catalogue (V2 lines 250 to 285: P1 to P17, H1 to H12 with a From column); debate point S-007 (B, 3 of 3).
- **Target**: Base section 7.6 `check map` (V1 lines 332 to 334) and 7.7 `check handoffs` (V1 line 336) (restructure each into a table).
- **Approach**: keep every check of the base, in the base order, as one table row with columns ID, Check, From. IDs are `MAP-1` to `MAP-22` for the 22 `check map` checks (the base numbers kept) and `HND-1` to `HND-13` for the `check handoffs` assertions in the order the base lists them (hard prerequisite, partial line, lane predecessor, phrases absent, phrases present, epic preflight, records equal files equal map, one epic per person, links resolve, decided answers equal rulings, `--repo` in every `gh` command, message links resolve, every witness fails). The From cell names the run B check each generalizes (`check-workmap.py` n, `check-handoff-regressions.py` a to i, `check-epic-files.sh` n, dD 4) or the gap it answers. Add three rows from Variant B: "MAP-23 | every `rulings.tsv` row has a kind from the closed list, a reason, a source and a `by` that is a person id or `session`; an approver-only kind quotes the approver's words | V2 line 269 (P16)"; "HND-14 | each story's Branches line equals the role resolved for its repository in `facts.json`; no branch name appears that is not a resolved value | V2 line 279 (H6)"; "HND-15 | `README.md` states the run id, the read point and 'start only when the files are on the read point' | V2 line 285 (H12)".
- **Also touches**: section 8.5 owner-facing style and every other place: "`check map` checks 18 to 20" becomes "MAP-18 to MAP-20". Section 9.2 G8 Passes when: "every check MAP-1 to MAP-24 passes" (MAP-24 comes from Change 73); G9: "HND-1 to HND-15 pass on the new tree and every kept witness fails". Section 12.1 `test_map.py`: "every MAP id with one fixture that fails it"; `test_handoffs.py`: "every HND id with one fixture that fails it".
- **Rationale**: tally S-007 B: "P1 to P17 and H1 to H12 carry ids and a From column tracing each check to run B; A's 22 checks are prose" (R2-B note).
- **Risk**: Medium: a rewrite of two long passages; the check content must not change.

### Change 34: Record the resolved iteration option id (base fix)
- **Source**: debate point C-003 (A wins; notes: "record the resolved id", R2-A; "retain the resolved id internally", R2-C; "freeze and display the resolved id in the approval package", R2-C item 16).
- **Target**: Base section 7.5 `intake` row (V1 line 305), Writes cell (append); section 8.2 `approval-brief.md` row (V1 line 385) (append).
- **Text** (`intake`): "`facts.json` records the target iteration's board title and its resolved option id; every later verb, `apply` included, uses that id, never the title".
- **Text** (`approval-brief.md`): "the target iteration's title with its resolved option id on the first lines".
- **Rationale**: C-003 stays A (people type titles, the title is resolved live and refused if absent); the id is recorded so a renamed option cannot change the target.
- **Risk**: Low.

### Change 35: Templates in three folders by who fills them; only stub-first files carry a Status line (from Variant B)
- **Source**: Variant B, section 8.1 rules T1 to T4 (V2 lines 191 to 194) and the 8.2 inventory columns (V2 line 202); debate points C-059 and S-009 (B, 3 of 3).
- **Target**: Base section 8.1 Markers paragraph (V1 line 362), from "Every template for a file that a worker or the session fills" to "the only exemption the protocol test allows." (replace); section 8.2 inventory table (V1 line 364) (add two columns).
- **Text** (8.1): "Templates live in three folders, by who fills them. `templates/` holds class A, files a worker or the session fills in place: `record.md`, `card-file.md`, `buckets.md`, `theme-additions.md` (Change 62), `links-report.md`, `qa-report.md`, `recheck-log.md`. `templates/prompts/` holds class P, worker prompts a script fills before a worker starts: `prompt-card.md`, `prompt-merge.md`, `prompt-links.md`, `prompt-qa.md`, `prompt-recheck.md`, and the check lists `qa-checks/*.txt`. `templates/build/` holds class B, files one verb builds whole in one pass: `epic.md`, `feature.md`, `story.md`, `readme.md`, `overview.md`, `message.md`, `restricted-writes.md`, `plan-record.md`, `approval-brief.md`, `publish-brief.md`, `status.md`, `drift.md`, `result.md`. A template uses only the marker of its class: `{{RF_PLACEHOLDER:name}}` and `<!-- fill -->` in class A, `@@NAME@@` in class P, `{{NAME}}` in class B. Only class A starts with `Status: incomplete`, is copied as a stub and filled in place; the flip to `Status: complete` is made by the checker verb with `--complete <file>`, only when its checker exits 0 and `iterplan quiet <file>` exits 0 (section 7.10), never by the worker. Class P and class B carry no Status line. The skill's protocol test applies the shape of the coordinator's `check_templates_stub_first` (`tests/skills/test_coordinator_protocol.py` lines 183 to 204: first line `Status: incomplete`, at least three `## ` headers each followed two lines later by `<!-- fill -->`, a last-line comment naming `Status: complete`, no dash, no absolute path) to this skill's `templates/*.md` only, and its own checks to the two sub-folders (class P: no `@@` left after filling; class B: no Status line, no unfilled `{{NAME}}`). Whether `card-file.md` and `links-report.md` fit the three-header rule is UNVERIFIED; if not, this skill's test keeps the first-line, last-line, dash and path rules for them and says why."
- **Text** (8.2): add columns "Class" (A, P or B, as above) and "Written to" (the run-folder or handoff path of the output, taken from the existing Output cell), after the Template column.
- **Also touches**: section 12.1 `test_iteration_plan_protocol.py`: replace "stub-first templates with only the four handoff exemptions (IC R19)" with "class A templates in `templates/*.md` pass the stub-first shape and class P and class B pass their own checks (IC R19)". Section 12.5 item 2: "`templates/` in three folders (`templates/`, `templates/prompts/`, `templates/build/`) with `qa-checks/` under `templates/prompts/`". Section 7.10 Workers: a worker never changes the Status line.
- **Rationale**: tally C-059 B: "Three folders keep prompts and published files out of the stub-first class; A's test text contradicts A's own rule (V1 lines 362, 531)" (R2-A, R2-B notes); the coordinator test reads only its own folder (R2-A item 2).
- **Risk**: Medium: moves every template and changes who flips the Status line.

### Change 36: One `PLAN.md` plan-and-decisions record (from Variant B)
- **Source**: Variant B, section 8.2 `plan-record.md` row (V2 line 212) and 10 (V2 line 295); debate point C-061 (B, 3 of 3); A conceded (R2-A item 6).
- **Target**: Base section 8.2 inventory (insert a row after `overview.md`); section 7.5 `build map` row (V1 line 319), Writes cell (replace `plan/map.md` with `PLAN.md`).
- **Text** (inventory row): "`plan-record.md` | B | 7 | `PLAN.md` in the run folder, the plan and decisions record, 12 sections: 1 the plan in one table (story, owner, lane, start line, gate); 2 set in this iteration (order, owner, what is needed first, why in); 3 questions answered inside the work with their recommended answers; 4 assignment and the rule of each story; 5 dependencies and lanes; 6 themes and proposed theme owners; 7 duplicates and overlaps; 8 left out, by reason, with counts; 9 carried over from the ending iteration; 10 Priority changes shown, not written; 11 every ruling and gate; 12 not verified, changes since the snapshot, branch roles with source, what happens after approval | `build map` | MAP-3 and MAP-16".
- **Also touches**: section 7.6 MAP-3: "`PLAN.md` sections 1 and 5 equal `map.json` (story id, link, start line, lane, gate)". Section 10.1 run folder: `plan/` list drops `map.md`; add `PLAN.md` with writer `build map`. Section 3.4 Dropped table, row "Step 9": "Replaced by `PLAN.md` (the plan and decisions record) and the approval brief, both built by script". Section 11.1 M5: add "section 8.2 (`PLAN.md` section 3)".
- **Rationale**: tally C-061 B: "One `PLAN.md` is the 'plan and decisions record' the seed lists (seed line 25); A spreads it over several files" (R2-A note). `PLAN.md` replaces `plan/map.md` so the same facts are not written twice; it is not published (Change 44).
- **Risk**: Medium: removes a file other text names; the merge worker must replace every `map.md` mention.

### Change 37: Restricted writes name the capability, the refusal and the person who can make them (from Variant C)
- **Source**: Variant C, section 10, V3 line 213; debate point C-070 (C, 3 of 3).
- **Target**: Base section 8.2 row `restricted-writes.md` (V1 line 384), Output cell, the part "why these remain, one row per write with the person whose access can make it" (replace).
- **Text**: "why these remain; one row per write: the issue as `<repository> #<number> (<one-line title>)` with its link, the write kind, the capability it needs (Project write, or write or triage on the repository), the refusal observed (the live permission read or the API answer), the proposed person (the story's owner when their live access covers it, otherwise every person whose live access covers it) and the current read-back; no token and no bypass command".
- **Also touches**: section 10.2 Board writes: "`restricted-writes.md` (each write the writer account could not make, with the capability, the refusal and the proposed person)".
- **Rationale**: tally C-070 C: "Required capability, observed refusal and proposed owner per row make the most actionable restricted list" (R2-A note); B's "first member in config order" is arbitrary (R2-B note).
- **Risk**: Low.

### Change 38: Answers live in the owner message itself (from Variant C)
- **Source**: Variant C, section 8, V3 line 183; debate point C-074 (A wins; "merge C's 'not buried in a linked file'", R2-A and R2-B notes).
- **Target**: Base section 8.2 row `message.md` (V1 line 383), Output cell (append) and Checker cell (append).
- **Text** (Output): "; every answer the person needs is in the message itself, never only in a linked file".
- **Text** (Checker): "; each 'what needs you' item carries its answer lines inline (HND-12)".
- **Rationale**: C-074 stays A (checked and finalized with apply results) with C's rule merged.
- **Risk**: Low.

### Change 39: A status file's "Checked at" comes from its own live read (from Variant B and C)
- **Source**: Variant B, `status-report.md` (V2 line 223); Variant C, contradiction 11 (V3 line 273); debate point C-092 (A wins; "merge B's equality check", R2-B; "preserve source/check times and generation as fields", R2-C item 31).
- **Target**: Base section 8.2 row `status.md` (V1 line 387), Output and Checker cells (append).
- **Text** (Output): "; a 'Checked at' line copied from the receipt of the live read this call made, never typed; the read time of each fact; the generation".
- **Text** (Checker): "; the 'Checked at' line equals the receipt's read time".
- **Rationale**: C-092 stays A (only the `status` verb writes status files, from live reads, one new file per call); B's equality check and C's fields make the read time checkable.
- **Risk**: Low.

### Change 40: Record every model and say that dropping the pin needs the person's yes (from Variant B)
- **Source**: Variant B, section 1 Model (V2 line 21) and section 13 item 11 (V2 line 552); debate point C-078 (B, 3 of 3).
- **Target**: Base section 8.2 rows `record.md` (V1 line 366) and `approval-brief.md` (V1 line 385) (edit); section 13 Q11 Recommendation (V1 line 674) (append).
- **Text** (`record.md`): replace "the session's model per Q11" with "the models of the session and of every worker and reviewer it started (Q11)".
- **Text** (`approval-brief.md`): replace "first line the plan hash and the session's model" with "first line the plan code, the session's model and the reviewer's model".
- **Text** (Q11, append): "Dropping the pin departs from Clay's ruling H R13, so it needs the person's yes before the skill ships; it is first in the list of decisions that belong to the person (end of section 13)."
- **Also touches**: section 11.1 M20: "designed in, as a record and not a pin; the departure from H R13 needs the person's yes (Q11)".
- **Rationale**: tally C-078 B: "Drops the pin openly, records models, and flags the departure from Clay's R13 as needing the person's yes" (R2-B note).
- **Risk**: Low.

### Change 41: Approval is one exact line typed by the approver in this session (from Variant B)
- **Source**: Variant B, section 9 opening rule (V2 line 235) and G5 (V2 line 245); debate points C-063, C-093 and X-005 (B, 3 of 3); A conceded (R2-A items 1 and 11). Invariant probe INV-019 (LOW, recorded).
- **Target**: Base section 9.2 row G12 (V1 line 413) (replace Passes when and Who may pass it); section 9.6 "Approval is bound to what was reviewed" (V1 line 423) (insert the grammar after its first sentence); section 7.5 row `ruling approve` (V1 line 324) (replace the signature and Checks).
- **Text** (G12 Passes when): "`ruling approve` records the approver's message, which holds exactly one approval line (section 9.6), with the time, the plan hash and the write kinds approved". **Who may pass it**: "the approver only, by a line typed in this session; a relayed message, a coordinator's summary or another agent's message is never consent; the session never approves".
- **Text** (9.6 grammar): "The approval line is `approved ap-<run id>-plan-<plan code>`, where the plan code is the first 12 hex characters of the plan hash (Change 55), optionally followed, each after one space, by `without <kind>[,<kind>]` (write kinds of section 7.8 not to write in this run), `no-publish`, and `accept-findings <id>[,<id>]` (section 9.5). A bare 'yes', a bare 'approved' or a paraphrase is refused with `E-ITER-APPROVAL-REFUSED`, and the session prints the exact line to type. The form follows IronClaude's `cli/issue_pipeline/approval_line.py`, which a skill cannot import (package code is not installed with a skill), so `lib/rulings.py` holds its own grammar; it is not that file's regex and compares 12 of the 64 hex characters (INV-019, LOW)."
- **Text** (`ruling approve` row): signature "`ruling approve --message M --at T --by ID`"; Checks "exit 4: `--by` is not the approver (`E-ITER-NOT-APPROVER`); no valid approval line, an unknown kind or an `accept-findings` the rule of section 9.5 forbids (`E-ITER-APPROVAL-REFUSED`); the plan code is not the current one (`E-ITER-APPROVAL-STALE`); wave 9 has not ended and no capped acceptance applies (`E-ITER-REVIEW-STALE`)".
- **Also touches**: section 1 row "Who may run it": append "Approval is only the approver's line typed in the session that runs it (section 9.6)." Section 8.2 `approval-brief.md`: append "it ends with the exact approval line to type, built by `brief`". Section 11.2 contradiction 12: "authority is only the approver's typed approval line, kept verbatim with the time, the plan code and the kinds; a paraphrase or a relay is refused". Section 12.1 `test_rulings.py`: add "a bare yes, a wrong plan code, an unknown kind and a non-approver are each refused".
- **Rationale**: tally X-005 B: "Approval only in words typed in this session; a relayed message is never consent, and A's own gate rule says so (V1 line 398)" (R2-B note); C-093 B: "An exact typed line with plan code refuses a paraphrase and a relay"; C-063 B: the plan hash already covers the action list and destination (R2-B item 23).
- **Risk**: Medium: changes the approval interface; Change 55 defines what the plan code hashes.

### Change 42: At the review cap: no fourth review, a recorded acceptance that never passes the gate, no reset (merge of B and C)
- **Source**: debate points C-064 (NONE: "merge B's no fourth review and `accept-findings` with C's no-reset rule", R2-A; "an explicit separate disposition that never marks FAIL as PASS", R2-C item 29), X-002 (B, with a refusal of Safety findings, R2-B item 20), X-003 (B), X-004 (C). Changes 57 and 58 (INV-004, INV-016, INV-009) give the exact counting and acceptance rules.
- **Target**: Base section 9.5 "At the cap" (V1 line 421) (replace); section 9.3 "The review loop" (V1 line 417), the clause "opened by one cause (the first build, a refresh, or the owner's rulings at wave 10)" (replace).
- **Text** (9.5): "After the third review of a loop with blocking findings still open, `prepare qa` refuses a fourth round (exit 5, `E-ITER-REVIEW-CAP`). There is no fourth review, by ruling or otherwise (`HOW-WE-WORK.md` line 60: stop after 2 fix cycles and decide with the open blocking findings). The review gate is not passed and is never recorded as PASS. The open blocking findings head the approval brief, each with its id (section 9.3), and the session ends its message with a `DECISION NEEDED:` line whose answers are: (a) approve with `accept-findings <id>[,<id>]`, allowed only under the rule of section 9.5a (Change 58); or (b) change an input (a ruling, a card fix or `--refresh`) and rebuild, which keeps each unchanged finding's review count (Change 57). No one else can lift the cap (P rule 6)."
- **Text** (9.3 clause): "opened by one cause only: the first build or a refresh (Change 57)".
- **Also touches**: section 11.1 M19: "section 9 (loops, cap, no fourth review, no reset, no exempt change)". Section 12.1 `test_state.py` or a new `test_review_cap.py` row (Change 48): "a fourth round is refused; `ends_9` is never PASS at the cap".
- **Rationale**: no variant alone was right (C-064 NONE, 3 of 3): A allowed a fourth review and a relayed approval A's own verbs could not record (R2-A item 17), B let a refresh restart the cap (conceded, R2-B item 8), C allowed another round. X-003 B, X-004 C.
- **Risk**: Medium: a gate rule; its limits are in Changes 57 and 58.

### Change 43: Say plainly what the gates do not cover (from Variant B)
- **Source**: Variant B, section 9, V2 line 287; debate point S-008 (A wins; "merge B's 'what the gates do not cover' paragraph", all three notes). Invariant probe INV-013 (ADDRESSED through this merge).
- **Target**: new sub-section 9.7 (append at the end of section 9).
- **Text** (new `### 9.7 What the gates do not cover`): "Cards are worker judgments, so a wrong judgment that is consistent passes every script, and only the live reads of a review or the approver catch it (P section 8). The approval gate cannot prove who typed the approval line: a script cannot tell whether the approver or the session typed the words; the mitigations are the exact line, the plan code, `--by` checked against the config, and the brief telling the approver to type the line themselves. No gate watches running story agents (M23, section 11)."
- **Rationale**: S-008 stays A (one gate row per wave with passer and on-failure) with B's limits paragraph, which INV-013 counts as the stated limit.
- **Risk**: Low.

### Sections 10 to 13 (merge worker 3)

### Change 44: Publish only what story agents and owners read (from Variant B)
- **Source**: Variant B, section 10.2 (V2 line 317); debate point C-072 (B, 3 of 3).
- **Target**: Base section 10.3 "The published handoff" (V1 line 449), the list "`README.md`, `epics/`, `features/`, `stories/`, one `map.json` (run B published `stories.json` and `work-map.json`, two copies of the same facts, dC 5.1), `restricted-writes.md` and `RECORD.md` (the record without raw facts, quotes or snapshots)" (replace).
- **Text**: "`README.md`, `epics/`, `features/`, `stories/` and `restricted-writes.md`: the files story agents and owners read, and nothing else. `map.json`, `PLAN.md` and `record.md` stay in the run folder (run B published `stories.json` and `work-map.json`, two copies of the same facts with no named reader, dC 5.1)".
- **Also touches**: section 7.5 `build handoffs` Writes: "`handoff/` (README, epics, features, stories, `restricted-writes.md`)". Section 7.5 `publish-prep` Writes: "`publish/<handoff folder>/` (the reviewed tree)". Section 13 Q1 Recommendation: delete "with the record's summary published as `RECORD.md` beside the handoff".
- **Rationale**: tally C-072 B: "Publishes only what story agents read; A's `map.json` and `RECORD.md` and C's manifest have no named consumer" (R2-B note).
- **Risk**: Low.

### Change 45: Hand edits: a hashed fence with a kept tail (from Variant B)
- **Source**: Variant B, section 10.3, V2 lines 319 to 324; debate point C-073 (B, 3 of 3); A conceded (R2-A items 7 and 18). Change 61 (INV-028 and INV-029) settles which copy the fence check reads and what the hash covers.
- **Target**: Base section 10.4 "How hand edits survive a rebuild", steps 1 to 3 (V1 lines 453 to 455) (replace); section 10.1 run folder row `handoff/`, `handoff.prev/` (V1 line 441) (replace).
- **Text** (steps):
  "1. Every file of the handoff tree is `<!-- BUILT-START -->`, then the line 'Generated by `/sc:iteration-plan` run <run id>. Change the text between the BUILT markers only by a ruling and a rebuild; text after BUILT-END is kept by every rebuild, is not reviewed, and never overrides the text above it.', then the built text, then `<!-- BUILT-END sha256:<64 hex> -->` (the hash of the text between the markers), then a tail that starts empty. The story steps tell agents to append decisions only in the tail.
  2. A rebuild reads the published copy (section 10.4a, Change 61), copies its tail forward unchanged and replaces only the fenced text.
  3. Before it replaces anything, `build handoffs` recomputes the hash of the published fenced text. A mismatch means someone edited the built part: the verb stops with `E-ITER-HAND-EDIT` (exit 4), prints the difference and names the ruling kind that would hold the edit (`answer`, `route`, `scope`, `note`, `gate` or `goal`). The person either records that ruling and rebuilds, or accepts the loss with `build handoffs --accept-overwrite <file>`, which logs the file and the old hash in `record.md`.
  4. A story whose issue left the plan is not deleted silently: its file stays until `build handoffs --prune`, and HND-7 fails until then."
- **Text** (run folder row): "`handoff/` | the generated tree | `build handoffs`" (`handoff.prev/` is dropped).
- **Also touches**: section 8.2 `story.md`: replace "notes added after publication" with "the tail after `BUILT-END`". Section 11.1 M29: "section 10.4 (fence, hash, kept tail, `E-ITER-HAND-EDIT`)". Section 12.1 `test_handoffs.py`: replace "the notes section is copied verbatim; a hand edit outside it is kept and listed" with "an edit inside the fence stops the rebuild with `E-ITER-HAND-EDIT`; text after the fence is kept; `--accept-overwrite` logs the old hash; `--prune` removes a story that left the plan; a rebuild with unchanged inputs changes no byte". Section 13 Q9 Recommendation: replace "Every story has a 'Notes added after publication' section that rebuilds copy verbatim; any other hand edit is detected against the previous build and kept in that section, and a kept edit that changes a decision becomes a ruling." with "Every built file is fenced and hashed; the tail after the fence is kept by every rebuild; an edit inside the fence stops the rebuild until it becomes a ruling or is overwritten on purpose."
- **Rationale**: tally C-073 B: "A hashed fence with a kept tail stops on an in-fence edit, local and testable; A's kept copy can leave two answers in one file" (R2-A, R2-B notes). `E-ITER-HAND-EDIT` is a stop, not a fifth wait (Change 4).
- **Risk**: Medium: replaces the base's edit-keeping design; depends on Change 61 for the source of the published copy.

### Change 46: A move's addendum goes through the normal checks and journal (from Variant C)
- **Source**: Variant C, section 7 `move` (V3 line 147); debate point C-075 (A wins; "retain C's normal checks and write journal", R2-C item 33).
- **Target**: Base section 10.5 "Moves into another iteration" (V1 line 457) (append).
- **Text**: "The addendum's `iteration` row passes the same checks, approval line and apply journal as every other row, and the addendum files are built from the same templates and fenced like the rest of the handoff tree."
- **Rationale**: C-075 stays A (an addendum in the target iteration's folder leaves its published files intact).
- **Risk**: Low.

### Change 47: Section 11 leads with the tally, and M23 names what stays unaddressed (from Variant B)
- **Source**: Variant B, section 11 lead (V2 line 332) and M23 row (V2 line 360); debate points S-012, C-082 (B) and C-083 (NONE; "keep B's note on the lost hours", R2-A note).
- **Target**: Base section 11, after the reading-rule paragraph (V1 line 465) (insert); row M23 (V1 line 493) (append).
- **Text** (lead): "Result: 31 of the 34 gaps are designed in; 3 are deliberate non-goals (M23, M26, M28); all 13 contradictions are settled by a stated choice."
- **Text** (M23, append): "Not addressed here: the 22 hours lost over a weekend (PB 65) and H R40 ('something that makes you and the lead stay on top of things'); the handoff README says who leads, and nothing in this skill watches."
- **Also touches**: the M20 row (Change 40), the M26 row (Change 22), the M29 row (Change 45), contradiction rows 2 (Change 24), 3 (Change 82), 5 (Change 22) and 12 (Change 41).
- **Rationale**: tally S-012 and C-082 B: the lead tally lets a reader check all 34 verdicts at once and is accurate once M26 is a non-goal (R2-A, R2-B notes).
- **Risk**: Low.

### Change 48: Test plan with paired negatives, a defect-class matrix, a replay test and an opt-in live smoke test (from Variants B and C)
- **Source**: Variant B, section 12.1 and 12.2 (V2 lines 395 to 427); Variant C, section 12 (V3 lines 280 and 290); debate points S-010 and C-095 (B; "merge C's opt-in live smoke test", R2-A and R2-B; "retain C's interruption-boundary cases", R2-C item 4). Change 81 (A-004) adds fixture provenance.
- **Target**: Base section 12.1 test table (V1 lines 528 to 547) (add a column and rows); new sub-section 12.2 (insert after 12.1).
- **Approach**: add a third column "Paired negative (break one thing, the test must raise)" and fill it for every row (for example `test_iteration_plan_command.py`: "change one Boundaries bullet; add an Unattended heading; put STOP rules before Activation", V2 line 399). Add these rows:
  - "`tests/skills/iteration_plan/test_replay_fixture.py` | a small run shaped like Iteration 4, run offline through waves 0 to 9 with stored worker outputs: 3 repositories (one the writer cannot write to), 4 people (one `light`, one `leaving`), about 30 issues including an umbrella, a large change, a picked-up story, a carry-over, an issue closed since the snapshot, a gate and a partial prerequisite; it asserts every reason and rule, every MAP and HND check passing, and byte-equal rebuilds | this is the end-to-end witness that the design is checkable (V2 line 411)".
  - "`tests/skills/iteration_plan/test_shared_code_import.py` | `scripts/iterplan.py` run with the exact `uv run --no-project python \"<skill base>/scripts/iterplan.py\"` form from another working directory finds `scripts/lib/` | move `lib/` and the test must raise (V2 line 412)".
  - "`tests/skills/iteration_plan/test_review_cap.py` | finding ids, review counts across rebuilds and refreshes, the acceptance rule at the cap (Changes 57 and 58) | a refresh that leaves a finding's subject unchanged and resets its count".
  - "`tests/skills/iteration_plan/test_live_smoke.py` | an opt-in live smoke test, skipped unless the person names an authorized test config; no test contacts a real team by default (V3 line 280) | runs only when opted in".
  In `test_apply.py` add C's interruption cases: "the journal cut after each mutation boundary resumes safely; a timeout after a successful add; an assignee removal keeps other assignees (V3 line 290)".
- **Text** (new `### 12.2 Defect class to check to test`, a table with columns Rank, Class, Check, Test fixture, from PR 7.1's eight ranks, adapted from V2 lines 418 to 427): "1 live-state drift | `live` (G11), `ongoing`, MAP-2 | an issue closed since the snapshot; a pull request merged into a branch that is not the read point; a claimed issue. 2 owner or person inconsistency | MAP-6, MAP-7, MAP-11, MAP-13, MAP-14 | a story moved to another owner with the old name left in its text; a title-word area mismatch (#926). 3 producer broke a planning rule | MAP-9, MAP-10, MAP-21, MAP-23 | '12 days left' as a reason; 'waits on the owner'; a selected umbrella; a selected large change. 4 text fixed at the wrong source, or a normaliser lost data | MAP-8, MAP-15, HND-10 | a normaliser that drops a reference; a route that omits a recorded `route` ruling. 5 gate or safety bypass | the authority checks of `check cards` and `check links`, MAP-9, MAP-10 | a `hold` gate answered in the work. 6 lane or start-condition error | MAP-4, MAP-5 | a prerequisite placed after its dependent; 'start now' on a story with an open prerequisite. 7 required item missing | HND-1, HND-6, HND-7 | a story file without start checks. 8 count or derived file out of date | MAP-16, `ends_<wave>()` hashes | an overview count off by one; an input changed after a build."
- **Rationale**: tally S-010 and C-095 B: "Paired negatives, the defect-class matrix, and replay and import tests; merge C's opt-in live smoke test" (R2-A note).
- **Risk**: Low: additive.

### Change 49: Error table with a Wave column, mirrored in `data/error-codes.json` (from Variant B)
- **Source**: Variant B, section 12.3 (V2 lines 429 to 457) and T5 (V2 line 195); debate point C-052 (B, CHANGED for C).
- **Target**: Base section 12.3 error table (V1 lines 553 to 576) (add a column and rows; rename one code).
- **Approach**: add a "Wave" column after Code; rename `E-ITER-BRANCH-UNRESOLVED` to `E-ITER-ROLE-UNRESOLVED`; add the rows below; change the rows named; keep every other base row. The table equals `data/error-codes.json` in both directions, and the router lists the codes by name only (Change 75). The full canonical list is "Cross-Section Consistency Rules", rule 4.
- **Text** (new rows, Code | Wave | When | Effect | Exit):
  - "`E-ITER-WRITER` | 0 | the `gh` account is not the configured `writer` | stop | 4"
  - "`E-ITER-PROJECT-FIELD` | 0 | the Project or its iteration field is not found | stop | 2"
  - "`E-ITER-REPO-RENAMED` | 0, 10 | a configured repository's live full name or node id differs from the config or the run (Change 70) | stop; both names shown | 4"
  - "`E-ITER-OVERWRITE-REFUSED` | 2 to 4, R | a verb would overwrite a started worker file without `--rebuild` | refuse | 4"
  - "`E-ITER-RULING-INVALID` | any | `ruling add` refused: unknown kind, no reason or source, bad key, or an approver-only kind without quoted words | refuse; nothing written | 2 (4 for the missing quote)"
  - "`E-ITER-THEME-TOO-LARGE` | 3, R | a theme holds more issues than one slice (Change 68) | not a stop: the merge worker splits it | 1"
  - "`E-ITER-HAND-EDIT` | 8 | the published fenced text does not match its hash (Change 45) | stop; show the difference and the ruling kind | 4"
  - "`E-ITER-HAND-EDIT-UNVERIFIED` | 8 | the published copy could not be read (Change 61) | stop | 3"
  - "`E-ITER-LIVE-STALE` | 10 | `brief` without a live read newer than the last build and without an equal plan projection (Change 54) | refuse; run `live` | 4"
  - "`E-ITER-APPROVAL-REFUSED` | 10 | no valid approval line, an unknown kind, or an `accept-findings` the cap rule forbids | refuse; print the exact line | 4"
  - "`E-ITER-NOT-APPROVED` | 11, 12 | `apply --approved` or `publish-prep` with no recorded approval | refuse | 4"
  - "`E-ITER-KIND-NOT-APPROVED` | 11 | a row of a write kind the approval line dropped or the config switched off | refuse that row | 4"
  - "`E-ITER-WRITE-DRIFT` | 11 | a third observed value (Change 29) | not a stop: listed; outcome `partial` | 1"
- **Text** (changed rows): `E-ITER-REPO-REFUSED` (Change 10); `E-ITER-NO-OWNER` When "a selected story has no candidate because an input changed after `select`", Effect "not a stop: resume at wave 5"; `E-ITER-RUN-LOCKED` When "another holder has the run lock; a resume from another session without `--take-over` (Change 63)"; `E-ITER-WRITE-FAILED` When "a write failed, did not read back, or the per-iteration count differs (Change 67)"; `E-ITER-REVIEW-CAP` When "a loop of any review target reached three reviews with blocking findings open"; `E-ITER-WORKER-STALLED` When "a replacement worker also failed, or passed its deadline, on the same stub (Change 76)".
- **Also touches**: section 12.1 `test_iteration_plan_protocol.py`: "every error code in the `SKILL.md` list is in `data/error-codes.json`, in the table of `refs/errors.md`, and in a script or ref, and the reverse (IC R20)".
- **Rationale**: tally C-052 B: "A Wave column and a two-way check against `data/error-codes.json`; C's 12 codes hide causes" (R2-A note).
- **Risk**: Medium: the code list grows to 35; Change 75 keeps the router within its limit.

### Change 50: Result block with the plan code, board counts, the published path and the next action (from Variant B, with Variant C's `next`)
- **Source**: Variant B, section 12.4 (V2 lines 461 to 473); Variant C, result block `next` (V3 line 321); debate point C-096 (B; "add C's `next` field", R2-B item 26).
- **Target**: Base section 12.4 result block (V1 lines 580 to 590) (replace the YAML and the `complete` and `partial` paragraph).
- **Text** (YAML):
  ```yaml
  iteration_plan_return:
    run: <run id or null>
    wave: <last wave whose ends_<wave>() held, 0 to 13, or null>
    outcome: complete | partial | stopped
    plan: <12 hex plan code or null>
    board: {written: <n>, unchanged: <n>, closed: <n>, restricted: <n>, mismatches: <n>}
    published: <publish folder or null>
    escalations: ["<item>: <one sentence: why it waits on a person, and the one next step>"]
    stop: <E-ITER code or null>
    next: <one exact next action, or null>
  ```
- **Text** (paragraph): "`board` counts the apply journal (Change 29): `written` is `verified`, `unchanged` is `already-correct`, `closed` is `skipped-closed`, `restricted` is `restricted`, `mismatches` is `failed` plus `drift`; all are 0 before wave 11. `published` is set only after `publish-prep` wrote the folder and HND checks passed; the block never says 'delivered'. `complete` means nothing waits on a person: every wave ended, `restricted` and `mismatches` are 0, and the handoff folder is present on the `read_role` branch (or the plan holds no story, Change 69); `escalations` is `[]`, `stop` and `next` are `null`. `partial` means something still waits on a person (restricted writes, a failed or drifted write, an acceptance of open findings, publication not done); each has one sentence, and `next` names the one action. `stopped` means a stop code fired; `stop` holds it. The block is printed last, once, when the run ends and after a stop, and not during a wait; a usage stop and `E-ITER-NOT-A-PERSON-SESSION` print none. The block never names the agent or the model."
- **Also touches**: section 12.1 `test_iteration_plan_return_contract.py`: "the root key and its exact nine keys; `complete` with a stop code or a non-zero `restricted` fails".
- **Rationale**: tally C-096 B: "Plan code, board counts and published path make the block checkable; A's `writes` is one string" (R2-A note). The board object is widened from B's three counts to the five journal outcomes of Change 29 so that an `already-correct` rerun does not block `complete`.
- **Risk**: Low.

### Change 51: Registration checklist: B's extra rows, and the routing-row wording corrected (from Variant B; base fix)
- **Source**: Variant B, section 12.5 (V2 lines 475 to 493); debate point C-097 (B; "drop its `.gitignore` row if run records leave the checkout", all notes); base-selection position-bias row K1 (A's claim about the worktrees row is wrong; checked again: `src/superclaude/core/HOW-WE-WORK.md` line 297, the `/sc:closeout` row, ends "For a person or a coordinator, never a worker."; line 305, the `/sc:worktrees` row, ends "For a person, never a worker.").
- **Target**: Base section 12.5 registration checklist (V1 lines 592 to 604) (edit item 4, item 9; append items).
- **Text** (item 4, replaces "ending 'For a person or a coordinator, never a worker' like the closeout and worktrees rows (lines 294 to 305 in this worktree)"): "ending 'For a person or a coordinator, never a worker.' like the `/sc:closeout` row (line 297 in this worktree)".
- **Text** (item 9): "`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, the developer guide file the closeout commit touched (named by V2 line 486; which line it changed is UNVERIFIED)."
- **Text** (new items 12 to 15): "12. The path scan `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, every hit justified (project CLAUDE.md). 13. `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/commands/test_iteration_plan_command.py -v`, then `make test` and `make lint` green. 14. The pull request through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, from a branch based on `integration`, with the returned URL checked (project CLAUDE.md). 15. No `.gitignore` entry: run folders live outside every checkout (section 10.1)."
- **Rationale**: tally C-097 B: "Most complete: path scan, `make test` and lint, developer guide file, PR route" (R2-A note). The base's item 4 cites a row that ends differently (K1, verified this step).
- **Risk**: Low.

### Change 52: Refs of at most 60 lines, long tables in `data/` (from Variant B)
- **Source**: Variant B, section 12 opening (V2 line 393) and section 13 item 12 (V2 line 557); debate point C-049 (B; "B must add an estimate and a fallback", R2-B note). Change 75 (INV-034) sets the router rule and its test.
- **Target**: Base section 12.1 row `test_iteration_plan_protocol.py`, the clause "the ref length cap (the coordinator's `check_refs`)" (replace); section 13 Q12 Recommendation (V1 line 680) (append).
- **Text** (test clause): "every ref at most 60 lines (the coordinator's `MAX_BUILT_REF_LINES`, `tests/skills/test_coordinator_protocol.py` line 29, set in this skill's own test with its reason)".
- **Text** (Q12, append): "Each ref holds the HOW of one wave in at most 60 lines; the long closed tables (selection rules, assignment rules, ruling kinds, vocabularies, thresholds, error codes) live in `data/` and are read by the scripts and the tests. The first build reports the line count of `SKILL.md` and of every ref."
- **Rationale**: tally C-049 B: "B checked the 60-line ref cap and moved long tables to `data/`; A's 126-line router estimate leaves one line" (R2-B note); the cap was verified this step at line 29 of that test.
- **Risk**: Low.

### Change 53: End section 13 with the decisions that belong to the person (from Variant B)
- **Source**: Variant B, section 13 closing list (V2 line 559); debate point S-011 (B, 3 of 3).
- **Target**: Base section 13, after Q12 (V1 line 680) (append).
- **Text**: "**Decisions that belong to the person, in order of consequence:** (1) the model pin: dropping it departs from H R13 (Q11); (2) whether Clay's R39 and R42 were meant for the issue 721 estimator only, asked once (Q3); (3) the command name (Q1); (4) whether `blocked-by` writing is on for the first run (Q7); (5) whether an informational projection from the claim's estimator is ever wanted (Q3)."
- **Rationale**: tally S-011 B: "B adds the person's-decisions list" (R2-A note); items 1, 3, 4 and 5 are B's; item 2 is A's own ask-once (V1 line 626).
- **Risk**: Low.

## Planned Changes From The Invariant Probe

Source of every change here: `invariant-probe.md`, the finding row and item n of "Recommended additions to the merge". Each change gives the requirement text the merged specification must state, its target, and the test that pins it. HIGH findings first (Changes 54 to 62), then MEDIUM (Changes 63 to 77); near-duplicates are merged and say so.

### Change 54: A live read changes the plan only through a plan projection (INV-001, HIGH)
- **Source**: invariant probe INV-001, item 1; V1 lines 275, 317, 325, 326.
- **Target**: Base section 7.5 rows `live` (V1 line 325) and `select` (V1 line 317) (replace the Writes cell of `live`; in `select` Reads, replace "newest `live/`" with "`live/plan-facts.tsv`"); row `brief` (V1 line 326) (replace the freshness clause); section 9.2 G11 (append).
- **Text**: "`live` writes two outputs: the full read `live/<stamp>.tsv` and `.md`, which is never a wave input, and the plan projection `live/plan-facts.tsv`: one row per selected or listed key holding only its state, assignee set, board value, milestone, open blockers, and naming and closing pull requests, with no `updatedAt` and no stamp. `live` rewrites `live/plan-facts.tsv` only when its content changes. Wave 5's input hash covers `live/plan-facts.tsv`, never the full read. `brief` refuses with `E-ITER-LIVE-STALE` (exit 4) unless the newest live read is newer than the last build, or its plan projection equals the one the build used. A live read that leaves the projection unchanged marks no wave stale and opens no review round."
- **Test**: `test_ongoing_live.py`: "two live reads that differ only in `updatedAt` leave `state.json` unchanged, and `brief` then exits 5 (the approval wait)".
- **Risk**: Medium: changes what makes wave 5 stale; without it the run can loop between `live`, a rebuild and `brief`.

### Change 55: The approval is stored outside the plan hash, and the hash names its files (INV-002, HIGH)
- **Source**: invariant probe INV-002, item 2; debate point C-063 (B's plan hash and plan code, V2 line 237).
- **Target**: Base section 9.6 (V1 line 423), its first sentence (replace); section 10.1 run folder (edit row `rulings.tsv`, add row `approvals.tsv`); section 7.5 `ruling approve` row Writes (replace).
- **Text** (9.6 first sentence): "The **plan hash** is SHA-256 over the sorted (path, bytes) pairs of exactly these inputs: `config.lock.json`, `rulings.tsv`, `keys.tsv`, every file under `cards/` and `plan/`, `apply-plan.tsv`, and the fenced bodies (the text between `BUILT-START` and `BUILT-END`) of every file under `handoff/`. The **plan code** is its first 12 hex characters. Build verbs are deterministic, so a rebuild from unchanged inputs keeps the hash. `ruling approve` writes the approval to `approvals.tsv` (time, approver id, the message verbatim, plan hash, kinds approved, `no-publish`, accepted finding ids), which is outside the hash. Any `ruling add` after approval changes `rulings.tsv` and so the hash, and `apply --approved` and `publish-prep` then refuse with `E-ITER-APPROVAL-STALE`."
- **Text** (run folder rows): "`rulings.tsv` | every ruling, append-only | `ruling add`"; "`approvals.tsv` | every approval line, append-only, outside the plan hash | `ruling approve`".
- **Test**: `test_rulings.py`: "recording an approval and then running `apply --approved` does not raise `E-ITER-APPROVAL-STALE`; a `note` ruling added after the approval does".
- **Risk**: Medium: defines the binding of every write; the list must stay identical in sections 9 and 10.

### Change 56: A `plan-writes` verb writes the action list before the brief (INV-003, HIGH)
- **Source**: invariant probe INV-003, item 3; Variant C `plan-writes` (V3 lines 52 and 144).
- **Target**: Base section 3 wave 10 row, Commands cell (V1 line 64) (replace); section 7.5 (insert a `plan-writes` row after `live`; edit the `apply` row Writes); section 10.1 run folder row `apply-plan.tsv ...` (edit).
- **Text** (wave 10 Commands): "`iterplan live`, `iterplan plan-writes`, `iterplan brief`, `iterplan ruling approve`".
- **Text** (verb row): "`plan-writes` | 10 | `plan/map.json`, assignment, rulings, `live/plan-facts.tsv`, config `writes`, `facts.json` | `apply-plan.tsv`: one row per write with action id, kind, canonical issue, issue node id, the value observed now (`observed`; for assignees the observed set) and the desired value; only the kinds `writes` switches on | written once per generation; refuses (exit 4) when `apply-journal.tsv` already holds an action of this generation".
- **Text** (`apply` row Writes): "`apply-dry.md` (dry run), `apply-journal.tsv`, `apply-log.md` (append-only; header with UTC time, approval id and the approver's line), `restricted-writes.md`; it reads `apply-plan.tsv` and never rewrites it".
- **Also touches**: section 7.5 `brief` Reads: "apply plan (dry)" becomes "`apply-plan.tsv`". Section 10.1: `apply-plan.tsv` writer `plan-writes`; `apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md` writer `apply`.
- **Test**: `test_iteration_plan_protocol.py`: "the wave 10 row lists `plan-writes` before `brief`"; `test_apply.py`: "`apply --approved` leaves `apply-plan.tsv` byte-identical".
- **Risk**: Medium: a new verb in the wave table; it removes the base's impossible order (the brief read a file written a wave later).

### Change 57: Findings have stable ids and their review counts survive a refresh (INV-004, HIGH, merged with INV-016, MEDIUM)
- **Source**: invariant probe INV-004 (item 4) and INV-016 (item 15); debate point X-004 (C: a refresh cannot reset the cap for the same finding); Variant B's check-line ids `Q-<part>-<n>` (V2 line 221).
- **Target**: Base section 9.3 "The review loop" (V1 line 417) (append); section 8.2 rows `qa-report.md` (V1 line 373) and `prompt-qa.md` (V1 line 374) (append); section 7.5 `prepare qa` row (append); section 10.1 run folder `qa/` row (append `qa/counts.tsv`).
- **Text** (9.3): "Every blocking finding has a stable id `<target>:<check-id>:<subject>`. `<target>` is `links`, `plan`, `handoffs` or `refresh`; `<check-id>` is the id of a check line (every line of `qa-checks/<target>.txt` carries an id `Q-<target>-<n>`) or a MAP or HND id; `<subject>` is a canonical issue key, a file role or a rule id, never a line number, a hash or quoted text. `prepare qa` keeps `qa/counts.tsv`, one row per id with its review count, across generations. A loop is opened only by the first build or a refresh; rulings at wave 10 and fixes continue the current loop. A refresh restarts the count only of ids whose subject inputs changed (the subject's card, rulings, plan projection row or file); every other open id keeps its count. When an open blocking id has been reviewed 3 times, `prepare qa` refuses the next round (exit 5, `E-ITER-REVIEW-CAP`)."
- **Text** (`qa-report.md`): "; every blocking finding carries its id and its grade, Decision, Missing or Safety". (`prompt-qa.md`): "; every check line has an id `Q-<target>-<n>`".
- **Test**: `test_review_cap.py`: "a refresh that leaves a finding's subject unchanged keeps its count at 3 and `prepare qa` exits 5; a refresh that changes the subject's card restarts that id; a `goal` ruling at wave 10 opens no new loop".
- **Risk**: Medium: the counting rule decides when the cap bites; without it the no-reset rule cannot be enforced.

### Change 58: At the cap only Decision-graded findings can be accepted (INV-009, HIGH)
- **Source**: invariant probe INV-009, item 5; debate point X-002 (B, with the refusal of Safety findings, R2-B item 20; R2-C item 29: no write while a Missing or Decision blocker is open). The probe's recommendation allows Decision findings, and this plan follows it.
- **Target**: new sub-section 9.5a after 9.5 (insert); section 7.5 rows `brief` and `ruling approve` (edit the Checks cells to point to it).
- **Text** (new `### 9.5a Accepting open findings at the cap`): "At the cap, if every open blocking finding is graded Decision, `brief` runs with those findings at its head, and `ruling approve` accepts a line only when its `accept-findings` names every open blocking id. `ends_9` then records `capped-accepted`, never PASS, and the accepted ids are listed in `approvals.tsv`, in `PLAN.md` section 12 and in the result block's `escalations`. A finding graded Missing or Safety can never be accepted: while one is open, `brief`, `ruling approve`, `apply` and `publish-prep` refuse with `E-ITER-REVIEW-CAP`, and the cap wait offers only answer (b) of section 9.5, a changed input and a rebuild."
- **Test**: `test_review_cap.py`: "an open Safety finding refuses `brief` and the approval line; an accepted Decision finding lets `brief` run with the finding at its head and `ends_9` record `capped-accepted`".
- **Risk**: Medium: a gate rule; the probe's line (Decision acceptable) is narrower than B's (all but Safety) and wider than C's (none).

### Change 59: The live default branch never resolves the `daily` role (INV-010, HIGH)
- **Source**: invariant probe INV-010, item 6. The requirement text is carried by Change 14 (section 4.6); this change pins it.
- **Target**: Base section 4.6 (Change 14) and section 12.1 `test_branches.py`.
- **Text**: "The live default branch is never used for `daily` or any other role; a repository with no identity file and no `branches` map entry stops at wave 0 with `E-ITER-ROLE-UNRESOLVED` (exit 5, the branch-role wait) even when its default branch is readable. When the resolved `daily` branch differs from the default branch, `facts.json` and the approval brief show both."
- **Test**: `test_branches.py`: "a repository with no identity file and no map entry stops at wave 0 even when its default branch is readable".
- **Risk**: Low beyond Change 14.

### Change 60: The planned owner can claim the story; every removal is its own row (INV-027, HIGH, merged with INV-025, MEDIUM)
- **Source**: invariant probe INV-027 (item 7) and INV-025 (item 20); `src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 44 ("Assigned to anyone other than the current login -> STOP", re-read this step); debate point X-009 (C, exact removals).
- **Target**: new sub-section 6.9 (insert after 6.8); section 7.6 MAP-12 (replace).
- **Text** (new `### 6.9 Clearing the way for the planned owner`): "Every selected story whose planned owner is not its only assignee gets, for each other assignee who is a configured person, either an exact `assignee-remove` row with reason `reassign`, listed by name in the approval brief under 'Assignees removed', or, when the approver keeps that assignee with an `assignee-keep` ruling or the writer cannot remove them, a start check in the story file: 'The claim stops while <login> is assigned (`/sc:issue --claim`, `refs/claim.md` line 44); <named person> removes them first.' An assignee outside the config gets that start check and never a removal row. A removal the writer account cannot make is listed in `restricted-writes.md` with the person who can make it. For every `left` login, `plan-writes` proposes one `assignee-remove` row (reason `left`) for every open issue in every configured repository still assigned to it, each listed by name in the brief; the approver drops any one with an `assignee-keep` ruling. Nothing is removed without its own row."
- **Text** (MAP-12): "the planned owner is in each story's assignee set; every other assignee has an `assignee-remove` row or the claim start check of section 6.9".
- **Test**: `test_assign.py`: "area rule 3 overriding a GitHub assignee produces a removal row or a start check, never neither; an outsider gets a start check, never a removal row"; `test_apply.py`: "a `left` login on an issue outside the plan gets its own row; `assignee-keep` drops it".
- **Risk**: Medium: widens the removal rows the approver sees; each is listed by name, so no removal is silent.

### Change 61: The fence check reads the published copy, and the hash covers only fenced text (INV-028, HIGH, merged with INV-029, MEDIUM)
- **Source**: invariant probe INV-028 (item 8) and INV-029 (item 21); debate point C-073 (Change 45).
- **Target**: new sub-section 10.4a (insert after the steps of 10.4); section 7.5 `build handoffs` row Reads (keep "the published copy of the handoff folder on the `pr_role` branch (read only)", append "through `lib/gh.py`, with the commit read recorded") and `publish-prep` row Checks (append).
- **Text** (new `### 10.4a Which copy the fence check reads, and what the hash covers`): "The fence check reads the published copy of each managed file from the handoff repository's `pr_role` branch through `lib/gh.py` (contents API, read only) and records the commit it read in `record.md`. The run folder's `handoff/` is never the comparison source. If the read fails for any file, the check is pending and `build handoffs` stops with `E-ITER-HAND-EDIT-UNVERIFIED` (exit 3); it never passes silently. When the handoff folder does not yet exist on `pr_role` (before the first publication), there is nothing to compare, and `record.md` gets a `first-build` line. The reviewed and approved hash covers the fenced bodies only; the tail after `BUILT-END` is outside it, is published unchanged, and the story template marks it as not reviewed. `publish-prep` re-verifies every fence hash against the approved tree before it writes `publish/`."
- **Test**: `test_handoffs.py`: "a fake transport whose published file has an edited fenced body stops the rebuild with `E-ITER-HAND-EDIT`; a failed read stops with `E-ITER-HAND-EDIT-UNVERIFIED`; a changed tail changes neither the plan hash nor the review state".
- **Risk**: Medium: a network read inside `build handoffs`; the `first-build` case is this plan's addition so that a first run can pass.

### Change 62: A refresh places new issues into themes before any slice is built (INV-030, HIGH)
- **Source**: invariant probe INV-030, item 9; debate points C-014, C-015 and X-001 (A: themes before cross-issue slices).
- **Target**: Base section 3 wave R row (V1 line 68), Commands cell (replace); section 7.5 (insert a `prepare place` row after `prepare merge`); section 8.2 (insert a `theme-additions.md` row; edit the `prompt-merge.md` row).
- **Text** (wave R Commands): "`iterplan pull --refresh`, one `rf-analyst` re-check worker, `iterplan prs`, then resume; when the refresh added issues, wave 3 runs `iterplan prepare place`, one `rf-analyst` in place mode and `iterplan check buckets` before `pairs --new` in wave 4".
- **Text** (requirement, in the `prepare place` row and section 3.3): "A refresh that adds issues runs a theme placement step before `pairs --new`. `prepare place` writes the stub `plan/theme-additions/<stamp>.md` (one block per new issue) and the prompt from `prompt-merge.md` in `place` mode; the worker puts each new issue into an existing theme or a new named theme and never changes an existing member. `check buckets` checks `plan/buckets.md` together with every `plan/theme-additions/*.md`: every open in-scope issue in exactly one theme, the dependency grammar, no cycle. On a refresh, `ends_3` needs that refresh's additions file to pass. `prepare merge --rebuild` is refused during a refresh, so theme-owner proposals the owner has seen are kept; a new theme gets its proposed owner from `assign` like any other, and re-theming the whole set needs a new run."
- **Text** (8.2 rows): "`theme-additions.md` | A | R | `plan/theme-additions/<stamp>.md`, one block per new issue: key, theme (existing or new, with its name), reason | `prepare place`, then the place worker | `check buckets`"; `prompt-merge.md` Output: append "; two modes, `merge` (wave 3) and `place` (wave R), chosen by `@@MODE@@`".
- **Test**: `test_pull_and_refresh.py`: "a refresh with one new issue gives it exactly one theme before any slice is built; `prepare merge --rebuild` during a refresh is refused".
- **Risk**: Medium: the probe asked to refuse a rebuild only "on a refresh that does not change the theme set", which no verb can know beforehand; this plan refuses it during every refresh and sends a full re-theme to a new run.

### Change 63: The lock covers the run; another session takes it over only on purpose (INV-005, MEDIUM)
- **Source**: invariant probe INV-005, item 10; debate point C-053 (Change 25).
- **Target**: Base section 7.2 first bullet (after Change 25's text) (append); section 7.5 (insert a `worker` row); section 1 rows "Resume" and "Usage stops" (append); section 10.1 (add row `workers.tsv`).
- **Text** (7.2): "The lock covers the run, not one verb: `intake` creates `run.lock` with the session id, and every verb of that session keeps it. Before it starts a worker, the session runs `iterplan worker --stub <file> --id <worker id>`, which appends the stub, the worker id and the session id to `workers.tsv`. A `--resume` from another session is refused with `E-ITER-RUN-LOCKED` until the person runs `--resume <run-id> --take-over`, which runs `iterplan worker --take-over`: every stub a worker started that has not passed its checker is marked abandoned in `workers.tsv`, copied to `backup/` and stubbed again, and the lock moves to the new session. Stale recovery never relies on age (Change 25)."
- **Text** (section 1): Resume row, append "A second session resumes only with `--take-over` (section 7.2)." Usage stops row, append "`--take-over` without `--resume`".
- **Test**: `test_state.py`: "a resume from a second session is refused with `E-ITER-RUN-LOCKED`; `--take-over` marks a started, unaccepted stub abandoned and stubs it again, keeping the old file in `backup/`".
- **Risk**: Medium: one more verb and flag; Task workers in another session cannot be proven ended, so the take-over is a person's explicit act.

### Change 64: Amend the config of a running run without starting over (INV-006, MEDIUM)
- **Source**: invariant probe INV-006, item 11.
- **Target**: Base section 4, the resume sentences of the opening paragraph (V1 line 87, from "`--resume` reports a config file whose hash changed" to the end) (replace); section 1 rows "Resume" and "Usage stops" (append); section 7.5 `intake` row (append the `--amend` mode).
- **Text** (section 4): "`--resume` reports a config file whose hash changed since the lock (one record line) and keeps the locked copy. A person who wants the edited file runs `--resume <run-id> --amend-config`, which runs `iterplan intake --amend`: it validates the file at the path recorded at intake, reruns the live wave 0 checks the changed keys need, records each changed key as a `config-change` ruling (session, citing the diff), writes the new `config.lock.json`, and marks stale only the waves the changed keys feed: `people`, `capability_tags` and `writer` mark wave 5 and every later wave; `areas` and `light_profile` mark wave 6 onward; `time_zone` marks wave 7 onward; `handoff` marks wave 8 onward; `writes` marks wave 10 onward. A change to `organization`, `project_number`, `iteration_field`, `repositories` or `run_root` is refused (`E-ITER-CONFIG-INVALID`; start a new run). Review loops and the approval follow the normal staleness rules, and the plan hash covers `config.lock.json`."
- **Also touches**: section 7.9 rulings table: add "`config-change` | session, citing the config diff | records one amended config key | none". Section 1 Usage stops: "`--amend-config` without `--resume`".
- **Test**: `test_state.py`: "an amended `people[].status` marks wave 5 onward stale and keeps waves 0 to 4; an amended `repositories` is refused".
- **Risk**: Medium: a new path into a frozen config; limited to keys whose effect is known.

### Change 65: Access that cannot be read is `unknown`, eligible from config and listed (INV-011, MEDIUM)
- **Source**: invariant probe INV-011, item 12; debate point C-026 (Change 11).
- **Target**: Base section 6.1, new item 2a after item 2 (insert).
- **Text**: "2a. When the live access read fails for a person and a repository, access is `unknown`. `unknown` counts as eligible from the config for assignment only; the approval brief lists the pair under 'Access not verified', and every `assignee-add` row for that pair is listed there by name. A live `none` or `read` always wins over the config."
- **Test**: `test_assign.py`: "an unreadable access read with config `write` keeps the person eligible and lists the pair; a live `read` makes them ineligible".
- **Risk**: Low. The probe asked for the `assignee-add` row to be "approved separately"; this plan lists each such row by name instead, so the approval stays one line, and an approver who disagrees records a `person` ruling.

### Change 66: One safe slug for every path built from remote text (INV-012, MEDIUM)
- **Source**: invariant probe INV-012, item 13.
- **Target**: Base section 7.4 `lib/state.py` row (append); section 4.2 `handoff` row Rule cell, the clause "(the board title, lower case, spaces as hyphens)" (replace); section 7.5 `intake` row Writes (the run folder name).
- **Text** (`lib/state.py`): "one function `slug()` makes every path part from remote text: lower case, ASCII letters, digits and hyphens only, every other character replaced by a hyphen, runs of hyphens collapsed, leading and trailing hyphens removed, at most 64 characters, never empty (an empty result becomes `iteration`); every path built from it is resolved and checked to stay under `run_root` or under the handoff folder, and a path outside both is refused (exit 2)".
- **Text** (`handoff` rule clause): "(the board title through `slug()`, section 7.4)". Run folder: "`<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/`".
- **Test**: `test_state.py`: "titles holding `/`, `..` and a newline give a safe slug; a built path outside `run_root` is refused".
- **Risk**: Low.

### Change 67: The read-back count subtracts listed skips (INV-015, MEDIUM)
- **Source**: invariant probe INV-015, item 14; V1 line 447 (129 planned, 117 read back, 12 restricted).
- **Target**: Base section 7.8, the sentence "After the rows, the count of approved keys whose board value is the target iteration must equal the approved count per iteration (M32)." (replace); section 9.2 G13 and section 3 wave 11 "Ends when" (replace "counts per iteration equal the approved list" with "counts per iteration equal the approved list minus the listed skips").
- **Text**: "After the rows, per iteration, the count of approved keys whose board value is the target iteration must equal the approved count minus the `skipped-closed` rows minus the `restricted` iteration rows, each subtraction listed by key in `apply-log.md`; any other difference is exit 1 with `E-ITER-WRITE-FAILED` (M32)."
- **Test**: `test_apply.py`: "one closed-since-approval issue and one restricted row pass the count; one unexplained missing value fails it".
- **Risk**: Low.

### Change 68: A theme larger than one slice is split into named parts (INV-017, MEDIUM)
- **Source**: invariant probe INV-017, item 16 (it asks the merge to state which of two rules applies; this plan takes the first).
- **Target**: Base section 7.5 `check buckets` row (append); section 6.3 "Whole themes to one person" (append).
- **Text** (`check buckets`): "; a theme with more issues than the slice size (24, `data/thresholds.json`) fails with `E-ITER-THEME-TOO-LARGE`, and the merge worker splits it into named parts `<theme>/<part>`, each recording its parent theme".
- **Text** (section 6.3): "A theme split into parts for slicing stays one theme for assignment: rule 6 and the theme-owner proposal treat a theme and its parts as one whole."
- **Test**: `test_checks_cards_buckets_links.py`: "a theme of 25 issues fails with `E-ITER-THEME-TOO-LARGE`; split into two parts it passes"; `test_assign.py`: "a split theme gets one proposed owner".
- **Risk**: Low.

### Change 69: An empty selection is a valid outcome (INV-022, MEDIUM)
- **Source**: invariant probe INV-022, item 17.
- **Target**: Base section 5.4, after the paragraph that follows the selection table (V1 line 224) (append).
- **Text**: "An empty selection is a valid outcome: `brief` shows 'No story selected' with the out reasons and counts; the approval covers only the rows that are not about stories (removals of `left` logins); `build handoffs` and `publish-prep` build nothing, and the publication hand-off wait does not happen; `complete` does not require a published folder when the story count is 0."
- **Also touches**: section 12.4 `complete` definition (Change 50 already names this case).
- **Test**: `test_select.py`: "every issue out gives an empty plan whose run can end `complete` with no published folder".
- **Risk**: Low.

### Change 70: Repositories are keyed by node id; case and renames are checked (INV-023, MEDIUM)
- **Source**: invariant probe INV-023, item 18; debate point C-012 (Change 6). GitHub's case and rename rules are general knowledge, UNVERIFIED in this run.
- **Target**: Base section 4.3 Validation (append).
- **Text**: "Repository full names are compared without regard to case, so two names that differ only in case are a duplicate (`E-ITER-CONFIG-INVALID`). `intake` reads each repository's node id at wave 0 and keys the repository by it (section 2). A configured full name that differs from the live name, because of a rename or a transfer, stops wave 0 with `E-ITER-REPO-RENAMED` naming both; `live` compares the node ids again before the brief and inside `apply` and stops the same way."
- **Test**: `test_config.py`: "`org/App` and `org/app` are a duplicate"; `test_ongoing_live.py`: "a repository renamed after wave 0 stops `live` with `E-ITER-REPO-RENAMED`".
- **Risk**: Low.

### Change 71: Assignees are a set everywhere (INV-024, MEDIUM)
- **Source**: invariant probe INV-024, item 19; debate point C-069 (Change 29).
- **Target**: Base section 7.8 (append after the Change 29 text); section 5.4 select rule 7 (V1 line 214) (replace the Rule cell).
- **Text** (7.8): "Assignees are a set everywhere. The journal records the observed set. `assignee-add` is `verified` when the login is in the set afterwards, whatever else is there; `assignee-remove` is `verified` when the login is absent afterwards. For assignees, `drift` is only a planned login removed by someone else or a planned removal re-added by someone else; any other change to the set is not drift."
- **Text** (rule 7): "the assignee set holds no active configured login and at least one login outside the config".
- **Also touches**: MAP-12 (Change 60).
- **Test**: `test_apply.py`: "an add into a set that also holds an outsider is `verified`; a removal that finds the login already gone is `already-correct`".
- **Risk**: Low.

### Change 72: Cards are never moved; closed issues are a derived list (INV-031, MEDIUM)
- **Source**: invariant probe INV-031, item 22.
- **Target**: Base section 7.5 `pull` row, the clause "moves cards of closed issues to `cards/archive-closed.md` (never deleted, step 2)" (replace); section 7.9 rulings table row `card` Effect cell (replace); section 10.1 run folder (add `cards/closed.tsv`).
- **Text** (`pull`): "writes `cards/closed.tsv`, the keys of issues closed since their card was made, rebuilt on every refresh; a card is never moved or edited after its worker finished (P section 6 step 2 is met by the list, not by a move)".
- **Text** (`card` Effect): "one card field, old and new value, applied as an overlay whenever a verb reads the cards; no verb edits a card file".
- **Also touches**: section 7.5 `check cards` and `select` Reads: add `cards/closed.tsv`. Section 12.1 `test_pull_and_refresh.py`: replace "closed cards are archived, never deleted" with "a closed issue's card stays in its batch file and its key is in `cards/closed.tsv`"; `test_iteration_plan_protocol.py`: "the one-writer table lists every `cards/` file".
- **Test**: as above.
- **Risk**: Low.

### Change 73: Lanes are computed per owner (INV-032, MEDIUM)
- **Source**: invariant probe INV-032, item 23.
- **Target**: Base section 5.5 Order (V1 line 226), the sentence "Lanes come from a topological order of the selected set over `hard`, `partial`, `planned-order` and `merge-scope` edges; lanes run in parallel and the stories in a lane run in sequence." (replace); section 7.6 (add check MAP-24).
- **Text**: "Lanes are computed per owner, from a topological order of that owner's selected stories over `hard`, `partial`, `planned-order` and `merge-scope` edges; lanes run in parallel and the stories in a lane run in sequence. A `hard`, `partial` or `merge-scope` edge between two owners' stories becomes a 'between people' start check on the dependent story, never a shared lane."
- **Text** (MAP-24): "no lane holds stories of two owners | INV-032".
- **Also touches**: Change 33's G8 range becomes "MAP-1 to MAP-24" (rule 5 of the consistency rules).
- **Test**: `test_map.py`: "a cross-owner `hard` edge gives a 'between people' start check and no shared lane; a lane holding two owners fails MAP-24".
- **Risk**: Low.

### Change 74: The skill removes the blocked-by links it wrote when their blocker leaves the plan (INV-033, MEDIUM)
- **Source**: invariant probe INV-033, item 24; debate point C-068 (Change 30).
- **Target**: Base section 7.8 (append).
- **Text**: "The skill writes only links it can later remove: every `blocked-by` row's action id is in the journal. When a refresh or a `move` ruling takes a story out of the plan, `plan-writes` lists every blocked-by link this run wrote with that story as the blocker and proposes its removal as a `blocked-by-remove` row, approved and read back like any other row. A link this run did not write is listed, never removed."
- **Test**: `test_apply.py`: "a story moved out after its link was written gets a `blocked-by-remove` row; a link the run did not write gets none".
- **Risk**: Low.

### Change 75: The router lists codes by name; full tables live in refs and data (INV-034, MEDIUM)
- **Source**: invariant probe INV-034, item 25 (option b); debate point C-049 (Change 52).
- **Target**: Base section 13 Q12 Overview, the sentence from "The `SKILL.md` budget is tight" to "this is an estimate, not a count." (replace), and Recommendation sentence "If the router runs over, the error table's scenario text moves to `refs/errors.md` and `SKILL.md` keeps the list of codes, so IC R20's two-way check still holds." (replace); section 12.3 opening sentence (replace).
- **Text** (Q12): "The router lists the error codes by name only, as few to a line as IC R20 allows; the full table (code, wave, when, effect, exit) lives in `refs/errors.md` and `data/error-codes.json`, with the two-way test of section 12.1, and the result block's keys live in `refs/return-contract.md`. `SKILL.md` stays at most 127 lines, pinned by this skill's own test (no existing test pins 127; the coordinator's caps a router at 200). The earlier estimate of about 126 lines counted 22 codes and no longer holds for 35."
- **Text** (12.3 opening): "Every code is named in `SKILL.md`, and its row is in `refs/errors.md` and in `data/error-codes.json`, in both directions (IC R20)."
- **Test**: `test_iteration_plan_protocol.py`: "`SKILL.md` at most 127 lines; its error section names codes only; every code has a row in `refs/errors.md`".
- **Risk**: Medium: the 127-line fit is still a claim until the first build counts it (Change 52).

### Change 76: Every worker has a deadline (INV-036, MEDIUM)
- **Source**: invariant probe INV-036, item 26; shared assumption A-005 (Change 82).
- **Target**: Base section 7.10 Workers (V1 line 358) (append); section 11.2 contradiction 3 (append).
- **Text** (7.10): "Each worker also has a deadline: `iterplan quiet <file>` reports `deadline` when the file has not changed for `worker_deadline_minutes` (20, `data/thresholds.json`) since the worker started, and the session then replaces the worker once on the same stub, as for a failing checker; a second deadline or failure stops the wave with `E-ITER-WORKER-STALLED`. If the installed skill cannot use background Bash under its `allowed-tools` (UNVERIFIED), the session runs `quiet` at its next turn instead of being woken, the quiet rule reads 'the checker passes and the worker has returned', and a worker that never returns is caught only when the session next runs `quiet`."
- **Text** (contradiction 3, append): "Partly settled if background Bash is not available to the installed skill (section 7.10)."
- **Test**: `test_state.py` (or a `test_quiet.py`): "a stub unchanged for 20 minutes makes `quiet` report `deadline`; one changed inside that time does not".
- **Risk**: Medium: the waking mechanism is UNVERIFIED for an installed skill.

### Change 77: Ongoing-work branch matching is bounded (INV-038, MEDIUM)
- **Source**: invariant probe INV-038, item 27; project branch names `<login>/issue-<N>[-<words>]` (project CLAUDE.md, worktree "Names").
- **Target**: Base section 7.5 `ongoing` row (V1 line 308), the clause "remote branches whose name holds `issue-<number>`" (replace).
- **Text**: "remote branches of the issue's own repository whose name holds `issue-<number>` followed by `-` or by the end of the name".
- **Test**: `test_ongoing_live.py`: "`issue-12` does not match `issue-120-x` or `issue-1234`, and matches `login/issue-12-words`".
- **Risk**: Low.

## Planned Changes From Shared Assumptions

Source of every change here: the A-001 to A-005 rows of `debate/tally-round2.md` and the "Shared-assumption responses" of R2-A, R2-B and R2-C. All three advocates gave the same token on each.

### Change 78: Check the writer's Project write capability at wave 0 and show the result before approval (A-001, REJECT)
- **Source**: A-001 rejected by all three (R2-A, R2-B, R2-C A-001); invariant probe INV-008 (ADDRESSED by this, with the note that "unknown" must be a brief line, not a pass).
- **Target**: Base section 7.5 `intake` row (append); section 3 wave 0 "Ends when" (append); section 8.2 `approval-brief.md` (append).
- **Text**: "At wave 0 `intake` runs a check of the writer's Project write capability that changes nothing and records `project_write: yes`, `no` or `unknown` in `facts.json` (the exact API field for fine-grained tokens is UNVERIFIED; until it is settled the result is `unknown`). `no` makes every `board-add` and `iteration` row restricted, listed for a person who can make it. `unknown` is shown first under 'what yes does' in the approval brief as 'Project write not verified'. Neither is ever counted as a pass."
- **Test**: `test_apply.py`: "a `no` result makes every `board-add` and `iteration` row restricted; `unknown` heads the brief's write list".
- **Risk**: Low.

### Change 79: Tell an unset issue field from an unreadable one (A-002, QUALIFY)
- **Source**: A-002 qualified by all three; invariant probe INV-014 (ADDRESSED by this).
- **Target**: Base section 5.3 factor rows "Priority" and "Complexity" (append to "This design"); section 5.5 Order (append).
- **Text**: "Organization issue fields (Priority, Complexity) are used only where the account can read them. An issue with no value sorts after the lowest value and its card is flagged `unset`; an `orgs/<org>/issue-fields` endpoint the account cannot read stops wave 0 with `E-ITER-GH-READ`. The key is the last tie-break, so the order is the same on every run."
- **Test**: `test_map.py`: "an issue with no Priority sorts after Low and is flagged `unset`"; `test_ongoing_live.py` or `test_config.py`: "an unreadable issue-fields endpoint stops wave 0".
- **Risk**: Low.

### Change 80: Read the identity file without a checkout, from a recorded ref (A-003, QUALIFY)
- **Source**: A-003 qualified by all three (R2-A: from the live default branch, ref recorded; R2-B: from a ref recorded in the run, never equating default and daily; R2-C: record the source ref, do not equate default and daily).
- **Target**: new sub-section 4.7 (insert after 4.6 of Change 14).
- **Text** (new `### 4.7 Reading the identity file`): "The identity file is read without a checkout, through `lib/gh.py` and the contents API (read only), from the repository's live default branch, the only ref knowable before any role resolves; `facts.json` records the ref and the commit read. Reading the file from the default branch never makes that branch a role (section 4.6). The identity-file work must agree to this bootstrap; its file name and format are UNVERIFIED."
- **Test**: `test_branches.py`: "the identity file is read from the default branch with its commit recorded, and the default branch still resolves no role".
- **Risk**: Medium: rests on where the identity-file work puts the file (UNVERIFIED).

### Change 81: Fixtures come from recorded live responses (A-004, QUALIFY)
- **Source**: A-004 qualified by all three (R2-A changed from REJECT); invariant probe INV-035 cites the precedent `tests/issue_pipeline/fixtures/recorded/`.
- **Target**: Base section 12.1, opening paragraph (V1 line 526) (append).
- **Text**: "Fixtures of GitHub responses (organization issue fields, Project v2 GraphQL, sub-issue links, issue dependencies, collaborator permissions) are scrubbed copies of recorded live responses, kept under `tests/skills/iteration_plan/fixtures/recorded/` with a note of when and from which endpoint each was recorded (the `tests/issue_pipeline/fixtures/recorded/` precedent). A hand-written fixture is marked as hand-written and proves logic only. The opt-in live smoke test (`test_live_smoke.py`) checks that the recorded shapes still hold."
- **Test**: the protocol test: "every file under `fixtures/recorded/` has its provenance note".
- **Risk**: Low.

### Change 82: Measure "quiet" with a named verb, not a timer (A-005, QUALIFY)
- **Source**: A-005 qualified by all three (R2-A item 21 and New evidence 13; R2-B; R2-C changed from REJECT); debate points C-058 and X-015 (A: no timed nudge ladder).
- **Target**: Base section 3 opening paragraph, the sentence "'Quiet' means the file has not changed for 90 seconds (P section 9 completion rule)." (replace); section 7.10 Workers, the sentence "A worker's file is accepted when its checker passes and the file has been quiet for 90 seconds, never on its return message (P section 9)." (append after it); section 11.2 contradiction 3 (edit).
- **Text** (section 3): "'Quiet' means the file has not changed for 90 seconds, measured by `iterplan quiet` (section 7.10; P section 9 completion rule)."
- **Text** (7.10): "`iterplan quiet <file>` compares the file's modification time with now: it exits 0 once the file has not changed for `quiet_seconds` (90, `data/thresholds.json`), 1 while it is still changing, and reports `deadline` as Change 76 says. The session runs it in a background until-loop where the installed skill may use background Bash (the session's Bash tool blocks a foreground `sleep`), else at its next turn; whether `allowed-tools: Bash` allows the background option for an installed skill is UNVERIFIED. No Monitor tool and no message tool are used, and no timed nudge is sent."
- **Text** (contradiction 3 Settled as): "neither timed ladder: a worker's file is judged by its checker and `iterplan quiet` (90 seconds), with one replacement on the same stub and a 20-minute deadline; both ladders assumed a Monitor loop and message nudges that this skill's tools do not hold".
- **Test**: `test_state.py` (or `test_quiet.py`): "a file changed 10 seconds ago makes `quiet` exit 1; one unchanged for 91 seconds makes it exit 0".
- **Risk**: Medium: the waking path is UNVERIFIED; Change 76 says what happens without it.

## Changes NOT Being Made

**Points the base won, where the base approach stays.** Winner A in every row (tally round 2). "Kept" means the merge worker leaves the base text as it is apart from the changes named.

| Diff point | Non-base approach | Rationale for keeping the base, and what the merged text does |
|---|---|---|
| S-001 | B: one founding finding; C: no stance | Kept: the Design stance bounds where scaffolding is allowed; B's finding is added by Change 1 |
| S-005 | B and C: wave tables without A's step map and sourced Dropped table | Kept: Name column, where each Iteration 4 step went, a sourced Dropped table |
| S-006 | B: seven-script table; C: verb contract table | Kept: the per-verb Reads and Writes table is what makes one writer per file checkable |
| S-008 | B: eight gates; C: seven gates in prose | Kept: one gate row per wave with passer and on-failure; B's limits paragraph added by Change 43 |
| C-001 | B: `docs/designs/iteration-plan.md`; C: no path | Kept: `docs/designs/sc-iteration-plan.md`, the `sc-closeout.md` precedent |
| C-002 | B: three flags and no status; C: option-id start | Kept, with `--take-over` and `--amend-config` added by Changes 63 and 64 |
| C-003 | B: iteration in config; C: option id typed by the person | Kept: title resolved live, refused if absent; the resolved id is recorded by Change 34 |
| C-004, X-016 | B and C: run folders inside the checkout | Kept: `run_root` outside every checkout, configurable; worktrees are removed at cleanup (R2-B item 9) and `.gitignore` has no `.dev/iterations` entry; survival of the default is still UNVERIFIED |
| C-005 | B: silent on a changed config; C: refresh resolves it | Kept: frozen `config.lock.json`; Change 64 adds an explicit amend path |
| C-006 | B and C: a result block on a worker refusal | Kept: no block for `E-ITER-NOT-A-PERSON-SESSION` (coordinator `SKILL.md` line 87) |
| C-007 | B: open wait list with "Needs a ruling"; C: open waits | Kept as a closed list, now of four wait kinds (Change 4) |
| C-008, X-020 | B: two "last" lines; C: marker inside the block | Kept: no block during a wait (coordinator `refs/return-contract.md` line 12, `SKILL.md` line 104) |
| C-010 | B and C: shorter Will Not lists | Kept and widened by Change 5 |
| C-011 | B: Category label; C: optional epic issue links | Kept; C's input issue types added by Change 8 |
| C-014, C-015, X-001 | B and C: relations or overlap before buckets | Kept: themes (wave 3) before cross-issue slices (wave 4), the only order that can run; refresh keeps it through Change 62 |
| C-016 | B: mechanical synthesis only | Kept: the independent `rf-qa` synthesis review at wave 4; its cap is a review-cap wait kind (Change 4) |
| C-018 | B: own wave 5; C: wave 1 and 7 | Kept: `carryover` and `ongoing` at wave 1 and again inside `live` |
| C-019 | B: five sub-steps at wave 1; C: generic re-entry | Kept: wave R by hash; Change 62 adds theme placement |
| C-020 | B and C: no status invocation | Kept: `--status` writes a new file from live reads |
| C-021 | B: drops waves A and F and loses coverage; C: keeps them | Kept: A's sourced Dropped table |
| C-024 | B: `owner` role name; C: an approver list | Kept: exactly one active `approver` |
| C-025, X-021 | B: required zone but "Central" in text and tests; C: fixed `America/Chicago` | Kept: required IANA `time_zone`, logs in UTC, no team zone in skill text (consistency rule 9) |
| C-028 | B: no capability data; C: capability with no source | Kept: closed `capability_tags` and a card `needs` field |
| C-029 | B and C: shares that sum to 1 | Kept: `share` 1 to 10, ties only |
| C-031, X-013 | B: title words refused; C: declarative selectors | Kept: card `area` decides, `title_words` only cross-checks (#926) |
| C-032, X-012 | C: themes in config | Kept: themes rebuilt per run, owners proposed and approved |
| C-033, X-017 | C: synthetic fixtures only | Kept: a test-only deny list plus structural patterns |
| C-035 | B: `hold-or-blocker` (UNVERIFIED); C: no new field | Kept: `gate`, `area`, `needs`, `open-questions` |
| C-036 | B: "Needs a ruling" wait; C: prose rule | Kept: gate kind as card data, refused when answered in the work |
| C-037, X-007 | B: picked-up work out as `picked-up` | Kept: in with its configured person and a Scope line; C's no-session-control rule added by Change 5 |
| C-038 | C: a scoped ruling wait per conflict | Kept: carry-over outranks card rules, a hard dependency on an out issue becomes an "after" line |
| C-039, X-010 | B: rule 12 excludes large question issues; C: waves A and F | Kept: only no-answer L and XL issues leave (rules 13 and 14) |
| C-041 | B and C: entry of live links into selection not stated | Kept: live blocked-by links count as `hard` and win over the card |
| C-043, C-044 | B: rule S makes worker adjustments outrank owned areas | Kept: eligibility filter, then rulings, ongoing work, area, assignee, same-owner by the higher rule |
| C-047 | B: `overrides.tsv`; C: `overrides.json` | Kept: `rulings.tsv` with recorder rules; C's `before` column added by Change 31 |
| C-048 | B: no driver; C: a less specified driver | Kept: one `iterplan.py` driver with `lib/` modules |
| C-050 | B: generic "Ends when"; C: receipts | Kept: one `ends_<wave>()` per row; receipts are the storage (Change 27) |
| C-051 | B: no numeric scheme; C: one exit per code | Kept: six shared exit codes |
| C-055 | B: local worktrees; C: local workspace evidence | Kept: remote branch names; the match is bounded by Change 77 |
| C-057, C-090, X-018, X-019 | B: a second writer of `questions.tsv` and of `overrides.tsv` | Kept: one writer verb per file, the dependency graph as a union in code |
| C-058, X-015 | B and C: a timed nudge ladder the tool list cannot run | Kept: no ladder; `iterplan quiet` (Change 82) and a deadline (Change 76) |
| C-060 | B: workflow once in `epic.md`; C: a published `workflow.md` | Kept: general steps once in the claim skill's `next-steps.md` |
| C-065 | B: a 30-minute age limit (invented, conceded) | Kept: "live newer than the last build" and `live` inside apply; Change 54 adds the plan projection |
| C-067, X-006 | C: the planner submits the publication pull request | Kept: a person opens it through `/sc:pr-submit --monitor 3` |
| C-068 | B: seven switchable classes; C: four mutations | Kept: blocked-by links only for `hard` edges between approved stories; B's switch and approval word added by Change 30; C's journal by Change 29 |
| C-071 | B: the current checkout; C: a publication object | Kept: a named handoff repository with `pr_role` and `read_role` |
| C-074 | B: checks links and bare keys only; C: rule with no checker | Kept: checked and finalized messages; C's "answers in the message" added by Change 38 |
| C-075 | B: "a rebuild regenerates"; C: generic move flow | Kept: an addendum in the target iteration's folder; Change 46 adds the normal checks and journal |
| C-077 | B: per-repository `base_role`; C: a story base role | Kept: every story's base is the `daily` role; Change 14 stops `daily` from meaning the default branch |
| C-079, X-022 | B: drops the synthesis reviewer; C: no bucket prompt | Kept: four `rf-analyst` prompt kinds and one `rf-qa` prompt; the merge prompt gains a `place` mode (Change 62) |
| C-088 | B and C: less exact claim citation | Kept: `refs/claim.md` line 46 cited; live links read as `hard` |
| C-092 | B: one wave 9 report; C: fields with no producer | Kept: the `status` verb; B's equality check and C's fields added by Change 39 |
| X-008 | B: leaving members are candidates; C: a per-story ruling | Kept: never a candidate, stories move by theme bundle |

**Points that no variant won, or that were not a contest** (winner NONE, 3 of 3).

| Diff point | What the advocates said | What the merged text does |
|---|---|---|
| C-009 | A and B hold the same pinned list; C's open list is weaker; not a contest between A and B | Keeps `allowed-tools: Read, Write, Edit, Bash, Task`, pinned by test; no Monitor tool (Changes 76 and 82 work without one) |
| C-064 | No single cap design is complete | Merged by Change 42 with Changes 57 and 58: no fourth review, Decision-only acceptance that never passes the gate, no reset on refresh |
| C-066 | All three forbid any exempt change after a PASS | Keeps section 9.4 "No change after a PASS is exempt" as written |
| C-083 | All three leave story supervision to the coordinator | Keeps M23 a non-goal; Change 47 adds B's note on the lost hours; Change 5 adds the Will Not item |
| C-084 | All three make ClickUp a non-goal | Keeps M28 a non-goal; Change 5 adds "write to ClickUp" to Will Not |
| C-085 | All three take SA 3.9.8 with an evidenced exemption | Keeps select rule 8 and the `umbrella-real-work` ruling |
| C-087 | All three leave large changes out unless the owner says so | Keeps select rule 11 and the approver `include` ruling |
| C-089 | All three gate holds, permission, spend and removal only | Keeps the `gate` kinds and rule 15 of P for questions |
| C-091 | All three derive counts from the folder and tests | Keeps the file-table test; Change 49 adds the error-table two-way check |
| C-094 | All three publish the feature layer as files | Keeps `feature.md` and the published `features/` folder |

**Non-base mechanisms deliberately not taken** (each was argued in the debate and lost, or is a smaller choice this plan makes).

| Mechanism | From | Why it is not taken |
|---|---|---|
| Offset key migration (`key_scheme: offset`) | C (V3 line 81) | "drop unevidenced offset migration" (R2-C C-012 note); offsets collide once numbers pass 1000 |
| `generation` in the result block | C (V3 line 316) | the generation lives in receipts and reviews (Change 27); C's own note asks not to inflate the public block; only `next` is added |
| `with <class>` in the approval line | B (V2 line 245) | every write kind is on by config default, so the line only needs `without` |
| A 30-minute live age limit | B (V2 line 246) | invented, conceded by B (R2-B item 15) |
| A publication manifest and a published `workflow.md` | C (V3 lines 148, 181) | no named reader (C-060, C-072) |
| In-checkout run records and a `.gitignore` row | B (V2 lines 15, 488) | C-004 A; dropped from the registration list by Change 51 |
| A fixed run order `iter_build.py all` | B (V2 line 174) | one writer per file removes the need (C-090 A) |
| An accept path for findings graded Missing | B (V2 line 245, all but Safety) | the invariant probe's rule allows Decision findings only (Change 58); C allowed none |
| `review-extra` ruling and a coordinator relay of approval words | base (V1 lines 355, 413, 421) | removed by Changes 31, 41 and 42 (X-003, X-005) |
| Base pair score with a threshold of 6 | base (V1 line 314) | replaced by Change 24 (C-086, X-014) |
| Base blanket removal of a departing login | base (V1 line 261) | replaced by Changes 23 and 60 (X-009) |
| Base kept hand edits in a notes section and `handoff.prev/` | base (V1 lines 451 to 455) | replaced by Change 45 (C-073) |
| INV-019, the approval line's full-hash form | invariant probe (LOW) | recorded in Change 41; the line compares the 12-character plan code, like B |

## Cross-Section Consistency Rules

Each fact below must read the same in every section after the merge. The canonical form is the base's unless a change named here replaces it. A merge worker that meets another form in its range rewrites it to this one.

1. **Sub-section numbers** (Change 3). Section 1: 1.1 Identity table, 1.2 Will Do and Will Not Do. Section 2: 2.1 Levels, 2.2 Identity of an issue across repositories, 2.3 Every repository in scope, 2.4 Input issue types. Section 3: 3.1 Wave table, 3.2 Where the Iteration 4 steps went, 3.3 Order change against P, 3.4 Dropped from P. Section 4 (opening paragraph unnumbered): 4.1 Who owns each part, 4.2 Fields (with "Not in the config on purpose"), 4.3 Validation, 4.4 No literal in the skill, 4.5 Shape example (with the example-file paragraph), 4.6 Branch roles and the identity file, 4.7 Reading the identity file. Section 5: 5.1 Weights or tier rules, 5.2 What the cards carry, 5.3 Each factor, 5.4 Selection rules, 5.5 Order, 5.6 Dependency grammar. Section 6: 6.1 Who may take a story (items 1, 2, 2a, 3, 4), 6.2 Rules, first match wins, 6.3 Whole themes to one person, 6.4 Theme owner proposals, 6.5 Capacity and split, 6.6 A lighter load for newer people, 6.7 The leaving person, 6.8 Rule 12 against R39 and R42, 6.9 Clearing the way for the planned owner. Section 7: 7.1 One driver, 7.2 Rules every verb follows, 7.3 Exit codes, 7.4 Library modules, 7.5 Verbs, 7.6 `check map`, 7.7 `check handoffs`, 7.8 `apply`, row by row, 7.9 Rulings, 7.10 Workers. Section 8: 8.1 Markers and template classes, 8.2 Inventory, 8.3 What is repeated in every story file, 8.4 Data file schemas, 8.5 Owner-facing style. Section 9: 9.1 Kinds of gate, 9.2 Gate table, 9.3 The review loop, 9.4 No change after a PASS is exempt, 9.5 At the cap, 9.5a Accepting open findings at the cap, 9.6 Approval is bound to what was reviewed, 9.7 What the gates do not cover. Section 10 (opening paragraph unnumbered): 10.1 The run folder, 10.2 Board writes and read-back, 10.3 The published handoff, 10.4 How hand edits survive a rebuild, 10.4a Which copy the fence check reads, and what the hash covers, 10.5 Moves into another iteration, 10.6 Messages, 10.7 Status reports. Section 11: 11.1 The 34 gaps, 11.2 The 13 contradictions. Section 12: 12.1 Tests, 12.2 Defect class to check to test, 12.3 Error codes, 12.4 Result block, 12.5 Registration checklist. Section 13: `### Q<n>. <title>` for Q1 to Q12, then `### Decisions that belong to the person`.
2. **Waves** (base names kept): 0 Intake; 1 Snapshot and state of work; 2 Cards; 3 Themes and dependencies; 4 Cross-issue analysis; 5 Selection; 6 Assignment; 7 Work map and producer self-check; 8 Handoffs, owner files and regression check; 9 Independent review; 10 Live check and approval; 11 Apply to the board; 12 Publish brief and messages; 13 Close and return; R Refresh. Wave 10 commands are `live`, `plan-writes`, `brief`, `ruling approve` in that order (Change 56). No other wave number or name is used.
3. **Verb names** (`iterplan <verb>`): `intake` (and `intake --amend`), `pull` (and `pull --refresh`), `carryover`, `ongoing`, `prepare`, `prepare merge`, `prepare place`, `prepare qa`, `check cards`, `check buckets`, `pairs` (and `pairs --new`), `check links`, `apply links`, `select`, `assign`, `build map`, `check map`, `build handoffs` (with `--accept-overwrite <file>` and `--prune`), `check handoffs`, `ruling add`, `ruling list`, `ruling approve`, `live`, `plan-writes`, `brief`, `apply` (and `apply --approved <id>`), `publish-prep`, `status` (and `status --final`), `prs`, `worker` (`--stub <file> --id <id>`, `--take-over`), `quiet <file>`. Shared options: `--rebuild` on the `prepare` verbs and `pairs`; `--complete <file>` on the check verbs. Command flags: `--config`, `--iteration`, `--resume <run-id>`, `--refresh`, `--status <run-id>`, `--take-over`, `--amend-config`.
4. **Error codes** (35, Change 49; the router names them, `refs/errors.md` and `data/error-codes.json` hold the rows): `E-ITER-NOT-A-PERSON-SESSION`, `E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-GH-AUTH`, `E-ITER-WRITER`, `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`, `E-ITER-ROLE-UNRESOLVED`, `E-ITER-RUN-NOT-FOUND`, `E-ITER-RUN-LOCKED`, `E-ITER-GH-READ`, `E-ITER-SNAPSHOT-COUNT`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-WORKER-STALLED`, `E-ITER-RULING-INVALID`, `E-ITER-CYCLE`, `E-ITER-THEME-TOO-LARGE`, `E-ITER-NO-OWNER`, `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED`, `E-ITER-LIVE-DRIFT`, `E-ITER-LIVE-STALE`, `E-ITER-REVIEW-CAP`, `E-ITER-REVIEW-STALE`, `E-ITER-NOT-APPROVER`, `E-ITER-APPROVAL-REFUSED`, `E-ITER-APPROVAL-STALE`, `E-ITER-NOT-APPROVED`, `E-ITER-KIND-NOT-APPROVED`, `E-ITER-WRITE-FAILED`, `E-ITER-WRITE-DRIFT`. `E-ITER-BRANCH-UNRESOLVED` does not exist any more; B's names `E-ITER-QA-OPEN-BLOCKING`, `E-ITER-PLAN-CHANGED`, `E-ITER-READBACK-MISMATCH`, `E-ITER-LOCK` are never used (their meaning is `E-ITER-REVIEW-CAP`, `E-ITER-APPROVAL-STALE`, `E-ITER-WRITE-FAILED`, `E-ITER-RUN-LOCKED`).
5. **Check ids**: `MAP-1` to `MAP-24` (`check map`, section 7.6; MAP-23 from Change 33, MAP-24 from Change 73); `HND-1` to `HND-15` (`check handoffs`, section 7.7); every review check line `Q-<target>-<n>`; finding ids `<target>:<check-id>:<subject>` (Change 57). "Checks 18 to 20" becomes "MAP-18 to MAP-20" everywhere.
6. **Gates**: fourteen, G1 to G14, with the base's names; G5 and G10 use the review-cap wait kind; G12 is the typed approval line. No gate is added or removed.
7. **Waits**: four wait kinds, named exactly **approval**, **review cap**, **branch role**, **publication hand-off** (Change 4). Every other person-facing outcome is a stop with a code.
8. **Review cap wording**: "at most 2 fix cycles, so at most 3 reviews of a finding id in a loop; there is no fourth review; a loop is opened only by the first build or a refresh; a refresh restarts the count only of ids whose subject inputs changed; only Decision-graded findings can be accepted, and an accepted cap is `capped-accepted`, never PASS". Finding grades are Decision, Missing and Safety (blocking) and minor.
9. **Time**: `time_zone` (an IANA name, required) for everything a person reads, UTC in logs; the word "Central" and the zone `America/Chicago` appear only in the spec header and the JSON example, never in a rule, a template, a script or a test name.
10. **Config field names**: `schema`, `organization`, `project_number`, `iteration_field`, `time_zone`, `repositories[]` (`key`, `repo`, `in_scope`, `handoff_home`, `branches`), `people[]` (`id`, `name`, `login`, `role`, `status`, `since`, `load`, `share`, `access`, `capabilities`), `writer`, `capability_tags[]`, `areas[]`, `light_profile` (`sizes`, `max_share_percent`, `max_stories`, `exclude`), `minimum_stories`, `handoff` (`folder`, `pr_role`, `read_role`), `writes`, `run_root`. Gone: `allowed_owners`, `people[].push`, `light_profile.allow_dependencies`, `light_profile.allow_shared_scope`.
11. **Thresholds** (`data/thresholds.json`): `batch_size` 14, `slice_size` 24, `overlap_title_words` 3, `quiet_seconds` 90, `worker_deadline_minutes` 20. The pair score and its threshold of 6 are gone.
12. **Data files**: `data/vocabulary.json` (every closed list, reasons including `no-writer`, exclude tags, journal statuses), `data/thresholds.json`, `data/error-codes.json`, `data/tsv-schemas.json`, `data/witnesses/`.
13. **Run-folder files** (section 10.1 is the single list): `state.json`, `run.lock`, `config.lock.json`, `facts.json`, `receipts/`, `workers.tsv`, `record.md`, `PLAN.md`, `snapshot/<stamp>/`, `snapshot/current`, `keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv`, `known.tsv`, `prs.tsv`, `carryover.tsv`, `ongoing.tsv`, `live/<stamp>.tsv` and `.md`, `live/plan-facts.tsv`, `inputs/`, `manifest.tsv`, `batches/`, `cards/` (batch files, re-check files, `closed.tsv`), `prompts/`, `heartbeats/`, `plan/` (`buckets.md`, `theme-additions/<stamp>.md`, `links/`, `link-dependencies.tsv`, `overlaps.tsv`, `same-owner.tsv`, `questions.tsv`, `connected.tsv`, `selection.tsv`, `assignment.tsv`, `themes.tsv`, `map.json`, `lanes.tsv`), `rulings.tsv`, `approvals.tsv`, `overview/<person id>.md`, `approval-brief.md`, `handoff/`, `qa/` (with `qa/counts.tsv`), `apply-plan.tsv`, `apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `publish/`, `publish-brief.md`, `messages/<person id>.md`, `drift/`, `status/`, `backup/before-<verb>-<n>/`, `tmp/`. Gone: `handoff.prev/`, `cards/archive-closed.md`, `plan/map.md`, a published `RECORD.md` and a published `map.json`. Each file keeps exactly one writer verb.
14. **Write kinds** (section 7.8): `board-add`, `iteration`, `assignee-add`, `assignee-remove` (reasons `reassign` and `left`), `blocked-by`, `blocked-by-remove`. Journal statuses: `intent`, `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed`.
15. **Ruling kinds** (section 7.9): `include`, `exclude`, `move`, `person`, `theme-owner`, `umbrella-real-work`, `dependency`, `gate`, `route`, `scope`, `note`, `start`, `goal`, `answer`, `card`, `branch-role`, `assignee-keep`, `config-change`; the approval is not a ruling kind and lives in `approvals.tsv`. `review-extra` does not exist.
16. **Selection rules**: 16 rules; `no-writer` is rule 15 and the closure fixpoint is rule 16 (Change 20). Rules 1 to 14 keep their base numbers, so "rule 7", "rule 8", "rule 11", "rule 13" and "rule 14" references stay.
17. **Plan hash and plan code**: the file list of Change 55, word for word, in sections 9.6 and 10.1; the plan code is its first 12 hex characters; the approval line grammar of Change 41 appears once (section 9.6) and is cited elsewhere.
18. **Result block keys**: `run`, `wave`, `outcome`, `plan`, `board` (`written`, `unchanged`, `closed`, `restricted`, `mismatches`), `published`, `escalations`, `stop`, `next` (nine keys, Change 50).
19. **Branch roles**: role words `daily`, `staging`, `release`; resolution order identity file, config `branches`, `branch-role` ruling; "the live default branch never resolves a role" (Changes 14, 59, 80).
20. **References and text**: an issue is `<repository> #<number> (<one-line title>)`, a pull request `<repository> PR <number> (<one-line title>)`; display keys `<KEY>-<number>`; canonical identity (repository node id, issue number). No em or en dash anywhere in the merged specification.
21. **Worker kinds**: `rf-analyst` with four prompt kinds (card, merge with modes `merge` and `place`, links, re-check) and one `rf-qa` prompt with check lists `links`, `plan`, `handoffs`, `refresh`. No count of scripts or templates is typed anywhere (contradiction 10); tests check the file table against the folder.

## Risk Summary

Rollback for every change is the base text at the target named in the change (V1 line numbers given there); additive changes roll back by removing the inserted text.

| Change # | Risk | Impact if failed | Rollback |
|---|---|---|---|
| 3 | Medium | wrong sub-section numbers break cross references in all sections | rule 1 of the consistency rules is the only list; restore bold labels |
| 6, 70 | Medium | identity and display keys mixed up; a write targets the wrong issue | base section 2 identity paragraph and `lib/keys.py` row |
| 11, 65 | Medium | the `push` to `access` rename left half done across sections 4, 6, 7, 12 | base `people[].push` row and section 6.1 item 2 |
| 13 | Medium | four exclude tags with no card data never match | base `light_profile` row and section 6.6 |
| 14, 59, 80 | Medium | a repository with no identity file and no map stops every run at wave 0 | base `lib/branches.py` chain (but INV-010 then reopens) |
| 20 | Medium | renumbered selection rule cited by its old number | base selection table and section 6.1 paragraph |
| 23, 60 | Medium | removal rows the approver did not expect, or a planned owner who cannot claim | base section 6.7 (blanket removal, which X-009 rejected) |
| 29, 71 | Medium | the write loop misreads drift and skips or repeats a write | base section 7.8 loop (read, compare, write, read back) |
| 30, 74 | Medium | blocked-by links on by default stop claims if an edge is wrong | set `blocked-by` default to `false` in the `writes` row |
| 33 | Medium | a check lost or changed while being turned into a table | base 7.6 and 7.7 prose |
| 35 | Medium | templates in the wrong folder fail the protocol test; workers flip their own Status line | base section 8.1 paragraph |
| 36 | Medium | a remaining `map.md` reference points at a file that no longer exists | keep `plan/map.md` beside `PLAN.md` |
| 41, 55 | Medium | approval line and hash list disagree between sections 7, 9 and 10; every approval refused as stale | base `ruling approve` and section 9.6 (but INV-002 then reopens) |
| 42, 57, 58 | Medium | the cap counts wrongly: either never bites or bites on unrelated findings | base section 9.5 (but X-002 to X-004 then reopen) |
| 45, 61 | Medium | the fence check reads the wrong copy or stops every first build | base section 10.4 steps (which C-073 rejected) |
| 49, 75 | Medium | the error list and its table drift apart; the router passes 127 lines | the two-way test catches it; move more router text to refs |
| 54 | Medium | wave 5 never goes stale on a real change | base `live` row (but INV-001's loop returns) |
| 56 | Medium | `plan-writes` and `apply` both write `apply-plan.tsv` | base wave 10 and `apply` rows (but INV-003's impossible order returns) |
| 62 | Medium | a refresh with new issues cannot finish wave 3 | base wave R (but INV-030 returns) |
| 63, 64 | Medium | a take-over or an amend loses a worker's file or marks too little stale | remove the two flags; a new run is the fallback |
| 76, 82 | Medium | without background Bash the quiet rule is "checker passed and returned" | stated in the change; contradiction 3 marked partly settled |
| 1, 2, 4, 5, 7 to 10, 12, 15 to 19, 21, 22, 24 to 28, 31, 32, 34, 37 to 40, 43, 44, 46 to 48, 50 to 53, 66 to 69, 72, 73, 77 to 79, 81 | Low | one passage or one table row wrong; no other section depends on it beyond the "Also touches" lines | remove or revert the one passage |

Overall: Medium. Thirty changes are graded Medium in their own entries and none High; Changes 59, 65, 70, 71 and 74 are Low on their own and sit in a Medium row only because they share its target with a Medium change. Every Medium change replaces a base mechanism that the debate or the probe showed to be wrong, and each names the base text to fall back to. The pairs most likely to be applied inconsistently by two workers are Changes 41 and 55 (approval line and hash, sections 7, 9, 10), Changes 29 and 56 (`apply-plan.tsv` and the journal, sections 3, 7, 10) and Changes 45 and 61 (fence, sections 8, 10, 12); consistency rules 13, 14 and 17 fix their shared facts.

## Review Status

- [x] Auto-approved (default; the run is non-interactive)
- [ ] User-approved (`--interactive`)
- Approved by: auto
- Approval timestamp: 2026-12-10 (date of this step; the exact time was not recorded)
- Inputs read in full for this plan: `base-selection.md`, `debate/tally-round2.md`, `debate/round2-A.md`, `debate/round2-B.md`, `debate/round2-C.md`, `invariant-probe.md`, `diff-analysis.md`, and all three variants. Facts re-checked in the worktree for this plan: `src/superclaude/core/HOW-WE-WORK.md` lines 297 and 305 (Change 51), `tests/skills/test_coordinator_protocol.py` lines 26 to 30 and 183 to 204 (Changes 35 and 52), `src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 44 (Change 60). Everything else is cited from the debate files and marked UNVERIFIED where they mark it.
