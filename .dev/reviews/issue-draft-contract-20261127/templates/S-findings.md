# S-findings: how the simple issue templates were derived from the complex ones

Date: 2026-11-27. Read-only study. Root: /home/coder/workspaces/worktrees/IronClaude/Coordinator. Sizes are `wc -c` bytes (all files are ASCII, so bytes equal characters).

## 1. Files read

In `src/superclaude/skills/sc-issue-protocol/`: `templates/issue-bug-simple.md`, `issue-bug-complex.md`, `issue-feature-simple.md`, `issue-feature-complex.md`, `description.md`, `issue-summary.md`, `claim-comment.md`; `refs/create.md`; `SKILL.md` (the template rows and Waves 3 to 5). In `src/superclaude/core/`: `ISSUE-BACKLOG.md`, `ISSUE-HANDOFF.md`. In `.github/ISSUE_TEMPLATE/`: `bug_report.yml`, `feature_request.yml`, `other.yml`, `config.yml`. Tests: `tests/cli/test_issue_body_templates.py`, `tests/skills/test_issue_protocol.py` (template parts only). The four simple and complex templates were also compared with `diff`.

## 2. The two pairs: what the complex template adds

`diff` of each simple file against its complex twin shows exactly three differences: line 1 (the word "simple" becomes "complex"), one contiguous block of 8 sections inserted in the middle, and the last line (the marker's `template=` value). Nothing else differs.

**Bug pair (`issue-bug-simple` 12 headings, `issue-bug-complex` 20 headings).** The complex template inserts 8 sections after `## Related Issues` and before `## Priority` (778 bytes):

| Added by complex | Kind | Why it is not in simple |
|---|---|---|
| Frequency | impact analysis | needs reproduction history; `Severity` already covers urgency |
| User Impact | impact analysis | analysis of consequences, no action |
| Business Impact | impact analysis | analysis of consequences, no action |
| Cascading Effects | impact analysis | needs a deep codebase pass |
| Logs and Stack Trace | duplicate | overlaps `Error Messages` (kept) |
| Attempted Solutions | history | not needed to start the fix |
| Proposed Solution | solution thinking | `Fix approach` (kept) holds the steps |
| For Development Team (Root Cause Analysis) | deep analysis | needs the deep `/sc:analyze` pass; `Codebase Context` (kept) holds the path:line evidence |

**Feature pair (`issue-feature-simple` 11 headings, `issue-feature-complex` 19 headings).** The complex template inserts 8 sections after `## Related Issues/PRs` and before `## Priority` (973 bytes):

| Added by complex | Kind | Why it is not in simple |
|---|---|---|
| Success Metrics | measurement after release | `Acceptance Criteria` (kept) is the test of done |
| Architecture Impact | impact analysis | needs a deep codebase pass |
| Dependencies | planning | `Fix approach` steps carry the order |
| Documentation Needs | planning | a step in `Fix approach` when needed |
| Alternatives Considered | justification | explains a choice; no action |
| Impact Analysis (Blast Radius, Integration Impact) | impact analysis | analysis, no action |
| Risks & Mitigation | analysis | analysis, no action |
| Effort Estimate (hours) and Complexity | estimate | Complexity is set as a GitHub issue field from the depth (`refs/create.md`: quick = Simple, standard = Medium, deep = Complex), so the body need not repeat it |

The "why" column is my reading of the pattern; no file states these reasons one by one. What is stated is the depth rule (`refs/create.md` Wave 3: `quick` and `standard` use simple, `deep` uses complex) and the "Not known yet" rule.

Where in the file: both blocks sit between the intake core (what, where, how it fails or what it is for) and the plan block (`Priority`, `Fix approach`, `Test plan`).

## 3. What the simple template keeps, and what stays byte-identical

**Kept as the intake core.**
- Bug: Bug Summary, Environment (OS, version), Current Behavior, Expected Behavior, Steps to Reproduce, Impact Assessment (Severity, Blast Radius), Error Messages, Codebase Context, Related Issues.
- Feature: Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected, Related Issues/PRs.

**Kept as the plan block (the actionable part), byte-identical in all four files (846 bytes).** `## Priority` (exactly one of Urgent, High, Medium, Low plus a one-line reason that names the trigger in the Priority rule set of `refs/create.md`), `## Fix approach` (repo and base branch, commands in order, steps with files), `## Test plan` (tests to add, regression gate, how a reviewer verifies). These three are required at every depth and may never say "Not known yet" (`refs/create.md`, "Required plan sections"; issue 651). They are always the last three headings.

**Identical in all four files, so a tool or a person treats every tier the same way.**
- The one-line HTML header comment (456 to 461 bytes): "Copy to `<D>/issue-body.md` and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan ...". Only the word "simple" or "complex" differs.
- The placeholder style: angle brackets, one line, saying what goes there and ending with the empty form, for example `<What should happen instead. Write "Not known yet" when nothing is known.>`. Short lists use `Label: <...>` bullets; sequences use two example rows (`Step 1`, `Step 2`); criteria use one example checkbox.
- The "Not known yet" rule for every section outside the plan block.
- The closing marker: `<!-- sc:issue:create template=<stem> -->` as the last non-empty line (51 to 56 bytes). Only the stem changes.
- The headings are plain `## ` lines. There is no emoji, no table, no diagram, no collapsed block and no alert in any of the four.

**Asymmetries noticed (not errors).**
- `Proposed Solution` is dropped from bug-simple (the plan block's `Fix approach` covers the how) but kept in feature-simple (it describes how the feature behaves, which `Fix approach` does not).
- bug-simple keeps a two-bullet `Impact Assessment (Severity, Blast Radius)` as a compact stand-in for the four dropped impact sections, because the Priority rule set needs a severity trigger. feature-simple has no such stand-in.

## 4. The rule that decided what was dropped

Stated in `refs/create.md` ("Required plan sections"): the plan block is the last block of every template "so an issue arrives with its plan already written and whoever picks it up only executes". Wave 4 of the same file ties each depth to a worker and a codebase pass: `quick` uses `issue-worker-t3` with `/sc:analyze --depth quick`, `standard` uses `issue-worker-t2` with `/sc:analyze`, `deep` uses `issue-worker-t1` with `/sc:analyze --depth deep`.

The rule that fits every dropped section: **keep what the person who picks the issue up acts on (what, where, how it fails, how to fix, how to test, how urgent); drop what explains or measures the work (impact, business effect, risks, alternatives, estimates, root-cause analysis) and what only a deep pass can fill.** Three corollaries are visible in the diff:
1. Actionable sections stay at every depth, and are forbidden to be "Not known yet".
2. A section is dropped when another kept section already carries its job (Logs and Stack Trace by Error Messages; Proposed Solution by Fix approach in the bug template; Success Metrics by Acceptance Criteria; Effort and Complexity by the GitHub Complexity field).
3. The cut is one block, not a thinning of every section, so the kept sections need no rewording.

## 5. Size ratios

Bytes by part (measured with `sed`, `awk` and `wc -c` on 2026-11-27). Fixed cost = header comment + plan block + closing marker.

| File | Bytes | `##` headings | Header | Plan block | Marker | Variable part (everything else) |
|---|---|---|---|---|---|---|
| issue-bug-complex | 3,180 | 20 | 457 | 846 | 52 | 1,825 |
| issue-bug-simple | 2,402 | 12 | 456 | 846 | 51 | 1,049 |
| issue-feature-complex | 3,183 | 19 | 461 | 846 | 56 | 1,820 |
| issue-feature-simple | 2,210 | 11 | 460 | 846 | 55 | 849 |
| ISSUE-BACKLOG.md | 273 | 4 | 0 | 0 | 0 | 273 |
| ISSUE-HANDOFF.md | 256 | 4 | 0 | 0 | 0 | 256 |

| Ratio | Bug | Feature |
|---|---|---|
| simple bytes / complex bytes | 0.755 | 0.694 |
| simple headings / complex headings | 0.60 (12/20) | 0.58 (11/19) |
| variable part kept (simple / complex) | 0.575 | 0.466 |
| fixed cost as share of the simple file | 56% | 62% |
| minimal BACKLOG bytes / simple bytes | 0.114 | 0.124 |
| minimal BACKLOG bytes / complex bytes | 0.086 | 0.086 |

Reading: one tier step (complex to simple) keeps about half of the variable part (0.47 to 0.58) but only about 0.7 to 0.75 of the file, because 1,353 to 1,361 bytes (the header, the plan block and the marker) are paid at every tier. The minimal templates are a second, different step: roughly one ninth of a simple template (0.11 to 0.12), reached by deleting all fixed cost, not by thinning content.

Other documents for style: `description.md` is 133 bytes (a title and one placeholder); `issue-summary.md` 1,022 and `claim-comment.md` 813 bytes use a `- Label: <value>` list for metadata, a two-column table for the cheat sheet, and (claim-comment) the same closing marker idea (`<!-- sc:issue:claim -->`).

## 6. Minimal four-heading templates versus the GitHub forms

| Question | Skill templates (simple, complex) | Minimal four-heading files (`ISSUE-BACKLOG.md`, `ISSUE-HANDOFF.md`) | GitHub forms (`.github/ISSUE_TEMPLATE/*.yml`) |
|---|---|---|---|
| Who fills it | A drafting worker agent, from the user's one-line description plus a codebase pass | The agent or person who hands work over or parks it, by copying the file to a temporary file (rule 10 of the distributed `CLAUDE.md`: "fill every section in the copy", then `gh issue create --body-file`) | A human reporter in the GitHub web form |
| What it asks | Facts about the problem, then a ready plan (Priority, Fix approach, Test plan) | The state of the work: what was tried, files and links, done when, and a pick-up note (backlog) or who it is for (handoff) | A problem report: bug form asks OS, version, free-text Details; feature form asks problem, proposal, alternatives, plus three optional skill, command and agent questions |
| Guidance volume | One 456-byte header comment with the fill rules; each placeholder says what goes there and its empty form | None in the file: one short hint per heading (`<what has been tried so far, and what happened>`); the rule lives outside, in `CLAUDE.md` rule 10 | Form description and placeholder per field; the placeholder is an example, not a rule |
| Required fields | Everything must be present; unknown intake is written "Not known yet"; plan block may never be "Not known yet" | All four headings must be filled; no unknown rule in the file | Few: bug needs OS and Details (version optional); feature needs Problem and Proposed solution; other needs Details. Description text may say "leave blank only for other requests" but the field is still `required: false` |
| Escape hatch | "Not known yet", plus an assumption stated in the plan block | None needed: the headings are narrative | "solution unknown" is a valid answer; blank issues are switched off (`config.yml`) so a form is always used |
| Machine contract | Pinned headings and order, closing marker, plan sections last (tests) | Pinned: exactly four headings, no blank line after a heading (tests) | Sets issue type and label (`type: Bug`, `labels: bug`) |
| Size | 2,210 to 3,183 bytes | 256 and 273 bytes | 372 (other), 1,319 (bug), 2,466 (feature) |

Philosophy in one line each. **Skill templates:** completeness for an agent that will execute, with explicit handling of the unknown. **Minimal files:** a state-transfer note, so the structure is as small as the idea and the rules live in the instruction that tells the agent to use it. **GitHub forms:** the lowest possible friction for an outside human, with the fewest required fields and examples instead of rules.

## 7. What the tests pin

**`tests/cli/test_issue_body_templates.py` (the two minimal files).**
- Both files are shipped as core files and the installed copy is byte-identical to the source.
- The lines that start with `#` are exactly `## What was tried`, `## Relevant files and links`, `## Done when`, then `## Who it is for` (handoff) or `## Pick-up note` (backlog), in that order. The line directly under each heading is not blank and does not start with `#`.
- The lower-cased text contains neither "execution key" nor "clickup".
- `src/superclaude/core/CLAUDE.md` has exactly one line that contains `gh issue create`; it is rule 10 and names both files by path and purpose.

**`tests/skills/test_issue_protocol.py` (the four skill templates).**
- The `## ` headings equal the pinned list for each stem, in order.
- The last non-empty line is exactly `<!-- sc:issue:create template=<stem> -->`.
- `## Priority`, `## Fix approach`, `## Test plan` each appear once, with a non-empty body that does not say "Not known yet", and are the last three headings.
- No template text contains "clickup".
- Every `templates/*.md` file must be named in `SKILL.md`, and every named path must exist. Orca command lines in templates are scanned for forbidden flags.

## 8. Size targets chosen for T1 and T2

T0 measures 26,152 characters (`wc -m`): fill guide 1,326, PART 1 body 20,418, PART 2 cards comment 4,408.

| Template | Target | Allowed band | Share of T0 | Multiple of a simple template (2,210 to 2,402) |
|---|---|---|---|---|
| T1 Standard | 4,000 | 3,400 to 4,600 (plus or minus 15%) | 15% | about 1.7 |
| T2 Lite | 1,000 | 800 to 1,200 (plus or minus 20%) | 3.8% | about 0.43 (about 3.7 times the 273-byte minimal file) |

How the targets follow from the measured ratios.
- **T1.** The measured one-tier step keeps 0.47 to 0.58 of the variable part and about 0.70 to 0.76 of the file (section 5). Two such steps on PART 1 would give about 5,500. That is too large for "the style and brevity of the existing simple templates", so the second step cuts deeper (keep about 0.4), because T1 needs no cards comment, no fill guide and no glossary. 4,000 is about 1.25 times a complex template and 1.7 times a simple one, which fits a template that carries decision rows, a fact list and a forbidden list that the complex ones do not.
- **T2.** The minimal files are 0.11 to 0.12 of a simple template (section 5). The geometric mean of 273 and about 2,300 is about 790. Adding the three extras that carry the biggest benefit (one TL;DR line, a decisions table with pick and reply code, Done-when checkboxes) gives about 1,000.
- Each draft is measured with `wc -m` and the miss is stated in S-mapping.md.

## 9. SIMPLIFICATION RULES

Each rule says how to do it; the evidence in brackets is where this repo already does it. A person can apply them in order to any large template.

1. **Cut one block, not every section.** Pick the sections to remove, remove them as one contiguous block, and leave every kept section word for word as it was. [The simple and complex files differ by one inserted block plus two identity lines.]
2. **Keep what the next person acts on; drop what explains or measures.** For each section ask "does someone do something because of this?" What, where, how it fails, how to fix, how to test, how urgent, and when it is done stay. Impact, business effect, risks, alternatives, estimates, metrics and root-cause essays go. [Complex-only sections are all of the second kind.]
3. **Drop a section when another kept section or a tool already does its job.** Merge duplicates (Logs into Error Messages), and drop fields a system records elsewhere (Complexity is a GitHub field set from the depth). [Bug template drops Proposed Solution because Fix approach covers it.]
4. **Drop what the assigned filler cannot fill without extra research.** A tier must be fillable by the agent that will fill it, at the depth it will work. [Root Cause Analysis and Architecture Impact exist only in the deep template.]
5. **Keep a one or two line stand-in for a dropped family only when a kept rule depends on it.** [bug-simple keeps Severity and Blast Radius because the Priority rule needs a trigger.]
6. **Hold the format rules identical across tiers.** Same header comment with the fill rules, same angle-bracket placeholder style, same heading style, same closing marker with `template=<name>`. Change only the tier word and the marker stem. [All four skill templates.]
7. **Hold the unknown rule and its exceptions identical.** Unknown intake is written as a fixed phrase ("Not known yet", or `N/A: <reason>` in T0), and the action parts (plan, done) may never use it. Never invent a fact to fill a hole.
8. **A placeholder is one line: what goes here, then its empty form.** Move reasons, background and examples out of the body: into the single header comment, or into a rule set defined once elsewhere that the template points to. [Priority rule set lives only in `refs/create.md`; the templates point to it.]
9. **Show a repeated shape once or twice, not as a full table.** One or two example rows, bullets or checkboxes (`Step 1`, `Step 2`, one `- [ ]`) with an instruction to repeat.
10. **Strip decoration first.** Emoji, diagrams, alerts, collapsed blocks, glossaries and banners go before any content does. Plain `## ` headings, lists and short tables stay. [No decoration in any of the four skill templates or the two minimal files.]
11. **Keep an element only if a person or a tool consumes it.** A heading a test pins, a marker a script reads, a tag a reader relies on stay. IDs and cross-references nobody cites, and repeated provenance lines, go. [Every kept heading and marker is pinned by a test.]
12. **List what tests and installers pin before cutting.** Headings and their order, closing markers, forbidden words, "next line not blank", files that must be named in an index. Either the cut template satisfies them, or the change lists each test edit it needs.
13. **Size each tier from measured ratios, then measure the draft.** One tier step keeps about half of the variable part but only 0.7 to 0.76 of the file, because the header, the plan block and the marker are paid at every tier. A tier meant for a different filler (the minimal files) deletes the fixed cost too and lands at about one ninth of a simple template. State the target before drafting and check it with `wc`.
14. **Move a rule out of the template when the instruction that calls the template can hold it.** [The minimal files carry no header comment because `CLAUDE.md` rule 10 says "fill every section in the copy".] A smaller tier should be chosen by one variable (depth, or purpose: handed over versus parked), never by hand-editing.
