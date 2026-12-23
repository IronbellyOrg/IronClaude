Status: incomplete

# Intake for a new IronClaude skill

## In plain words

Background: <!-- fill -->
What each answer does: <!-- fill -->
Risks: <!-- fill -->

## What it does

<!-- fill -->
<!-- Capture the original need before looking for a starter fit. What must a person be able to do? What result do they need, where and why? Include constraints and examples even when no starter has a place for them (intake question 1). -->

## When to use it, and when not

<!-- fill -->
<!-- When it is used, and the nearby requests it is not for (intake question 2). -->

## Starting point and sources

<!-- fill -->
<!-- The path (idea, or repeated work) and every source read: the visible turns of this chat and each file named with --from or in an intake answer, by path. With a single example, write "one example only" here as a risk. -->

## Existing tools

<!-- fill -->

| Tool | File | What it covers |
|---|---|---|

<!-- From the routing table (without the creator's own row), the description line of every command, and at most three candidate files read in full. Brainstorm weighs them; the intake questions do not ask the person to choose. -->

## Proposed name and shape

<!-- fill -->

| Form | Value |
|---|---|
| Command | `/sc:<x>` |
| Command file | `src/superclaude/commands/<x>.md` |
| Skill folder | `src/superclaude/skills/sc-<x>-protocol/` |
| Skill name and Activation target | `sc:<x>-protocol` |
| Code word | `E-<X>-<NAME>` stops, `W-<X>-<NAME>` warnings |
| Name check | passed, or the reason it failed |

| Signal | Command only | Pair | This skill |
|---|---|---|---|
| State across turns, resume | none | a ledger or proof files | |
| Structure | one pass | waves, refs read per wave | |
| Mechanical steps | none | a script where useful | |
| Nested commands | none | named calls with flags and a failure rule | |
| Size | fits a clear command | needs separate instructions or supporting files | |

Shape: pair, or not a pair (the run then stops with the ordinary planning line).

## Steps

<!-- fill -->

| # | Step | Tools or commands | Source | Class | Kind |
|---|---|---|---|---|---|

<!-- Source: a conversation turn or file:line. Class: observed step, reusable rule, one-off value, rejected attempt or uncertainty. Kind: mechanical (the same every time, a scripts/ candidate) or judged (needs reading or deciding). -->

## Inputs

<!-- fill -->
<!-- Each input and its format; what changed between runs (a flag) and what stayed the same (a fixed step). -->

## Outputs

<!-- fill -->
<!-- Each file or result the skill produces, by path, and who reads it. -->

## Writes outward?

<!-- fill -->

| Kind | What | Where |
|---|---|---|

<!-- Repository files it changes, GitHub writes, other repositories or services. Write "none" when it writes nothing outward. -->

## Corrections and failure cases

<!-- fill -->
<!-- Each correction the person made and each failure seen, with its source; the spec words them as regression cases. -->

## Person decisions

<!-- fill -->
<!-- Each point where the new skill needs the person's answer, and the question it asks; that message ends with one line that starts DECISION NEEDED:. Write "none" when it needs no answer. -->

## Checks at the end

<!-- fill -->
<!-- What the person checked at the end of a good run. Brainstorm: derive requirements from these outcomes, inputs and failures independently of the starter files. In the merged requirements identify reusable work, gaps, justified departures and necessary additions, with reasons and examples of how to check them. -->

## Test requests

<!-- fill -->

| A request a person would type | What a good result looks like |
|---|---|

<!-- Two or three realistic requests (intake question 5). -->

## Open questions and assumptions

<!-- fill -->

| Question | Asked in the intake batch | Answered | Answer, or the assumption brainstorm tests |
|---|---|---|---|

## Complexity

<!-- fill -->

Each signal is read from the sections named and scored 0, 1 or 2. A signal whose sections give only a range takes the score of the top of the range; a signal they leave unknown scores 1. Either way the Gap column says what was missing.

| Signal | Read from | 0 | 1 | 2 | Value | Score | Gap |
|---|---|---|---|---|---|---|---|
| Steps or waves | Steps (numbered) | 1 to 3 | 4 to 6 | 7 or more | | | |
| Mechanical steps that need a script | Steps (marked mechanical, named as a scripts/ candidate) | none | 1 or 2 | 3 or more | | | |
| Nested calls to other `/sc:` commands | Steps, Writes outward? | none | 1 | 2 or more | | | |
| Outward actions (push, pull request, GitHub post, another repository or service) | Writes outward? | none | one kind | two or more kinds | | | |
| State across turns (resume files, a ledger, a pause for the person) | Steps, Person decisions | none | one of these | two or more | | | |
| Files expected in the new skill (command, `SKILL.md`, refs, templates, scripts, tests) | Proposed name and shape, Steps | up to 5 | 6 to 12 | 13 or more | | | |
| Product areas its runs change or read, by the area rule | Inputs, Outputs, Writes outward? | 0 or 1 | 2 or 3 | 4 or more | | | |

Rule: add the seven scores (0 to 14). Simple: 0 to 4. Medium: 5 to 9. Complex: 10 to 14. Any outward action makes a Simple rating Medium.

| Rating | Brainstorm | Workflow |
|---|---|---|
| Simple | `--depth quick` | `--depth quick` |
| Medium | `--depth standard` | `--depth standard` |
| Complex | `--depth deep` | `--depth deep` |

Sum:
Rating:
Brainstorm depth:
Workflow depth:

The rating is made once, at the end of intake; a rerun reads these lines and never rates again.

## Starter template

> Starter, not a ceiling. Capture the need first. Read the four starters below for proven patterns, then independently identify gaps, reuse and justified departures. Brainstorm proposes; design decides. Mandatory repository rules and owner instructions still apply. Record Kept, Changed, Dropped and Added with reasons. For each accepted addition link the original need, stable requirement reference, component or output, expected behaviour and functional check. Carry it through planning, review, implementation and verification. If nothing is missing, explain why; do not invent an addition.

- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/command.md`
- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/skill-body.md`
- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/ref.md`
- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py`

The text rules every file of the new skill obeys are listed once, in `src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md`.

<!-- Stub first: copy this file, then fill one section at a time. The Starter template section is written in full: keep it word for word. Change the first line to "Status: complete" only after every other section is filled, the intake questions are answered or recorded as open, and the Complexity lines hold the sum, the rating and both depths. -->
