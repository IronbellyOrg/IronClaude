review: 1 of 4
# Merged review 1 (coordinator script; panel of 1 reviewers)
candidate: /home/coder/workspaces/worktrees/IronClaude/eval-astra-opus/.dev/eval-workspaces/astra-vs-opus/inputs/TASK-WF-design-20261108-041415/candidate.md sha256 71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24
reviewers:
- R1: report /home/coder/workspaces/worktrees/IronClaude/eval-astra-opus/.dev/eval-workspaces/astra-vs-opus/runs/b1-OPS-DE/report.md, block ok true

## Ledger

| lid | status | blocking | confidence | severity | refs | reviewers |
|---|---|---|---|---|---|---|
| L1 | open | yes | single | CRITICAL | - | R1 |
| L2 | open | yes | single | MAJOR | - | R1 |
| L3 | open | no | single | MAJOR | - | R1 |
| L4 | open | no | single | MAJOR | - | R1 |
| L5 | open | no | single | MINOR | - | R1 |

## Blocking findings

### L1

#### L1.R1 (F1)

- claim: docs/designs/sc-issue-command.md:157 keeps the claim-mode `gh api user -q .login`, which no task changes and the claim-text constraint protects, so this acceptance criterion cannot pass.
- anchor: "Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read."

### L2

#### L2.R1 (F2)

- claim: The Constraint allows only two writes, yet Task 2 and source 2.1 require the Wave 5 pushback comment as a third write, so following one stated text breaks the other.
- anchor: "It writes exactly two things to a created issue besides the issue itself: the issue type (through `gh issue create --type`) and the Complexity field value (through one POST)."
- anchor2: "type read-back; field POST and read-back; pushback comment; final output"

#### L2.R1 (N1)

- claim: Task 12 writes ./artifacts/ files in the plan package, which this allow-list does not name.
- anchor: "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`."

## Other findings

- L3 (MAJOR, open, single): How to compare the read-back is unstated; comparing the single-select option id with the option name would report 'not applied after create' on every successful write.
- L4 (MAJOR, open, single): Task 6 never adds 'never writes a field other than Complexity' to the command, which Task 3 adds to the skill, yet Task 6's third criterion requires the two lists to agree.
- L5 (MINOR, open, single): A naive regex would flag the required prose 'no other `orgs/` path' and cut `<owner of R>` at its space; the plan does not say that a bare orgs/ token is not a path.

## Reviser brief

Blocking finding ids: L1, L2.

Rules for the reviser (restating the Review Loop's Reviser contract): revise only text a blocking finding names; add no rule, mechanism or section no blocking finding calls for; each added paragraph or table cites its finding id; prefer deleting or narrowing to adding; report the byte size before and after, with the bytes added and deleted per finding id.

verdict: FAIL
