# T0 mapping: filed issue 918 to T0-skeleton.md

Skeleton: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/templates/T0-skeleton.md`
Originals: `.../templates/filed-918-body.md` (405 lines) and `.../templates/filed-918-cards-comment.md` (180 lines).
Skeleton line numbers are lines in T0-skeleton.md. Treatment key: V = kept verbatim, P = parameterised (generic frame kept, case content replaced), G = generic-ised (case-specific wording rewritten as a placeholder).

## 1. Map: issue body (PART 1)

| # | Original heading or block (filed body) | Orig. lines | Where in skeleton | Treatment | Placeholders used |
|---|---|---|---|---|---|
| B1 | `<!-- [HUMAN] START ... -->` hidden marker | 1 | L17 | P (rule text V; fact range replaced) | `{{last fact number}}` |
| B2 | Horizontal rule | 3 | L19 | V | none |
| B3 | `## 👤 [HUMAN]` | 5 | L21 | V | none |
| B4 | `[!IMPORTANT]` alert with ⚡ TL;DR | 7-8 | L23-24 | P (label and bold style V) | TL;DR sentence block |
| B5 | Case table (🎫 Case, 🚀 Its session, 🔴 Risk, 🛠️ Fix) | 10-15 | L26-31 | P (4 row labels V) | one per row; "Its session" may be N/A |
| B6 | Mermaid flowchart | 17-25 | L33-36 | P (`flowchart LR`, fence V; nodes replaced) | one node-list placeholder with N/A form |
| B7 | Assumed versus True table (Level, Stage, Who starts a worker, Where the values live) | 27-32 | L38-40 | P (column headers V; rows are `repeat`) | row name, assumed, true |
| B8 | `### 🗳️ Decisions: 🟡 4 open, ✅ 0 answered ...` heading | 34 | L42 | P (counts replaced) | `{{n}}` twice |
| B9 | "None is decided" paragraph (links the cards comment by heading) | 36 | L44 | V except card count, example code, suggested-order sentence | `{{N}}`, `{{k}}`, suggested-order placeholder |
| B10 | Decision index table (ID, question, Status, Needs first, Reply with) | 38-43 | L46-48 | P (columns V; rows `repeat for each card`) | 5 cell placeholders |
| B11 | 🅿️ Parked paragraph | 45 | L50 | P (lead-in V) | parked-items placeholder, OPTIONAL |
| B12 | `<details>` 🏷️ Labels and classes | 47-52 | L52-57 | V (whole block) | none |
| B13 | `<details>` ✅ Already settled + settled table S1 to S7 (6 columns) | 54-67 | L59-67 | P (summary counts and rows replaced; columns V) | counts, row cells |
| B14 | `### ✅ Check an agent's answer` (checklist, 5 items) | 70-76 | L69-72 | P (item 5 V; items 1 to 4 `repeat`) | one checklist placeholder |
| B15 | `[!CAUTION]` alert | 78-79 | L74-75 | P (first sentence V; rest replaced) | case-prohibitions placeholder |
| B16 | 🔎 provenance line | 81 | L77 | P (VERIFIED sentence V) | date, authors, not-verified list |
| B17 | `<details>` 📖 Glossary (Term, Meaning) | 83-96 | L79-86 | P (columns V; rows `repeat`) | term, meaning |
| B18 | `## 👤 [/HUMAN]` | 98 | L88 | V | none |
| B19 | `<!-- [/HUMAN] END ... -->` marker | 100 | L90 | V | none |
| B20 | Horizontal rule | 102 | L92 | V | none |
| B21 | `## 🤖 [AGENT]` | 104 | L94 | V | none |
| B22 | **Read order** paragraph | 106 | L96 | P (🔴 REQUIRED / 🟡 OPTIONAL frame V) | required list, optional list, follow-up pointer |
| B23 | **Tags** paragraph | 108 | L98 | P (tag definitions V) | date window, `{{last fact number}}`, `{{N}}` |
| B24 | `### Quick reference (REQUIRED)` | 110 | L100 | V | none |
| B25 | **Metadata** line | 112 | L102 | P (field names V) | type, component, projects, label, base branch, date, authors |
| B26 | Goals and Non-goals table | 114-119 | L104-106 | P (columns V; rows `repeat`) | row, G text, N text |
| B27 | **Preflight** | 121 | L108 | P (sentence V; command count replaced) | `{{n}}` |
| B28 | **Stop and ask the owner** | 123 | L110 | P (generic conditions V; one OPTIONAL slot) | `{{N}}`, case-specific stop slot |
| B29 | **Guardrails** (a), (b), (c) | 125 | L112 | P ((c) V; (a), (b) replaced) | part name, allowed files, size limit |
| B30 | **Fact register** lead-in and table (ID, Fact, Recheck, Kind) | 127-141 | L114-118 | P (lead-in and columns V; rows F1 to F11 `repeat`) | id, fact, command, kind |
| B31 | `## What was tried` | 143 | L120 | V | none |
| B32 | `### 1. Summary for a human` (pointer to HUMAN block) | 145-147 | L122-124 | V | none |
| B33 | `### 2. Timeline` table (Time, Event, Tag and source) | 149-160 | L126-130 | P (columns V; rows `repeat`) | timezone, date, row cells |
| B34 | `### 3. Where level and stage really come from (VERIFIED)` | 162-167 | L132-134 | G (title and bullets) | section title, bullet repeat |
| B35 | `### 4. Root causes` (RC1 to RC3) | 169-173 | L136-138 | P (heading V; items `repeat`) | RC id, tag, text |
| B36 | `### 5. What was tried, rejected, proposed` bullets (Tried and wrong, REJECTED x2, PROPOSED, OPTIONAL) | 175-181 | L140-145 | P (labels V) | per-bullet placeholders |
| B37 | **Drawbacks of the proposed fix (INFERRED)** numbered list | 183-187 | L147-148 | P (heading V) | drawbacks repeat |
| B38 | **Rollback** | 189 | L150 | P (label V) | rollback text |
| B39 | `### 6. Corrections to earlier notes (...)` numbered list | 191-200 | L152-154 | P (heading V; items `repeat`) | path, correction repeat |
| B40 | `## Relevant files and links` plus OPTIONAL-evidence line | 202-204 | L156-158 | P | part name |
| B41 | Repo, never-upstream and checkout paragraph | 206 | L160 | P (find-by-text sentence V) | fork, upstream, path, branch, sha, lag note |
| B42 | `### A. Files to change and the tests that pin them` table (Path, What for this issue) | 208-214 | L162-166 | P (columns V; rows `repeat`) | path, what-for |
| B43 | `### B. Files for the optional status change only` | 216-219 | L168-170 | P (heading frame V) | follow-up name, bullets repeat, N/A form |
| B44 | `<details>` C and D (summary V) | 221-240 | L172-183 | V frame | none for frame |
| B45 | `### C. Files to read, not change` | 224-230 | L175-177 | P | bullets repeat, N/A form |
| B46 | `### D. Runtime state (outside the repo; read only, never write)` | 232-238 | L179-181 | P | bullets repeat, N/A form |
| B47 | `### E. Overlapping issues, pull requests and decisions` heading and "By type" bullets (🔀 ⛓️ 🧩 🌳 📎) | 242-249 | L185-192 | P (five emoji labels V) | date, issue-number lists |
| B48 | `<details>` Full table (Item, State, Relationship) and links sentence | 251-275 | L194-203 | P (summary, columns V; rows `repeat`) | repo link base, row cells |
| B49 | `### F. Past, present and future decisions that bind this work` | 277-281 | L205-209 | P (3 labels V) | 3 bullets |
| B50 | `### G. Broader implications` numbered list | 283-290 | L211-213 | P (heading V; items `repeat`) | item repeat, N/A form |
| B51 | `## Done when` | 292 | L215 | V | none |
| B52 | **Step 0** paragraph | 294 | L217 | P (overstep sentence V) | card id, choices, recommendation content |
| B53 | `### Layered definition of done for Part A (🔴 REQUIRED)`, L1 to L6 checklist, closing sentence | 296-307 | L219-230 | P (L2, L4 V; L1, L3, L5, L6 parameterised) | commands, allowed files, fork |
| B54 | `### Part A: the contract edit (required if ...)` numbered checks 1 to 7 | 309-325 | L232-236 | G (check list collapsed to one `repeat` placeholder that names the 7 kinds of check) | one big placeholder |
| B55 | `<details>` 🟡 OPTIONAL Part B and its checks 1 to 5 | 327-338 | L238-245 | P (summary frame V; checks `repeat`, N/A form) | part name, choice |
| B56 | `### Part C: owner-only decisions` | 340-342 | L247-249 | P | one paragraph placeholder |
| B57 | `### Out of scope (file separately, do not fold in)` | 344-346 | L251-253 | P | list placeholder |
| B58 | `## Pick-up note` | 348 | L255 | V | none |
| B59 | `### Read this first (30 seconds)` | 350-352 | L257-259 | P (instruction sentences V) | built-state sentence, login, `{{N}}` |
| B60 | `### Re-check these first` numbered list and Read-tool sentence | 354-363 | L261-266 | P (sentence V) | command repeat |
| B61 | `### Decisions: made, open, forbidden`: **Settled**, **Open** | 365-369 | L268-272 | V except S-range and `{{N}}` | `{{last}}`, `{{N}}` |
| B62 | **Forbidden** list (9 bullets) | 371-380 | L274-280 | P (orig. bullet 1 kept with fork and upstream replaced; orig. bullets 6, 8, 9 V; orig. bullets 2 to 5 merged into one case-ban slot; orig. bullet 7 became a second case slot) | fork, upstream, 2 case-ban slots |
| B63 | `### Hazards and gotchas` | 382-389 | L282-284 | P | bullets repeat, N/A form |
| B64 | `### Not verified (do not state as facts)` | 391-393 | L286-288 | P | list placeholder |
| B65 | `### How to answer` | 395-397 | L290-292 | V | none |
| B66 | Horizontal rule, `## 🤖 [/AGENT]` | 399-401 | L294-296 | V | none |
| B67 | `<!-- [/AGENT] END. Provenance ... -->` marker | 403 | L298 | P (frame V) | provenance, research path |
| B68 | Closing italic line | 405 | L300 | P (frame V) | date, path |

