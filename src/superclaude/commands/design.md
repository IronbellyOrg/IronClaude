---
name: design
description: "Design system architecture, APIs, and component interfaces with comprehensive specifications"
category: utility
complexity: basic
mcp-servers: [codegraph]
personas: []
---

# /sc:design - System and Component Design

## Triggers

- Architecture planning and system design requests
- API specification and interface design needs
- Component design and technical specification requirements
- Database schema and data model design requests

## Usage

```
/sc:design [target] [--type architecture|api|component|database] [--format diagram|spec|code]
/sc:design [target] [--output <file>] [--unattended] [--report-dir <dir>]
```

`--output <file>` writes the design document to that file. An attended run without `--output` keeps the design in a new temporary folder and prints its path.

## Behavioral Flow

1. **Analyze**: Examine target requirements and existing system context (run the once-per-run readiness check and ground the design in the real code, see Code-graph grounding)
2. **Plan**: Define design approach and structure based on type and format
3. **Design**: Create comprehensive specifications with industry best practices
4. **Validate**: Ensure design meets requirements and maintainability standards (confirm names, signatures and consumers against the existing code, see Code-graph grounding)
5. **Document**: Generate clear design documentation with diagrams and specifications, with the line `Review: pending` next to the `Grounding:` line (a comment or caption line for `--format code` and `--format diagram`)
6. **Review**: Have separate reviewers check the document, fix the blocking findings and re-review, for every `--type` and `--format` (see Review phase)

Key behaviors:

- Requirements-driven design approach with scalability considerations
- Industry best practices integration for maintainable solutions
- Multi-format output (diagrams, specifications, code) based on needs
- Validation against existing system architecture and constraints

## Tool Coordination

- **Read**: Requirements analysis and existing system examination
- **Grep/Glob**: Pattern analysis and system structure investigation (the floor for every step)
- **codegraph** (`mcp__codegraph__codegraph_status`, `_search`, `_node`, `_callers`, `_callees`, `_impact`, `_files`): one readiness check, then symbol, caller and impact lookups above the Grep/Glob/Read floor when `index_state` is `fresh` (guide `~/.claude/CODEGRAPH.md`, read before the first codegraph call)
- **Write**: Design documentation and specification generation
- **Bash**: External design tool integration when needed, and `superclaude review` for the Review phase
- **Agent**: The fresh reviewers of the Review phase

## Code-graph grounding

Rules: read `~/.claude/CODEGRAPH.md` before the first codegraph call. Glob, Grep and Read stay the floor for every step; codegraph is a tier above that floor, never a replacement.

**Readiness check, once per run.** At the start of Analyze, run the readiness check of that guide (its section 2) exactly once: on the MCP path it first waits up to 60 s for a running `init` or `index` (guide step 3), and `checked_at` comes from one `date -u +%Y-%m-%dT%H:%M:%SZ` Bash run right after the single `codegraph_status` call. Record `index_state`, `checked_at`, `worktree_root` and the `projectPath` to pass on every codegraph call. No later step repeats the check: the run reads code and writes only the design document and the review files.

**Use codegraph only when `index_state` is `fresh`** and the lookup tools are listed. For any other state (`stale`, `not_initialized`, `foreign_index`, `absent`, `disabled`, `error`, or lookup tools not listed), continue every step on Glob, Grep and Read and record the matching token from the guide's section 3 (`graph:stale`, `graph:not_initialized`, `graph:foreign_index`, `graph:absent`, `graph:disabled`, `graph:unlisted`, `graph:parse_failed`) in the Grounding line below. The run never stops and never asks the user because of codegraph. A single lookup that fails or returns nothing falls back to the floor for that lookup in the same way, and the matching token (`graph:empty`, `graph:truncated` for a short caller list, or `graph:unresolved` for a row you could not confirm) goes in the Grounding line.

| Step | Design question | Codegraph tool (each call passes `projectPath`) |
|------|-----------------|--------------------------------------------------|
| Analyze | What structure already exists? | `codegraph_files {format:"grouped", maxDepth:2, path}` with `path` set to the target's directory when it is narrower than the repo |
| Analyze | Which existing interfaces, types and symbols should the design reuse? | `codegraph_search {query, kind?}`, `codegraph_node {symbol, includeCode:true}`, `codegraph_node {file, symbolsOnly:true}` for a file outline |
| Plan, Design | Who uses the component or API being designed or changed, and what does it use? | `codegraph_callers {symbol, limit:20}`, `codegraph_callees {symbol}` |
| Plan, Design | What does a change to an existing interface reach (blast radius)? | `codegraph_impact {symbol, depth:2}` before the design proposes the change |
| Validate | Do the names, layering and signatures in the design exist and match the current structure, and does no consumer break? | `codegraph_search`, `codegraph_node`, then `codegraph_callers` for the consumers, and `codegraph_impact` only if it was not already run for the same symbol in Plan or Design |

