# S-mapping: T0 to T1 (Standard) and T2 (Lite)

Date: 2026-11-27. Sources: `T0-skeleton.md` (line numbers L<n> are lines of that file), `S-findings.md` (rule numbers R<n> are the numbered SIMPLIFICATION RULES in its section 9), `T1-standard.md`, `T2-lite.md`. All paths are in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/templates/.

Key for the T1 and T2 columns (the first letter is the primary action): **K** kept verbatim (emoji removed is still K), **S** shortened (same job, fewer words or columns), **M** merged into another element (named), **D** dropped.

## 1. Map of every T0 section

Rows 1 to 53 are PART 1 (the body) and the fill guide; rows 54 to 64 are PART 2 (the cards comment). The T1 and T2 cells start with the key letter. Rule numbers point to `S-findings.md` section 9.

| # | T0 section (lines) | T1 Standard | T2 Lite | Rules |
|---|---|---|---|---|
| 1 | Fill guide (L3-11) | S: one header comment of 7 sentences | S: one header comment of 3 sentences | R8, R14 |
| 2 | Hidden `[HUMAN] START` comment with who-wins rule (L17) | M: one sentence in the Tags paragraph | D | R11, R13 |
| 3 | `## [HUMAN]` heading (L21) | K: `## [HUMAN]`, emoji removed | D | R10, R12 |
| 4 | TL;DR alert (L23-24) | S: plain bold line, 3 sentences | S: plain bold line, 1 sentence | R8, R10, R13 |
| 5 | Case table: Case, Its session, Risk, Fix (L26-31) | D: risk and fix state go into TL;DR sentences 2 and 3 | D | R3 |
| 6 | Mermaid flow (L33-36) | D | D | R10 |
| 7 | Assumed versus True table (L38-40) | M: into the "Tried and wrong" bullet | D | R3, R13 |
| 8 | Decisions heading and "None is decided" paragraph (L42-44) | S: one paragraph (reply code, pick is a suggestion, silence, authority list, N/A rule) | S: only the column header "Decision (OPTIONAL)" | R7, R8, R13 |
| 9 | Decision index table (L46-48) | S: 5 columns; one row carries what a whole card carried (see rows 55-64) | S: 3 columns | R8, R9 |
| 10 | Parked line (L50) | D | D | R2, R11 |
| 11 | Labels and classes details (L52-57) | M: authority vocabulary as one sentence in the decisions paragraph; class vocabulary dropped | M: "(Owner answer or Agent-accepted default)" in the pick cell | R2, R8 |
| 12 | Already settled details and table S1.. (L59-67) | M: a decided item is a row marked ANSWERED; a settled fact is a fact row | D | R3, R11 |
| 13 | Check an agent's answer checklist (L69-72) | M: into the Done when checkboxes | M: into the one Done-when checkbox | R3 |
| 14 | CAUTION alert (L74-75) | M: first bullet of the Forbidden list | M: header comment and Pick-up placeholder | R3, R10 |
| 15 | Provenance line (L77) | S: one italic line (date, who); "not verified" lives once, in the Pick-up note | D | R11, R13 |
| 16 | Glossary details (L79-86) | D: terms are explained where first used | D | R10 |
| 17 | `## [/HUMAN]` heading and end comment (L88, L90) | K: heading kept; hidden comment dropped | D | R10, R11 |
| 18 | `## [AGENT]` heading (L94) | K | D | R11, R12 |
| 19 | Read order (L96) | D: the template order is the read order | D | R11 |
| 20 | Tags paragraph (L98) | S: one sentence; "judge-checked" dropped; precedence rule added | M: tag names in the "What was tried" placeholder | R8, R11 |
| 21 | Metadata line (L102) | D: type, label and component are GitHub fields; base branch moved (row 34) | D | R3 |
| 22 | Goals and Non-goals table (L104-106) | S: two bullets, G1 and N1 | D | R9, R13 |
| 23 | Preflight (L108) | M: into Pick-up "Re-check first" | M: into the "Relevant files and links" placeholder | R3 |
| 24 | Stop and ask the owner (L110) | M: into the Forbidden and stop-and-ask list | M: Pick-up placeholder (typed go only) | R3 |
| 25 | Guardrails (a) (b) (c) (L112) | M: allowed files and diff size into the first "Relevant files" bullet; no secrets into the Forbidden list | D | R3, R13 |
| 26 | Fact register F1.. (L114-118) | S: 4 columns; Kind folded into the tag as "volatile" | M: a re-check command per fact in the "Relevant files and links" placeholder | R8, R11 |
| 27 | What was tried 1: Summary pointer (L122-124) | D: vestigial | D | R11 |
| 28 | What was tried 2: Timeline table (L126-130) | D: history, nobody acts on it | D | R2 |
| 29 | What was tried 3: Verified mechanism (L132-134) | M: each bullet becomes a fact row | M: into the "What was tried" placeholder | R3 |
| 30 | What was tried 4: Root causes (L136-138) | M: into "Tried and wrong" | D | R4 |
| 31 | What was tried 5: Tried, Rejected, Proposed, Drawbacks, Rollback (L140-150) | S: three bullets; Drawback and Rollback live inside Proposed | M: the one placeholder | R9 |
| 32 | What was tried 6: Corrections to earlier notes (L152-154) | D | D | R2 |
| 33 | Relevant files header paragraph: repo, never-upstream, checkout (L156-160) | S: repo and base branch in one bullet; upstream and checkout detail dropped | D | R14 |
| 34 | A. Files to change table (L162-166) | S: "Allowed files" plus one bullet per path | M: paths in the placeholder | R9 |
| 35 | B. Follow-up files (L168-170) | D: a follow-up is another issue | D | R1 |
| 36 | C and D. Files to read, runtime state (L172-183) | M: files to read become path bullets; runtime state dropped | D | R4 |
| 37 | E. Overlapping issues and pull requests (L185-203) | S: one "Related issues and pull requests" bullet; five-way typing and full table dropped | M: links in the placeholder | R2, R9 |
| 38 | F. Past, present, future decisions (L205-209) | D: owner rulings show as authority labels in decision rows; contract rules live in CLAUDE.md | D | R14 |
| 39 | G. Broader implications (L211-213) | D | D | R2 |
| 40 | Done when: Step 0 (L217) | D: covered by the decisions paragraph and the Pick-up rule "change no file until the owner answers" | D | R3 |
| 41 | Layered definition of done L1-L6 (L219-230) | S: 3 checkboxes with commands | S: 1 checkbox with its command | R9 |
| 42 | Part A numbered checks (L232-236) | M: into the first checkbox | M | R9 |
| 43 | Part B optional follow-up (L238-245) | D | D | R1 |
| 44 | Part C owner-only decisions (L247-249) | M: a decision row with its authority label | D | R3 |
| 45 | Out of scope (L251-253) | M: into the non-goal bullet N1 | D | R3 |
| 46 | Pick-up: Read this first (L257-259) | S: two sentences | S: one placeholder | R8 |
| 47 | Pick-up: Re-check these first (L261-266) | S: one numbered example | M: row 23 | R9 |
| 48 | Pick-up: Decisions made, open, forbidden: Settled and Open (L270-272) | M: the decision table is the single copy; the first-output rule is in "Read this first" | D | R3, R11 |
| 49 | Pick-up: Forbidden list (L274-280) | S: 4 bullets; the repo bans (L277-280) dropped | M: typed-go limb only | R14 |
| 50 | Pick-up: Hazards and gotchas (L282-284) | M: into the case-bans bullet | D | R3 |
| 51 | Pick-up: Not verified (L286-288) | K | D: the UNVERIFIED tag marks it | R11 |
| 52 | Pick-up: How to answer (L290-292) | D: the header comment says "Plain English, no em dashes" | D | R14 |
| 53 | `## [/AGENT]`, end comment, closing italic line (L294-300) | S: heading and one closing marker; the two repeated provenance lines dropped | S: closing marker only | R6, R11 |
| 54 | Cards comment heading, intro, "N/A on every card", "Under every answer" (L306-312) | D: no separate comment; the N/A rule is in the header comment | D | R1, R11 |
| 55 | Card: Identity (L319) | D: the row ID and question | D | R11 |
| 56 | Card: Need, with Choice, Why now, Affected, Cost of waiting (L321-325) | D: the TL;DR carries why now | D | R2 |
| 57 | Card: Conflicts (L327) | D | D | R2 |
| 58 | Card: Context, with words, needs-first, premises (L329-333) | M: needs-first into Status ("moot unless"); premises into the authority label | D | R3 |
| 59 | Card: Options table with For, Against, Reversible, Feasible (L335-340) | S: options and reply codes in one cell; the do-nothing option stays last | S: same, inline | R9 |
| 60 | Card: Pick (L342) | S: "because <reason>" plus the authority label | S: pick plus label | R8 |
| 61 | Card: Unknowns (L344) | D: the UNVERIFIED tag and the Not verified line | D | R3 |
| 62 | Card: Effects (L346) | D: the Related issues bullet | D | R3 |
| 63 | Card: Would flip (L348) | D | D | R2 |
| 64 | Card: Response with reply codes and wait line (L350-356) | K: the `D<n>-<letter>` scheme sits in the Options cell; the wait line is merged into "silence changes nothing" | K: the scheme only | R8, R11 |