## 2. Map: decision-cards comment (PART 2)

The four filed cards (D1 to D4) share one layout. The skeleton holds that layout once with `{{repeat the block below once per card}}`. Rows below give the original lines of D1 and then where D2 to D4 differ.

| # | Original heading or block (filed comment) | Orig. lines | Where in skeleton | Treatment | Placeholders used |
|---|---|---|---|---|---|
| C1 | `## 🗳️ Decision cards D1 to D4` | 1 | L306 | P (N replaced) | `{{N}}` |
| C2 | Intro paragraph (index, settled table and legend are in the body; card wins on decisions, register wins on facts) | 3 | L308 | V except example code and fact range | `{{k}}`, `{{last fact number}}` |
| C3 | "On every card below these are N/A" paragraph | 5 | L310 | G (the N/A list is case-specific; frame V) | one REQUIRED list placeholder |
| C4 | "Under every answer" paragraph | 7 | L312 | P (generic sentence V; case actions replaced) | case-actions slot |
| C5 | `<details><summary><b>D1</b> · ... · <code>OPEN</code></summary>` (D2 L50, D3 L93, D4 L138; D3 adds "only if D2 is D2-b") | 9-10, 49-50, 92-93, 137-138 | L316-317 | P | card number, short question, optional dependency |
| C6 | **🆔 Identity** | 12 (D2 52, D3 96, D4 140) | L319 | P (D1, D2 add "also: Part C item") | question text, optional C-item |
| C7 | **❓ Need** with Choice, Why now, Affected, Cost of waiting | 14-18 (D2 54-58, D3 97-101, D4 142-146) | L321-325 | P (4 sub-labels V) | 4 placeholders |
| C8 | **🏷️ Conflicts** (D4 only, between Need and Context) | 148 | L327 | P, kept on every card with N/A form | conflicts placeholder |
| C9 | **📚 Context**: Words used, Needs first, Premises (D1 inline; D2, D3, D4 as a 3-column table) | 20 (D2 60-65, D3 103-108, D4 150-155) | L329-333 | P (both forms offered in one placeholder; table columns Premise, Authority label, Source V) | terms, needs-first, premise rows |
| C10 | **🧭 Options** table (Option and what it does, For, Against, Reversible · Feasible) | 22-28 (D2 67-73, D3 110-117, D4 157-163) | L335-340 | P (columns V; rows `repeat`; do-nothing row REQUIRED) | letter, name, for, against, reversible-feasible |
| C11 | **⭐ Pick (agents')** | 30 (D2 75, D3 119, D4 165) | L342 | P (frame "Beats ... Uncertainty:" V) | letter, condition, reasons, uncertainty |
| C12 | **🔍 Unknowns** | 32 (D2 77, D3 121, D4 167) | L344 | P | unknowns text |
| C13 | **🔗 Effects** (ends "Permission: ...") | 34 (D2 79, D3 123, D4 169) | L346 | P | effects text, permission |
| C14 | **🔀 Would flip** (D1 has 2 flips; D3 is "N/A: no sensitivity step was run") | 36-38 (D2 81, D3 125, D4 171) | L348 | P (arrow, trigger/resolves frame V) | flip repeat, N/A form |
| C15 | **🗨️ Response**: Question, reply-code lines `D<n>-<letter>`, wait line | 40-45 (D2 83-88, D3 127-133, D4 173-178) | L350-356 | P (reply-code scheme `D<n>-<letter>` V) | question, one line per option, wait default |
| C16 | `</details>` close | 47 (D2 90, D3 135, D4 180) | end of card block | V | none |

## 3. Could not be turned into a template

1. **Four cards as one card.** D1 to D4 are collapsed into one repeatable card block. Their exact option sets, picks, flips and premises are case content and cannot be generic. Small differences between cards (D1 inline premises versus a table on D2 to D4; D1 lists "leave it" first; D3 summary has a dependency note; D4 has the Conflicts block) are covered by OPTIONAL wording in the placeholders, not by four separate skeletons.
2. **Part A checks 1 to 7 (body L309-325).** The seven numbered checks are the substance of this case (contract bullet wording, test names, command results). They became one REQUIRED placeholder that lists the seven kinds of check the original made. Their literal text cannot be generic.
3. **Mermaid diagram (L17-25).** The nodes are the story of this case. Only the `flowchart LR` frame, the emoji convention and the dotted-arrow idiom are kept.
4. **Sections 3, 4 and 5 of "What was tried" (L162-189).** Their prose is the verified investigation. Only the headings, the tag convention (VERIFIED, INFERRED), the RC numbering, the REJECTED, PROPOSED and OPTIONAL labels, the Drawbacks heading and the Rollback label are kept.
5. **Settled table rows S1 to S7 and fact register rows F1 to F11.** Row content is case-specific. The columns, the label vocabulary and the Class vocabulary are kept.
6. **Section F "Past, present and future".** The three labels are kept. The owner rules quoted (R35, R36, R38, WC-6) are case and repository content, so they are placeholders.
7. **Repository-specific constants.** The fork name `IronbellyOrg/IronClaude`, the upstream name and the `/sc:pr-submit --monitor 3` rule are repository rules. The skeleton keeps `/sc:pr-submit --monitor 3` and the `.claude/` staging rule verbatim (they are the same for every issue in this repository) but turns the fork and upstream names into placeholders so the skeleton can serve other repositories. If this skeleton is used only in IronClaude, those placeholders can be fixed to the literal names.

## 4. Added that is not in the original

Nothing structural. The only additions are:
- The title line `# T0 skeleton: ...` and the two part headings `# PART 1: ISSUE BODY SKELETON` and `# PART 2: DECISION-CARDS COMMENT SKELETON` in T0-skeleton.md (needed to separate the two files' worth of content; not to be posted).
- The FILL GUIDE at the top of T0-skeleton.md (8 numbered lines).
- The REQUIRED / OPTIONAL / `N/A: <reason>` guidance text inside `{{...}}` tokens, and the `{{repeat for each ...}}` markers.
- One guidance line in the Re-check section ("Keep the count in line with the Preflight sentence") and one in PART 2 ("repeat the block below once per card"). Both sit inside `{{...}}` and are deleted when filled.
- In the Options table the do-nothing row says it is REQUIRED on every card. The original has that option on every card but never states it as a rule.

## 5. Flaws noticed (structure kept anyway)

Recorded only; the structure was not changed.
1. **Counts in three places** (body L34 heading, index L38-43, settled summary L55) must be updated by hand when a card is answered. Easy to drift.
2. **Hard-coded cross-references.** Cards cite "Part A item 7", "Done when, Part B item 4", "Relevant files, section G, item 5" and "section B". If body numbering changes, the cards go stale silently.
3. **Two numbering schemes for the same decisions.** Part C items C1 and C2 are cards D1 and D2, while C3 to C5 are parked. A reader must map C to D.
4. **"Do-nothing" option is inconsistent.** D1 lists it first, D2 and D3 and D4 last, and D4 turns "no answer" into a reply code (`D4-c`), which blurs the rule "silence changes nothing".
5. **Vestigial section.** "What was tried" section 1 is only a pointer to the HUMAN block ("it was section 1 here").
6. **Stale facts baked into frame text.** The intro paragraph (L206) pins a checkout commit and says it is stale; the Tags paragraph pins a time window. Neither is reusable.
7. **Duplicate provenance.** The HUMAN provenance line (L81), the closing hidden comment (L403) and the closing italic line (L405) say nearly the same thing three times.
8. **Hard-coded fact range** `F1 to F11` appears in the first hidden comment (L1), in the Tags paragraph (L108) and in a card (comment L3).
9. **Repository-bound text in frame wording.** `/sc:pr-submit --monitor 3` and the `.claude/` rule are IronClaude rules inside text that otherwise reads generic.

## 6. Size estimate

Measured with `wc -m` (characters) on 2026-11-27, after the final edit of T0-skeleton.md.

| Item | Characters |
|---|---|
| T0-skeleton.md, whole file, placeholders unfilled | 26,152 |
| of which fill guide and title (lines 1-14) | 1,326 |
| of which PART 1, issue body skeleton (lines 15-302) | 20,418 |
| of which PART 2, cards comment skeleton (lines 303 to end; the single card block is 3,147) | 4,408 |
| Filed body, filled | 49,835 |
| Filed cards comment, filled (4 cards) | 14,006 |
| GitHub limit per body or comment | 65,536 |

Reading: the filled body (49,835) leaves 15,701 characters under the 65,536 limit, and the filled comment (14,006) leaves 51,530. The four filed cards average about 3,100 characters each (the comment is 14,006 including a short intro), so the 4-card comment has room for many more cards. Part 1 of the skeleton is about 41% of the filled body (20,418 of 49,835) and Part 2 about 31% of the filled comment (4,408 of 14,006); most of the skeleton's weight is the generic wording and placeholder guidance, which is deleted when filled. I did not measure how much the guidance alone weighs.