Rules for graph answers:

- A graph answer locates code; it is not a citation. Read the file range before the design quotes a `file:line`.
- An empty result never proves absence: no "no callers" or "nothing reuses this" conclusion comes from a graph result alone.
- Caller rows give the caller's definition line; confirm the call site (guide section 5) before citing it.
- Never call `codegraph_explore`, never use `codegraph_node` in file mode without `symbolsOnly:true`, and never run a mutating codegraph verb or `codegraph init`.

**Grounding line.** The design document carries one `Grounding:` line: `index_state: fresh` with the codegraph tools used, or the `graph:*` token that sent the run to the floor; with `--format code` or `--format diagram` it is the first comment line or a caption line of the output. Under `--unattended` the line stays in the design report and the worker contract gets no new field.

## Review phase

Separate reviewers check the design before the run completes. Read these two files in full before the first step of this phase:

- the **Review Loop** section of `~/.claude/commands/sc/spec-panel.md` (else `.claude/commands/sc/spec-panel.md`);
- `~/.claude/rules/prompts/document_review_loop_prompts.md`.

The phase follows that section, including its limit and its escalation, and the prompts of that file. This file states no limit and no grading rule of its own.

```
Document (writes "Review: pending") -> Review

Review:  prepare -> choose reviewers -> freeze copy -> review -> check reports -> merge
                        ^                                                          |
                        |                        REVISE                            |
                        +-- record revision <- re-check changed lines <- revise <--+
                                                  PASS -> delivery check -> passed
                                                  ESCALATE ---------------> escalated
         any step that cannot complete ------------------------------------> not run
         a nested reviewer returns blocked --------------------------------> blocked
```

### Design file and review folder

| Run | Design file | Review folder | Reviewer report folders |
|---|---|---|---|
| Unattended | `--output`, else `<report-dir>/design-report.md` | `<report-dir>/review-<UTC timestamp>/` | `<report-dir>/nested/spec-panel-<n>/` |
| Attended with `--output` | `--output` | a new `mktemp -d` folder | `<review folder>/nested/spec-panel-<n>/` |
| Attended without `--output` | `<review folder>/design.md` | a new `mktemp -d` folder | `<review folder>/nested/spec-panel-<n>/` |

The review folder is new on every run; create it before Document writes the design file. `<n>` counts reviewer runs, is never reused, and is the next number whose folder does not exist. An attended run prints the folder path and shows the design in chat.

The review folder holds, per round, `panel-<round>.json`, `candidate-<round>.md`, `merged-<round>.md` and `fixmap-<round>.md`, and one `ledger.json` for the run. At the start of each round, copy the design file to `candidate-<round>.md` (the frozen copy) and record its SHA-256. Reviewers read the frozen copy, which is never edited.

### Reviewers

Each reviewer is one fresh agent. The design session never reviews its own design. When no fresh reviewer can be started, the review ends as not run.

Each agent's prompt is the filled FIRST-REVIEW prompt (round 1) or the filled RE-REVIEW prompt (later rounds) of the prompts file, plus the brief additions below, and it invokes:

```
/sc:spec-panel @<review folder>/candidate-<round>.md --mode critique --target-release <release> --unattended --report-dir <nested folder>
```

A re-review adds `--re-review <review folder>/merged-<previous>.md --baseline <review folder>/candidate-<previous>.md`. The report is `<nested folder>/spec-panel-report.md`. `<release>` is the design's own `target_release` only when the whole value consists of ASCII letters, ASCII digits, `.`, `_` and `-` and starts with an ASCII letter or digit, else `unspecified` (never a trimmed or shortened form of the value); it is never written into the design, and the end message names it.

### Brief additions