## 2. Totals by action

Counted from the table above (64 rows; rows differ a lot in size, so this is a rough picture, not a weight).

| Action | T1 Standard (all 64) | T1 rows 1-53 | T1 rows 54-64 | T2 Lite (all 64) |
|---|---|---|---|---|
| K kept verbatim | 5 | 4 | 1 | 1 |
| S shortened | 19 | 17 | 2 | 9 |
| M merged | 18 | 17 | 1 | 14 |
| D dropped | 22 | 15 | 7 | 40 |

Reading: T1 keeps or reshapes 42 of 64 elements (K, S or M) and drops 22; most drops are the cards comment, history sections and decoration. T2 reshapes 24 and drops 40, so almost everything T2 keeps is a single line inside one of the four minimal headings.

## 3. What the pinned tests would require if either template replaced ISSUE-BACKLOG.md

Nothing was changed. The checks below are `tests/cli/test_issue_body_templates.py` (the pins on `src/superclaude/core/ISSUE-BACKLOG.md`). I applied the same logic by hand with `grep` and `awk` to the two drafts; I did not run pytest on them.

**If T2-lite.md replaced ISSUE-BACKLOG.md: no test edit is needed.**
- `test_body_file_has_exactly_its_four_headings[ISSUE-BACKLOG.md]`: the only lines that start with `#` are the four headings in the pinned order (checked by `grep -n '^#'`), and the line below each is a non-blank placeholder that does not start with `#` (checked by `awk`). This holds only because T2 puts the placeholder directly under each heading with no blank line, as the current file does. The TL;DR line and the decision table sit above the first heading, which the test allows because it looks only at lines that start with `#` and the line below each.
- `test_body_file_names_no_execution_key_or_clickup[ISSUE-BACKLOG.md]`: 0 hits for either phrase (case-insensitive).
- `test_body_files_shipped_and_installed_flat`: passes for any content, because it compares the installed copy with the source byte for byte.
- `test_claude_md_has_exactly_one_issue_rule_line`: unaffected, because rule 10 is not edited.
- Handoff: `ISSUE-HANDOFF.md` ends with "Who it is for" instead of "Pick-up note". A matching Lite handoff file would swap that one heading and its placeholder; its pin (`_HEADINGS["ISSUE-HANDOFF.md"]`) is unchanged.

