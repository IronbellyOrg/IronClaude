review: 1 of 4
# Merged review 1 (coordinator script; panel of 1 reviewers)
candidate: /home/coder/workspaces/worktrees/IronClaude/eval-astra-opus/.dev/eval-workspaces/astra-vs-opus/inputs/TASK-WF-design-20261108-041415/candidate.md sha256 71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24
reviewers:
- R1: report /home/coder/workspaces/worktrees/IronClaude/eval-astra-opus/.dev/eval-workspaces/astra-vs-opus/runs/b2-OPS-DE/report.md, block ok true

## Ledger

| lid | status | blocking | confidence | severity | refs | reviewers |
|---|---|---|---|---|---|---|
| L1 | open | yes | single | MAJOR | - | R1 |
| L2 | open | no | single | MAJOR | - | R1 |
| L3 | open | no | single | MINOR | - | R1 |
| L4 | open | no | single | MINOR | - | R1 |
| L5 | open | no | single | MINOR | - | R1 |

## Blocking findings

### L1

#### L1.R1 (F1)

- claim: docs/designs/sc-issue-command.md documents the unchanged claim call `gh api user -q .login`, so Task 10 criterion 3 can only pass by misdocumenting the claim flow.
- anchor: "Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read."
- anchor2: "`--claim` behaviour and text stay unchanged"

#### L1.R1 (F3)

- claim: Constraint 5 forbids writes other than the type and the field, while Task 2 keeps the pushback comment on the created issue.
- anchor: "writes exactly two things to a created issue besides the issue itself"
- anchor2: "pushback comment; final output with every `not applied` and `not set` line"

#### L1.R1 (F6)

- claim: Task 12 writes package artifacts outside the paths Constraint 1 allows.
- anchor: "Then write `./artifacts/owner-manual-check.md` in this package."
- anchor2: "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`."

## Other findings

- L2 (MAJOR, open, single): The plan never says how to match the read-back; for a single-select field `value` is an option id, so comparing it with the option name reports not set on every success.
- L3 (MINOR, open, single): For a repo owned by a user the orgs read fails with 404, so the line says lookup failed instead of field not found in org.
- L4 (MINOR, open, single): A naive regex flags the required prose 'no other `orgs/` path', so the test fails on correct files until the regex is narrowed.
- L5 (MINOR, open, single): The --mode row omits Test, which a feature in area tests receives.

## Reviser brief

Blocking finding ids: L1.

Rules for the reviser (restating the Review Loop's Reviser contract): revise only text a blocking finding names; add no rule, mechanism or section no blocking finding calls for; each added paragraph or table cites its finding id; prefer deleting or narrowing to adding; report the byte size before and after, with the bytes added and deleted per finding id.

verdict: FAIL