- Every review: the repository root, the design target (the source of requirements), and the design's `Grounding:` line.
- After a revision: every code name, signature or `file:line` in the changed lines that could not be confirmed, with an answer required for each.
- Re-review only, these three sentences word for word:
  - "Write a blocking finding line, with its ledger id, for every prior blocker you mark open or regressed, quoting text that is in the current candidate (the nearest remaining text if the old quote is gone)."
  - "For every prior blocker you mark resolved whose quoted text is still in the candidate, write a non-blocking finding line with the same quote and the same refs as the ledger row, naming no other requirement id in the claim."
  - "Mark an id resolved only when every claim listed under it is fixed."

### Usable report

Check each nested run for a `blocked` result first: it ends the run as blocked. A report is usable only when all of these hold:

- its findings block is readable;
- its final `verdict:` line agrees with that block (`FAIL` if and only if a blocking finding line exists);
- it names the frozen copy's SHA-256;
- every blocking finding has an `anchor` quote found in the frozen copy, with runs of whitespace treated as one space;
- on a re-review, each prior blocker has a status, and each one marked open or regressed has a finding line.

A failed nested run, or one with no return contract, counts as unusable even when its report is readable. An unusable or missing report is run once more under the next `<n>`. The replaced attempt still counts as a report of the round: if it had a blocking finding and the rerun is clean, the run ends as not run and names that finding. A report that is still unusable but has readable findings goes to merge: it can add blockers and never counts toward a pass. The one exception is a report with a blocking finding whose quote cannot be found: it is not merged, the round ends as not run, and the cause names the usable reports and their blockers. The end message names every unusable report.

### Script calls

Choose the reviewers, with `<kind>` `first` in round 1 and `re-review` after it. Save the output as `panel-<round>.json`; the reviewer ids are `reviewers[].reviewer_id`.

```
superclaude review panel resolve --run-id <review folder name> --kind <kind> --claude-without-gateway
```

On a machine with no gateway the reviewers are Claude models. A Claude model in the list is started on its family's short name (`opus`, `sonnet`, `haiku` or `fable`).

Merge the round's reports, with one `--report` for each reviewer:

```
superclaude review merge --ledger <review folder>/ledger.json --doc <review folder>/candidate-<round>.md --round <round> --report <id>=<path> --resolution <review folder>/panel-<round>.json --out <review folder>/merged-<round>.md
```

Record a revision:

```
superclaude review ledger revise --ledger <review folder>/ledger.json --old <review folder>/candidate-<round>.md --new <design file> --fixmap <review folder>/fixmap-<round>.md
```

Pass no `--cap`. `--old` is the frozen copy that was reviewed; another file is refused. Copy the ledger before `ledger revise`: it saves the ledger before it prints `fixmap_ok`, so when `fixmap_ok` is false or `unknown` is not empty, restore the copy, correct the fix map and run it once more, else end as not run. When a listed reviewer model cannot be started, a fresh agent on an available model replaces it, `--resolution` is left out, and the end message names the models used.

Without the `superclaude` command: one reviewer, the same usable-report check, and that report's verdict decides within the limit of the Review Loop section. That report stands in for the merged report everywhere, including the `--re-review` argument and `blocked_question`, and its own finding ids replace ledger ids. No ledger is kept. The end message says so.

### Round decision

| State after the reports are in | Next |
|---|---|
| A nested reviewer returned `blocked` | stop: ending blocked |
| No usable report | stop: ending not run, naming the round and open blocker ids |
| Merge prints `REVISE` | revise, record the revision, next round |
| Merge prints `ESCALATE` | ending escalated |
| Merge prints `PASS` and no report of the round ends `verdict: FAIL` | delivery check, then ending passed |
| Merge prints `PASS` but a report ends `verdict: FAIL` | ending not run |
| A helper command fails for any other reason | ending not run |

In the two `PASS` rows, the last report each reviewer returned also ends `verdict: FAIL` if the Review Loop section treats it so.

### Revise