**If T1-standard.md replaced ISSUE-BACKLOG.md: two pinned checks fail as it is written.**
1. `test_body_file_has_exactly_its_four_headings` fails: T1 has eight `##` lines (`[HUMAN]`, `[/HUMAN]`, `[AGENT]`, the four titles, `[/AGENT]`) and the four titles are no longer the first four.
2. The same test's "line below each heading is not blank" check fails: T1 leaves a blank line under every heading (the style of the simple templates).
- Smallest repair, with no test edit: render the four tags as bold lines (`**[HUMAN]**`, `**[/HUMAN]**`, `**[AGENT]**`, `**[/AGENT]**`) instead of `##` headings, and remove the blank line under each of the four titles. The tags stay visible and the four-heading pin passes unchanged.
- Alternative, with a test edit: change `_HEADINGS["ISSUE-BACKLOG.md"]` to the eight-item list in the file's order, and remove the blank line under every `##` heading, including the tag headings.
- `test_body_file_names_no_execution_key_or_clickup`: passes (0 hits).
- `test_claude_md_has_exactly_one_issue_rule_line` is unaffected unless rule 10 is reworded to choose between Lite and Standard; that reword would require editing the asserted substrings (`for work handed to`, `for parked work`, `fill every section`).

**Other effects of replacing either file.**
- A plain `superclaude install` skips a core file that already exists (CHANGELOG, 5.0.0 entry: "a plain install skips them if they already exist, as for every core file"), so existing installs keep the old text until a forced install.
- Text that says "four sections" would be stale for T1: `CHANGELOG.md` line 364 (history, leave as is) and `docs/testing/v5.0.0/impact-validation/leandro.md` line 42.
- The closing marker uses the `sc:issue:create` namespace. Nothing reads it in core files; the four skill templates' markers are pinned in `tests/skills/test_issue_protocol.py` only for their own stems.

