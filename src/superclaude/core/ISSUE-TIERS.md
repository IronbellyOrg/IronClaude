# Issue template tiers

Read this before you file a handoff or backlog issue with a template (rule 10 of `~/.claude/CLAUDE.md`). It tells you which template to copy. The tier follows how complex and how wide the work is. It never follows how many decisions the issue holds: ten very simple decisions need no template, and one very complex decision needs the Full template.

## How to score

Score each decision of the issue on its own with the seven factors below, 0 to 3 each. If the text does not say, take the higher of the two nearest anchors and note the gap.

| Factor | What it measures | 0 | 3 |
|---|---|---|---|
| Size | Hours of active work, summed per piece | up to 1 hour | over 16 hours |
| Breadth | Areas of the repository the work edits, adds, moves or deletes files in; for a decision or a question, the areas whose files must be read or compared to reach the decision or the answer (tests, `.dev/` and root files never count) | no area | four or more areas |
| Unknowns | Share of causes, answers or methods not yet verified | everything verified | over three quarters unverified, or nobody knows how to find out |
| Consequence | Harm if the work is wrong, and how hard it is to undo | a revert undoes it and touches nobody else | loses data, opens a security hole, spends real money or cannot be undone (1: rework for the doer or a reviewer; 2: reaches other people, is hard to undo, or is a small outward action or spend) |
| Coupling | Links to other work: blocked-by links, overlapping issues and pull requests | stands alone | four or more links, blocked by unfinished work, or a fixed order with other work (1: one linked issue or pull request, no shared files; 2: two or three links, or a file shared with an open pull request) |
| Authority | Who must decide beyond the normal review | the doer decides | the owner and another person or outside party must agree, or the decision changes a rule that binds others (1: one named person outside the review; 2: the owner chooses or approves) |
| Options | Credible alternatives and how close they are | one credible way | four or more ways, or close ways that cannot be compared without a trial (1: two ways, one clearly better; 2: two or three close ways) |

Size anchors: 1 is over 1 and up to 4 hours; 2 is over 4 and up to 16 hours. Breadth: 1 is one area; 2 is two or three. Unknowns: 1 is under a quarter unverified; 2 is a quarter to three quarters. An area is the first folder of a path (for example `docs` or `scripts`); where one folder holds separate parts side by side (one folder per skill, module or package), each part is its own area; two files in one area count once.

## The tier

The tier of the issue is the highest tier any one of its decisions reaches. The number of decisions never raises it. Read the rows from the top; the first row whose condition holds wins, and Full takes everything the rows above it leave.

| Tier | Scores of the highest-scoring decision | What it means | Template to copy |
|---|---|---|---|
| None | Sum 3 or less, and Consequence 0, and Authority 1 or less | A sentence in the issue is enough | none |
| Lite | Sum 6 or less, and Consequence 1 or less, and Authority 1 or less | One short block: the question, the pick, the reason | `~/.claude/ISSUE-HANDOFF.md` for work handed to another person or agent, `~/.claude/ISSUE-BACKLOG.md` for parked work |
| Standard | Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more) | A table row per decision with the pick and the reason | `~/.claude/ISSUE-STANDARD.md` |
| Full | Any other scores: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more | Each decision gets its own card with options, evidence and a risk line | `~/.claude/ISSUE-FULL.md` |

The cutoffs are provisional: they were fitted on 24 labelled issues and Lite is rarely reached from the text alone. Treat a computed tier as a first estimate, and go one tier up when you are unsure.

## How to use the template

Copy the file to a temporary file, fill every section in the copy, and run `gh issue create --title "<title>" --body-file <the copy> --repo <owner/repo>`. Never edit the installed template. For the Full tier the file holds two parts: put Part 1 (the issue body) in the copy you pass to `gh issue create`, put Part 2 (the decision-cards comment) in a second copy, and post that second copy as the first comment on the new issue with `gh issue comment <number> --body-file <the cards copy> --repo <owner/repo>`. Nothing is posted, pushed or merged without the owner's typed go in chat.

## Shared layout of issue bodies

Every issue body starts with `## Priority`, written as `<Level>: <reason>`, and has one `## Acceptance Criteria` section.

The Priority field of the issue is the source of an issue's priority. The line in the body is a copy of it, and nothing reads priority from the body alone.

After the criteria only the closing headings of the route follow: `## Fix approach` and `## Test plan` for the create templates (installed at `~/.claude/skills/sc-issue-protocol/templates/issue-<type>-<size>.md`), `## Who it is for` for the Lite handoff template, and `## Pick-up note` for the Lite backlog, Standard and Full templates. Sections that belong to one route may sit between Priority and the closing headings.

Issues filed earlier with `## Done when` or a bold `**Priority.**` line stay valid, because the reader that extracts the criteria accepts both.