The design session applies the REVISE prompt itself to the design file (the prompt's `{{CANDIDATE}}` is the design file, not the frozen copy), to the blocking findings the merged report names and to nothing else, and saves the fix map as `fixmap-<round>.md`. Before `ledger revise` and before the next frozen copy, it re-checks every code name, signature and `file:line` in the changed lines, corrects mismatches inside those lines, and corrects the `Grounding:` line if it changed. What it cannot confirm goes into the next brief; references still unconfirmed at the end are listed in the end message. Every revision is re-reviewed.

### The `Review:` line

The line sits next to `Grounding:`: a normal line for `--format spec`, a comment or caption line for `--format code` and `--format diagram`. Document writes `Review: pending`. The line is written once more, at the end:

```
Review: <passed|escalated|not run (<cause>)>; reviews: <count>; open blocking: <ids|none>; follow-ups: <count>; folder: <path>
```

`<count>` is the number of merged rounds (reports, without the `superclaude` command). A nested `blocked` writes `not run (spec-panel: <question>)`.

Delivery check, before writing `passed`: copy the design file, restore the bytes of the `Review:` line that Document wrote to their pending form in the copy, and require the copy's SHA-256 to equal the SHA-256 of the last reviewed frozen copy. A mismatch ends as not run. Write `passed` only after this check. No other line may change after the last review. The design is shown in chat, and the worker contract written, only after the final `Review:` line.

### Endings

| Ending | Attended run |
|---|---|
| passed | reports the pass |
| escalated | lists the open findings; the person decides |
| not run | says the design has not passed review, and why |
| nested blocked | shows that question |

A run that did not pass ends its message with: do not start the next step. An attended run lists the follow-up candidates and asks at most one follow-up question: whether to open an issue for them. An unattended run only records them.

The end message names the release value, the models really used when they differ from the panel, every unusable report, every reference still unconfirmed, use of the fallback without the `superclaude` command, and the review folder path.

## Key Patterns

- **Architecture Design**: Requirements → system structure → scalability planning
- **API Design**: Interface specification → RESTful/GraphQL patterns → documentation
- **Component Design**: Functional requirements → interface design → implementation guidance
- **Database Design**: Data requirements → schema design → relationship modeling

## Examples

### System Architecture Design

```
/sc:design user-management-system --type architecture --format diagram
# Creates comprehensive system architecture with component relationships
# Includes scalability considerations and best practices
```

### API Specification Design

```
/sc:design payment-api --type api --format spec
# Generates detailed API specification with endpoints and data models
# Follows RESTful design principles and industry standards
```

### Component Interface Design

```
/sc:design notification-service --type component --format code
# Designs component interfaces with clear contracts and dependencies
# Provides implementation guidance and integration patterns
```

### Database Schema Design

```
/sc:design e-commerce-db --type database --format diagram
# Creates database schema with entity relationships and constraints
# Includes normalization and performance considerations
```

## Unattended mode

The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:design` resolves itself.

- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing here applies and no worker contract is written.
- **Report directory.** `--report-dir <dir>` only (`--output` is file-valued). Without it the run is refused before any work and the refusal is printed in chat only. A directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, or one that cannot be created or written, counts as no report directory known (refusal printed in chat only).
- **Contract.** `<report-dir>/return-contract.yaml` is written on every outcome. `report_path` is the design file in every ending: the `--output` file, or `<report-dir>/design-report.md` when `--output` is absent. Only a passed review is `succeeded`; escalated ends `blocked`, with `blocked_question` holding the open finding ids and the merged report path; a review that did not run ends `failed`, with `reason` holding the cause; a nested `blocked` ends `blocked`, with `blocked_question` holding the nested question prefixed `spec-panel:`. `artifacts` lists the nested contracts, the nested reports and the review folder files, and leaves out paths git ignores and paths outside the repository.
- **Gates.** The one gate is blocking findings open at the limit of the Review Loop, which resolves as `blocked` with `blocked_question`; there is no person-mode flag. Under `--unattended` consent is never given: the rule "without explicit design approval" is not answered by assuming approval, so the command changes no existing architecture, and it still generates no implementation code.
- **Nested invocations.** The Review phase calls `/sc:spec-panel` with `--unattended` and `--report-dir <report-dir>/nested/spec-panel-<n>/`; each nested contract is listed in `artifacts`, also when the call failed.
- **Outward actions.** It pushes, commits and stages nothing.

## Boundaries

**Will:**

- Create comprehensive design specifications with industry best practices
- Generate multiple format outputs (diagrams, specs, code) based on requirements
- Validate designs against maintainability and scalability standards
- Review the design with independent reviewers before reporting it done

**Will Not:**

- Generate actual implementation code (use /sc:implement for implementation)
- Modify existing system architecture without explicit design approval
- Create designs that violate established architectural constraints

**Output**: Architecture documents containing:

- System diagrams (component, sequence, data flow)
- API specifications
- Database schemas
- Interface definitions

**Next Step**: After design is approved, use `/sc:implement` to build the designed components.