**If T1 or T2 were added to `src/superclaude/skills/sc-issue-protocol/templates/` instead.**
- `test_every_named_path_exists_and_every_file_is_named` requires each new file to be named in a `SKILL.md` files-table row.
- `tests/skills/test_issue_protocol.py` pins the Priority, Fix approach and Test plan sections as the last three headings of every entry in `ISSUE_TEMPLATES`; T1 and T2 do not have them, so they must stay out of that table, or the plan block must be added to them.
- `refs/create.md` Wave 3 (the depth to template table) would need a row for each, and the Orca-flag scan (`test_st4_markdown_orca_command_lines_have_no_forbidden_flag`) already covers new templates (neither draft has an Orca command line).

## 4. Measured sizes

Measured with `wc -m` (characters; the two drafts are ASCII, so bytes are equal) after the last edit.

| File | Characters | Lines | Target (set in S-findings.md section 8) | Allowed band | Result |
|---|---|---|---|---|---|
| T0-skeleton.md (whole) | 26,152 | 356 | n/a | n/a | the source being simplified |
| T0 PART 1 (L15-302) | 20,418 | 288 | n/a | n/a | |
| T1-standard.md | 4,519 | 69 | 4,000 | 3,400 to 4,600 | +13.0% over target, inside the band; 17.3% of T0; 1.88 to 2.04 times a simple template (2,210 to 2,402) |
| T2-lite.md | 1,077 | 21 | 1,000 | 800 to 1,200 | +7.7% over target, inside the band; 4.1% of T0; 3.95 times the 273-character `ISSUE-BACKLOG.md` |

T1 is near the top of its band: it carries 12 REQUIRED and 4 OPTIONAL placeholders and 11 `N/A` references. If a smaller file is wanted, the cheapest cuts are the OPTIONAL "Rejected" bullet and the "Do not redo the investigation" sentence (about 200 characters together); I did not make them because both come from the research's highest-value items (rejected ideas and no repeated work).

## 5. What is lost, and where it still lives

The research (`template-research.md`) ranks the elements below as most valuable; this is where each one is in T1 and T2.

| Element | T1 Standard | T2 Lite |
|---|---|---|
| `[HUMAN]` and `[AGENT]` start and end tags | kept as `##` lines (see section 3 for the pin) | dropped (the four-heading pin allows no extra headings) |
| 3-sentence TL;DR | kept | one sentence |
| Decision index with reply codes | one inline table; each row has options with reply codes, the agent's pick with its authority label, a status, and the N/A rule | 3-column table, optional |
| VERIFIED, INFERRED, UNVERIFIED tags, fact list, re-check commands | tags sentence, a 4-column fact table with a re-check command, a Not verified line | tag names in one placeholder; re-check command asked for in the files placeholder |
| Goals and non-goals | G1 and N1 bullets | dropped |
| Done when as checkboxes with commands | 3 checkboxes | 1 checkbox |
| Forbidden and stop-and-ask list | 4 bullets | one clause in the Pick-up placeholder |
| The four template headings | kept | kept, pinned order |

What is lost and the risk of each loss.
1. **For and Against, Would flip and the Need block of a card are gone.** A decision row carries one "because" reason. A decision with real trade-offs or a sensitivity needs T0.
2. **T1 drops the repository bans** that T0 repeats (L277-280: no edits under `~/.claude/`, no staging of `.claude/` paths, no worktree for yourself, no Artifacts, no Opus default, `uv run` only, fork-only pull requests). `CLAUDE.md` and the owner's memory already carry them for a Claude Code session in this repo, but a reader without those files would not see them. If the owner wants them kept, add one OPTIONAL line to the Forbidden list: "Repo rules: <where they are written>" (about 40 characters).
3. **No diagram, no assumed versus true table, no glossary in T1 or T2.** A reader with no context gets plain sentences only. Use T0 when a picture or a glossary is needed.
4. **Counts to update by hand** (T0 flaw 1) shrink from three places to one: the "Decisions: <n> open" count in T1, plus the Status cell of the row that was answered. T2 has no counts.
5. **Marker namespace.** Both drafts end with `<!-- sc:issue:create template=issue-standard -->` and `... issue-lite -->`, matching the existing marker style. The owner may prefer a different namespace if these files are not meant to be routed by `/sc:issue`.
6. **Tests were hand-simulated, not run.** Section 3 records the logic used.

Which tier to use, in one line each (R14: one variable decides). T2 Lite: no decision, or one decision with an obvious pick. T1 Standard: two to about five decisions, or facts a blind agent must re-check. T0 Full: a decision that needs For and Against, a flip condition or an owner-only ruling, or a body that needs a diagram or a glossary.
