---
name: sc:implement-protocol
description: "Middleweight spec executor; spec/PRD/tasklist, informal notes, or inline prompt; per-task spec-compliance QA; one-file ledger"
allowed-tools: Read, Grep, Glob, Edit, Write, Bash, Task, Skill, mcp__codegraph__codegraph_status, mcp__codegraph__codegraph_search, mcp__codegraph__codegraph_node, mcp__codegraph__codegraph_callers, mcp__codegraph__codegraph_callees, mcp__codegraph__codegraph_impact
---

<!-- Extended metadata (for documentation, not parsed):
mcp-servers: [codegraph]
-->

# /sc:implement protocol

Middleweight executor. Source is a spec/PRD/tasklist path, an informal notes file, or an inline prompt. Walk enumerable tasks (informal/prompt → one task). After each task, spec-compliance QA against **that task's** AC + parent spec + instructions. Lint/tests are extras, never the verdict. One markdown ledger.

Codegraph usage rules (readiness check, closed `graph:*` token list, call-site procedure) are in `~/.claude/CODEGRAPH.md`; read it once per run.

Load `refs/qa.md` for Q3–Q5. Load `refs/ledger.md` for ledger I/O and resume. Load `refs/evidence.md` for Q1b, Q6 and Q6b. Also load `refs/retry.md` when A2 (the Q5 fix pass) still fails review, or when resume finds a `retry` or `halt` record in the ledger. Do not load reflect-protocol. Do not invoke `/sc:task` or `sc:task-protocol`.
Also load `refs/commit-step.md` when `--commit-tasks` is present or a `commits.md` exists in the ledger directory (legacy `<run-dir>/`, managed `<pkg-dir>/artifacts/`); otherwise never.

**Unattended runs.** If the invocation carries `--unattended`, also load `refs/unattended.md`: it replaces the clauses it names for that run only. Every other run never loads it.

**Managed packages.** If Wave 0 step 3 finds a `workflow-plan/1.2` plan (a workflow-owned `TASK-WF-*` package), also load `refs/managed-workspace.md`: it replaces the ledger location, resume dispatch, whole-list review and completion rules for that run only. Every other source runs the legacy rules below, unchanged.

**Staging `.dev/tasks/` (every run).** Before a run stages `.dev/tasks/` (after its own writes or in a plan's staging step), starts a review, hands off, commits or reports done, follow "Stage evidence last, then check it" in `refs/managed-workspace.md`; a legacy run applies only that bullet.

## Required input (STOP if missing)

A source: one file path (aliases `--spec`, `--prd`, `--tasklist`) **or** leftover `$ARGUMENTS` as an inline prompt. At most one file. Empty invocation (no path, no prompt) → `E-NO-SOURCE`.

```
Usage: /sc:implement <path-to-spec|prd|tasklist|notes> | /sc:implement <prompt>
STOP: need a source (file or prompt). Will not invent scope beyond that source.
```

## STOP table

| Code | Trigger | Product writes? | Ledger? |
|------|---------|-----------------|---------|
| `E-NO-SOURCE` | Empty invocation; two file paths; path under `.claude/skills\|agents\|commands` | No | No |
| `E-SOURCE-MISSING` | Path given but not found, or path is a directory | No | No |
| `E-NO-TASKS` | File exists but is empty/whitespace only | No | No |
| `E-NO-AC` | Ti has no AC after QUALIFY (including whole-body fallback) | No writes for Ti | Header/prior tasks may exist; no start line for Ti |
| `E-LEGACY` | Pitch invocation and/or removed flags `--type` / `--framework` / `--safe` / `--with-tests` | No | No |
| `E-HALT-QA` | A terminal `halt` record (any reason in `refs/retry.md`); no eligible Ruling | No T{i+1} | Non-compliant verdict line and `halt` record written |
| `E-RESUME-NEEDED` | Something outside the step failed (reviewer, ref write, incomplete revert, adviser agent missing; reasons in `refs/retry.md`); re-run the same command | No T{i+1} | Nothing written |
| `E-NO-RULING` | Continue after non-compliant without valid recorded user acceptance (a clear confirmation by chat message in the current conversation, by dashboard response or by a coordinator's specific relay is sufficient; `refs/qa.md` Halt table); `--force` | No T{i+1} | Unchanged except existing blocked line |
| `E-LEDGER-CORRUPT` | Last ledger line truncated/unparseable | No further | Unchanged |
| `E-LEDGER-PATH` | `--ledger` not under `.dev/implement/` (managed: any `--ledger` other than the sibling `progress.md`) | No | No |
| `E-MANAGED-INVALID` | `workflow-plan/1.2` plan fails managed detection (copied, cross-checkout, slug/contract mismatch, failed contract) | No | No |
| `E-MANAGED-CONFLICT` | managed package exists in both `to-do/` and `done/` | No | No |
| `E-MANAGED-REVIEW-FAIL` | managed contract carries `review_verdict: FAIL`; prints its `open_blockers` ids | No | No |
| `E-PLAN-CHANGED` | managed plan/source hash differs from the pin after the first `T<id>: start` | No | Unchanged |
| `E-ARCHIVE-MARKER` | managed `.archiving` marker exists | No | Unchanged |
| `E-ARCHIVE-BLOCKED` | managed FINAL/archive cannot complete (`issues`, `--skip-final-review`, helper refusal) | No | FINAL line only if a review ran |
| `E-COMMIT-PRECONDITION` | Wave 0 step 5b check failed (`reason=<token>`, `--commit-tasks` only) | No | No |
| `E-COMMIT-REFUSED` | a boundary refused, is unsettled or invalid (`reason=<token>`, `refs/commit-step.md`) | No next task | Unchanged; `commits.md` gets only the refused, uncertain or run line |
| `E-PLAN-NOT-REVIEWED` | `--unattended` plan-review gate refused (`reason=<token>`, `refs/unattended.md`) | No | No; contract only |

No other `E-*` codes besides the rows above, `E-RESUME-NEEDED` being the only one the retry ladder and the commit step's transient stops add (`E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` apply only with the flag or a `commits.md`; the managed rows apply only to managed plans; `E-PLAN-NOT-REVIEWED` applies only with `--unattended`; helper `E-ARCHIVE-*` codes pass through verbatim). Unreadable/binary with no text → `E-NO-TASKS`. Directory → `E-SOURCE-MISSING`. Informal prose is a valid 1-task source, not `E-NO-TASKS`.

E-LEGACY copy: `Removed flags: --type/--framework/--safe/--with-tests. Pass a spec path.`

## Wave 0 — parse and intake

1. Tokenize `$ARGUMENTS` (whitespace). Known options: `--spec`, `--prd`, `--tasklist`, `--resume`, `--ledger`, `--skip-final-review`, `--commit-tasks` (a standalone option-prefix token of a message the person typed that starts with `/sc:implement`; grant and revocation: `refs/commit-step.md`), `--unattended` (`refs/unattended.md`) and, valid only with `--unattended`, `--report-dir`, `--plan-review`, `--plan-only`, `--waive-plan-review`. Banned option tokens: `--type`, `--framework`, `--safe`, `--with-tests` (exact token or `--type=` / `--framework=` prefix). `--force` as an option token → STOP `E-NO-RULING`. Without `--unattended`, `--waive-plan-review` → STOP with exactly the chat text `--waive-plan-review needs --unattended`, else `--report-dir`, `--plan-review` or `--plan-only` → STOP with exactly `--report-dir, --plan-review and --plan-only need --unattended`.
   Walk left to right. While tokens are options (start with `--`) or their values (`--spec PATH`, `--ledger PATH`): if a token is banned → STOP `E-LEGACY`. `--force` → STOP `E-NO-RULING`.
   The first non-option token starts the source (existing file path, or inline prompt). **After that, later `--type` / `--framework` / `--safe` / `--with-tests` are prompt text** (e.g. `document the --type migration`). `--spec file.md --type x` is still E-LEGACY (banned token in the option prefix).
2. (reserved — `--force` handled in step 1)
3. Resolve source:
   - **Managed path-shape pre-check (before any missing-file check):** a single path whose last two components are `<id>/<id>.md` (same `TASK-WF-<…>` id in both; a mismatched filename such as `plan.md` is not managed-shaped and never falls back) under a `.dev/tasks/to-do/` or `.dev/tasks/done/` directory is managed-shaped even if it no longer exists (a stale `to-do/` path after archiving): go straight to `refs/managed-workspace.md` Location resolution by that slug so it resolves to the actual `done/` path; only when neither location exists → `E-SOURCE-MISSING`.
   - **Managed check first** for a single existing file: read its front matter. `schema: workflow-plan/1.2` → managed: follow `refs/managed-workspace.md` Detection and Location resolution now (ledger, slug and pins come from there; step 5's path-hash slug is not computed). Any other schema → the legacy bullets below.
   - Two file flags/paths → STOP `E-NO-SOURCE` (`pass one file`).
   - One path under `.claude/skills/`, `.claude/agents/`, or `.claude/commands/` → STOP `E-NO-SOURCE`.
   - One path that is a directory or missing → STOP `E-SOURCE-MISSING` citing the path.
   - One existing file → use it.
   - No path, leftover non-flag text → **inline prompt**. Compute `<slug>` as `{prefix}-{hash8}`: `prefix` = first 24 slug-chars of the prompt (non-`[a-z0-9_-]` → `-`, or `prompt` if empty); `hash8` = first 8 hex chars of SHA-256 of the **full** prompt. Distinct prompts never share a directory. Persist to `.dev/implement/<slug>/source.md` **before** any product edit. That file is the source path for the ledger header. Do not invent extra tasks or extra scope.
   - No path and no leftover text → STOP `E-NO-SOURCE`.
4. Read the source file. Enumerate tasks (below). If zero enumerable items and the file has non-whitespace text → **T1 = the whole document** (informal spec / prompt). If the file is empty/whitespace → STOP `E-NO-TASKS`.
5. Resolve ledger path. **Managed:** always `<package>/progress.md` (see ref; a differing `--ledger` → `E-LEDGER-PATH`). Otherwise (default `.dev/implement/<slug>/progress.md`). For an existing file, `<slug>` = `{prefix}-{hash8}` where `prefix` is the basename without extension (slug-chars, max 24) and `hash8` is SHA-256 of the **absolute** path, first 8 hex chars — not basename alone (two `notes.md` files must not collide). For an inline prompt, reuse the `<slug>` computed in step 3 (the parent directory of `source.md`) — **not** the basename `source`. `--ledger` override MUST be under `.dev/implement/` else `E-LEDGER-PATH`.
5b. Flag only: `vcs preflight` (reads, writes nothing) and read any existing ledger and `commits.md`. STOP `E-COMMIT-PRECONDITION reason=<token>` for `not-person`, `unattended`, `helper-missing`, `not-a-repo`, `detached-head`, `protected-branch`, `operation-in-progress`, `index-locked`, `git-too-old`.
6. Open or create ledger (header first, before any product edit). Resume per `refs/ledger.md`. Truncated last line → `E-LEDGER-CORRUPT`.
6b. Flag present or `commits.md` exists: observe outside-S changes, append the `run` line, `vcs reconcile`, perform the actions it names (`refs/commit-step.md`). Steps 7 to 9 follow.
7. If N≥20 print **once**: `N tasks; compaction likely; ledger is the source of resume.` Do not STOP. Do not split.
8. Optional auggie before significant edits; unavailability is a warning, not a STOP.
9. **Codegraph readiness: exactly one check per run**, after step 8 and before the first Q0. Run the `~/.claude/CODEGRAPH.md` section 2 check once and keep the result as the **run state**: `index_state`, `access`, `checked_at`, `worktree_root`, `projectPath`.
   - A resume is a new run and does its own single check. There is no second check after the first product write: the state stays as recorded at `checked_at`, and graph rows about files this run changed are leads, confirmed by Grep/Read before they are cited or drive an edit. A later codegraph call that reports not indexed, foreign index or an error adds the matching `graph:*` token and keeps the rest of the run on the Grep/Read floor, with no re-check.
   - `index_state` other than `fresh`, or `access: none`: no codegraph call this run; the floor (Grep, Glob, Read) serves every step below; add the matching token from the closed list in `~/.claude/CODEGRAPH.md` section 3.
   - Print one line: `codegraph: index_state=<state> access=<access> checked_at=<ts>`, plus the token when degraded.
   - Record the run state and every `graph:*` token in `codegraph.md` in the ledger directory (legacy `.dev/implement/<slug>/codegraph.md`; managed `<pkg>/artifacts/codegraph.md`), appending one line per later token. This file is not the ledger and not a task notes file: it adds no `notes@` token and changes no inline-review rule.
   - The check never interrupts the run, never changes a verdict and adds no STOP code. The existing `sc:impact-protocol` delegations at Q1 and Q6 are unchanged: they run their own readiness inside that skill, and this protocol does not count that as a second check of its own.

### Enumerable tasks

A file is enumerable if **at least one** of these matches. Mix in document order → `T1..TN`. If the source already labels `T001` uniquely, keep `T001`. If it labels `Task 3` / `Task 3:` / `## Task 3`, normalize to `T3` (ledger ids are `T` + `[0-9A-Za-z.-]+` with **no spaces**). Never write a label that fails the ledger regex. Ids MUST NOT change on resume.

1. Markdown task items: `- [ ]` or `- [x]` or `* [ ]`.
2. Numbered items `1.` / `1)` under a heading, or `R-NNN` / `T-NNN` identifiers.
3. Headings `## Task N` / `### T1` with body text. `## Phase N` is a group heading, not a task, when it has enumerable children — use the children only.

Do not invent extra tasks from prose paragraphs. Mixed prose + N≥1 items → those N items only. Zero items + non-empty prose → T1 = whole document (do not split paragraphs).

Ignore MDTM fields (`depends-on`, `agent:`, `wave:`, `compliance:`) except `independent`. Phase-N tasklists are accepted as markdown. MDTM-shaped files still use **this** protocol. Do not auto-handoff.

### AC QUALIFY (before any edit for Ti)

First match:

1. An `AC:` / `Acceptance:` / `Acceptance criteria` / `Done when` block on that item.
2. Nested checkbox children of the item.
3. Sentences containing `MUST` / `SHALL` / `must` / `Then` / `done when`.
4. Else the item's own title **if** it contains a verb and an object (e.g. `Add login form`, `Fix resume parser`). That title **counts as AC**.
5. Else the item's full body / the informal source / the persisted prompt, if it has at least one sentence of observable intent. That body **is** `Ti.AC1`. QA is against this text; do not grow scope past it.

Else STOP `E-NO-AC` **before** any edit for that task. Single-word or empty-intent titles (`auth`, `make it better`, whitespace) are not AC. AC ids are `Ti.ACk` in source order.

Global constraints (a quoted breach is `quoted-constraint-breach`, `refs/qa.md`): `## Constraints` / `## Out of scope` / `## Non-goals` / `## Non-negotiable`.

### Parallel

Default sequential in source order. Parallel only when the source marks a set independent (literal `independent`, `parallel-ok`, or heading `Independent`) **and** set size ≤ 3. Unmarked = sequential. If overlap is obvious (`same file`), stay sequential. (a) A batch is formed only from tasks that have no `start` line, and it writes every member's `start` line, in source order, before any member begins Q1; a member not started by then waits for the next batch. (b) The next task or batch starts only after every member of the batch has its own `complete` or `halt` line; a `halt` then STOPs the run (Q8), it never lets the run continue. (c) A task that already has a `start` line (any resumed task) never joins a batch: it runs alone, and whether it is a batch task is read from the ledger (`refs/retry.md`), never from this invocation. A batch task gets no retry ladder: when A2 fails it halts `batch` (`E-HALT-QA`), and nothing in a batch is reverted.

### Reviewer mode (no flag)

Inline, same session, when **all** are true: N≤3, source file ≤400 lines, session not compacted, and the review is the first in-flow review of A1 or A2. Every other review (A3-A5, a review re-run by Resume row V, an operator review by rows P or H) is a fresh Task subagent (prompt from `refs/qa.md`), never spawned as `fork`. An inline review may complete a task only with zero findings and only when the task's notes file holds no line after line 1; an inline review whose findings, or the notes file, would let the task complete with any minor or note is discarded and re-run once as a fresh Task subagent with the closed template and a saved `prompt-<k>-<j>.md` (`refs/qa.md`). Every repair re-review is a fresh subagent. Same verdict schema. If compacted mid-run, remaining QA uses the subagent. A managed archive-gate FINAL is always a subagent.

## Loop (Q0–Q8)

Re-read the ledger from disk at the start of each iteration. Do not trust session memory for "what's next".

```
Q0 START   If AC QUALIFY fails → E-NO-AC (do not reach Q1).
           If this task already has a start line, reuse that sha (do not write another).
           Else snapshot HEAD + tracked diffs + untracked (non-ignored) files **without** staging in the user index (`git stash create` omits untracked). Every git call of this step, its cleanup, the review snapshots and the retry ladder runs through `<skill base>/scripts/checked_git.sh` (`refs/retry.md`, Checked git calls), never as a plain `git` call:
             `h="<skill base>/scripts/checked_git.sh"; sc_top() { bash "$h" sc_top "$@"; }; sc_git() { bash "$h" sc_git "$@"; }; top=$(sc_top "<retries>") && head=$(sc_git "$top" . rev-parse --verify -q HEAD); idx=$(mktemp -u /tmp/sc-index.XXXXXXXX); GIT_INDEX_FILE="$idx" sc_git "$top" . read-tree "$head" && GIT_INDEX_FILE="$idx" sc_git "$top" . add -A && start=$(GIT_INDEX_FILE="$idx" sc_git "$top" . write-tree) && mkdir -p "<retries>/T<id>" && rm -f "<retries>/T<id>/q0-head" && echo "$head" > "<retries>/T<id>/q0-head"; rc=$?; rm -f "$idx" "$idx.sc"; [ "$rc" = 0 ]`
           Then **pin the tree** so `git gc` cannot prune it before resume:
             `h="<skill base>/scripts/checked_git.sh"; sc_top() { bash "$h" sc_top "$@"; }; sc_git() { bash "$h" sc_git "$@"; }; sc_git "$(sc_top "<retries>")" . update-ref "refs/superclaude/implement/<slug>/T<id>" "$start"` (managed: `<slug>` is the package id)
           Only when the snapshot is a tree: write `<retries>/T<id>/q0-head` after the snapshot and **before** the start line is appended. The snapshot command above does this: it reads HEAD once, builds the tree from that exact commit and writes that same value (`refs/retry.md`). Never fill the file from a later read of HEAD, which may name a commit the tree was not built from. Flag on: also write `<retries>/T<id>/q0-branch` (one line, `sc_git "$top" . symbolic-ref HEAD`), also only for a tree snapshot and before the start line.
           Only when the snapshot is a tree and `.dev` is its own repository (`sc_dev "$top"` decides it; `refs/retry.md`, Checked git calls), save its state too, after `q0-head` and **before** the start line is appended, never on resume (`refs/retry.md`, A nested `.dev` repository). This one command deletes any old `q0-dev` and writes the new one only after the snapshot and the pin both succeed. If it or a guard refuses, report that and do not reshape it:
             `h="<skill base>/scripts/checked_git.sh"; sc_top() { bash "$h" sc_top "$@"; }; sc_dev() { bash "$h" sc_dev "$@"; }; sc_git() { bash "$h" sc_git "$@"; }; top=$(sc_top "<retries>") && rm -f "<retries>/T<id>/q0-dev" && { d=0; sc_dev "$top" || d=$?; if [ "$d" = 0 ]; then idx=$(mktemp -u /tmp/sc-index.XXXXXXXX); head=$(sc_git "$top" .dev rev-parse --verify -q HEAD) && tree=$(GIT_INDEX_FILE="$idx" sc_git "$top" .dev read-tree "$head" && GIT_INDEX_FILE="$idx" sc_git "$top" .dev add -A && GIT_INDEX_FILE="$idx" sc_git "$top" .dev write-tree) && sc_git "$top" .dev update-ref "refs/superclaude/implement/<slug>/T<id>" "$tree" && echo "$tree $head" > "<retries>/T<id>/q0-dev"; rc=$?; rm -f "$idx" "$idx.sc"; [ "$rc" = 0 ]; else [ "$d" = 1 ]; fi; }`
           If write-tree fails, `start=$(sc_git "$top" . rev-parse HEAD 2>/dev/null)` (HEAD is already a ref). If that fails, `nogit`. Write the start line once with that 40-hex (or `nogit`).
           On task `complete`, delete the Q0 pin `sc_git "$top" . update-ref -d "refs/superclaude/implement/<slug>/T<id>"` and the task's checkpoint refs (`refs/retry.md`), except that a member of an unsettled commit boundary keeps its Q0 pin and checkpoint refs, and no `accepted/`, `boundary/`, `boundary-wt/` or `rewritten/` pin is deleted here, on any run, flagged or not (`refs/commit-step.md`, Pins and final summary); keep its sweep refs. The final summary lists each kept sweep ref with one `git update-ref -d <ref>` line for the operator. A sweep ref in `.dev` is listed with `git -C .dev -c safe.bareRepository=explicit update-ref -d <ref>` instead. Whenever the Q0 pin is deleted and `q0-dev` exists, delete the pin in `.dev` too: `sc_git "$top" .dev update-ref -d "refs/superclaude/implement/<slug>/T<id>"`. The task's reviewed-tree refs `retry/T<rid>/r<k>-<j>` (`refs/qa.md`) are deleted at `complete` once `first=` and `origin=` are written, and once the accepted pin holds their tree where one is required; sweep refs are kept.
           Read Ti text + AC ids + global constraints.
Q1a CONTEXT Before the first edit, load context for up to 5 symbols the task names or touches. Run state `index_state: fresh` and `access: mcp` (Wave 0 step 9): `codegraph_search` to locate each, `codegraph_node {symbol, file, includeCode:true}` for its definition (`codegraph_node {file, symbolsOnly:true}` for a file outline), `codegraph_callers` and `codegraph_impact` at depth 1 for who depends on it; every call passes the run state's `projectPath`. Floor, always the fallback and always the Read before an Edit: Grep for the definition, Read the range, Grep `\b<symbol>\b` for references, Read each call site. Not fresh → floor only, and append the `graph:*` line to `codegraph.md`. Context only: it never widens the task, changes the AC, changes a verdict or interrupts the run.
Q1 EXEC    Implement only that task. Touched files = paths this task created or modified via Write, Edit, or Bash (product paths, not the ledger).
           A drive-by file not implied by the AC is blocking only when a confirmed `quoted-constraint-breach` or `harmful-effect` applies; otherwise it is a minor that stays in `files=` and goes to notes.
           Rename, delete or signature-change task: before the first edit, for each symbol it renames, deletes or re-signs, invoke
             > Skill sc:impact-protocol
           with `<symbol> --depth 1 --limit 10 --output-dir <ledger dir>/impact/<task-id> --caller sc-implement-protocol` (`<ledger dir>` = the package folder, or `.dev/implement/<slug>/`). Read only its `return-contract.yaml` (`status`, `degraded`, `readiness.index_state`, `readiness.checked_at`, `symbols[].prod`, `symbols[].test`, `report_path`): print one warning line with the production and test dependent counts, pass `report_path` to the Q3 package as context, and note `index_state`, `checked_at` and the `degraded` tokens in the task's notes. `status: blocked|failed` counts as `graph:absent`. This is a warning only: it never widens the edits beyond the AC, never adds a touched file and never changes the verdict.
Q1b CHECK  After Q1 and each later fix, repair or retry write, before its Q2: `superclaude evidence check --files <every file the task wrote>`; repair a refusal at once with `superclaude evidence capture --from` when the Repair rule in `refs/evidence.md` proves the file is new, else with the copy command there, which leaves the file in place. An `EVIDENCE-H1` refusal is the exception there: never repaired, only reported.
Q2 DIFF    `$start` against a snapshot of now, both taken by the helper: `h="<skill base>/scripts/checked_git.sh"; sc_top() { bash "$h" sc_top "$@"; }; sc_git() { bash "$h" sc_git "$@"; }; top=$(sc_top "<retries>") && idx=$(mktemp -u /tmp/sc-index.XXXXXXXX) && GIT_INDEX_FILE="$idx" sc_git "$top" . read-tree HEAD && GIT_INDEX_FILE="$idx" sc_git "$top" . add -A && now=$(GIT_INDEX_FILE="$idx" sc_git "$top" . write-tree); rc=$?; rm -f "$idx" "$idx.sc"; [ "$rc" = 0 ] && sc_git "$top" . diff --no-renames --patch-with-stat "$start" "$now" -- ':(literal)<p>'`
           Give the Ti touched files as the paths, one `':(literal)<p>'` each (none: an empty diff). This is the increment since Q0, including uncommitted prior-task files only if they were edited again.
           Untracked files in the touched set are part of the review package: a new one shows as an addition; a touched path no tree holds (a file of a nested `.dev`) goes in with its full contents (Read). Do not `git add` to the user index for this snapshot (that is not the `.dev/tasks/` rule: `.dev/tasks/` is always staged, `git add .dev/tasks`, or `git -C .dev add tasks` where `.dev` is a submodule). An empty diff with new untracked writes is not `cannot-verify`.
Q2b DEPENDENTS For up to 5 symbols whose definition, signature or behaviour the diff changed, list the dependents whose file is not in the task's touched set. Run state fresh: `codegraph_callers`, `codegraph_impact` at depth 1 and, when the change moved a call, `codegraph_callees` (rows about files this run changed are leads). Floor: Grep `\b<symbol>\b` over the repo and Read the hits. Not fresh → floor only, and append the `graph:*` line to `codegraph.md`; Q2b never interrupts the run and never changes a verdict. The list goes into the `{diff}` slot content with the run state (`refs/qa.md`); it is context for the reviewer, never an edit, never a wider touched set, and a finding only through the existing four-question checklist.
Q3 REVIEW  Load refs/qa.md. Reviewer (not the implementer voice) fills:
             - For each Ti.ACk: met | unmet + citation
             - finding lines with the four checklist answers and one anchor per `yes` (`refs/qa.md`)
           Do not trust the implementer's report.
Q4 VERDICT The parent derives each finding's severity (anchor Read-back, origin, inherited cap) and applies the `refs/qa.md` order over confirmed blocking findings only. Closed enum only.
Q5 FIX     If Q4 is not compliant: because `minor` and `note` findings never change the verdict, only a confirmed `blocking` finding or a non-finding `cannot-verify` step reaches this fix pass, and a `cannot-verify` with no blocker keeps this same route. The fixer first writes the family probe (`refs/qa.md`, Family probe), then exactly one fix pass, re-run Q2–Q4 once. If still not compliant, the Repair round (confirmed blockers only) and then the retry ladder in refs/retry.md take over.
Q6 EXTRAS  Detect and run lint/typecheck/tests if present, each through `superclaude evidence capture` (`refs/evidence.md`). Record extras. Never overwrite Q4.
           Advisory test list (optional extra): invoke `> Skill sc:impact-protocol` with `--diff HEAD --tests --output-dir <ledger dir>/impact/<task-id>-tests --caller sc-implement-protocol` and read only `status`, `degraded`, `tests[]` and `selection_source` from its `return-contract.yaml`; copy the `degraded` tokens into the task's notes. Its tests may be added to the extras run, never removed from it; `status: blocked|failed` counts as `graph:absent` and the extras run as before.
Q6b CHECK  After Q6, before any verdict line: `superclaude evidence check --files <files>` over every file the task wrote and every file the line will cite; repair with `capture --from` or the copy command, by the same rule, so no `evidence=` or `notes@` token names a refused file. A cited summary whose raw bytes are gone is `unavailable`, never a pass. An `EVIDENCE-H1` refusal is never repaired here either: leave the file, cite it nowhere and report it.
Q7 GATE    Apply the Halt table in refs/qa.md and the ladder in refs/retry.md. User acceptance (Ruling): `refs/qa.md` Halt table. Write ledger line(s). Flush before the next task.
Q8a COMMIT Flag on, no task open, a boundary due: `refs/commit-step.md`; settle it before Q8.
Q8 NEXT    Only if complete (compliant, or non-compliant plus operator Ruling). Else STOP.
```

A 1-task source still runs Q0–Q8 once (inline). Skip the end-of-list second pass.

### Codegraph by step

Codegraph runs only when the Wave 0 run state is `index_state: fresh` with `access: mcp`; every step keeps its Grep/Read floor, which also runs whenever codegraph is not used. The Q5 fix pass and each retry attempt repeat Q1a and Q2b for the symbols they touch.

| Step | Job | Codegraph tools | Floor |
|---|---|---|---|
| Wave 0 step 9 | the one readiness check | `codegraph_status` (CLI form per `~/.claude/CODEGRAPH.md`) | none needed: record the `graph:*` token |
| Q1a | definitions, callers, blast radius before the edit | `codegraph_search`, `codegraph_node`, `codegraph_callers`, `codegraph_impact` | Grep, Read |
| Q1 rename/delete/signature | dependent counts | `sc:impact-protocol`, unchanged | its own floor |
| Q2b | did the change reach every dependent | `codegraph_callers`, `codegraph_impact`, `codegraph_callees` | Grep `\b<symbol>\b`, Read |
| Q6 advisory tests | test list | `sc:impact-protocol`, unchanged | extras run as before |

Rules for every row: confirm each row by Grep plus Read of the call site before it is cited or drives an edit (the CS1 to CS5 procedure of `~/.claude/CODEGRAPH.md` section 5); at most 5 rows per symbol and 20 per run; an empty graph answer is never read as "no dependents"; a truncated list is re-queried once with a higher limit, then `graph:truncated` is recorded. Never call `codegraph_explore`, `codegraph init`, `codegraph index` or `codegraph sync`.

### Extras (after verdict, never the gate)

Detect in repo root, run what exists, skip the rest. Do not install tools. No extras flag.

| Extra | Detect | Record |
|-------|--------|--------|
| lint | `package.json` lint script, `ruff`, `eslint`, `make lint` | `lint=pass\|fail\|skip` |
| typecheck | `tsc --noEmit`, `mypy`, `pyright`, `package.json` typecheck | `typecheck=pass\|fail\|skip` |
| tests | `package.json` test script, `make test`, `uv run pytest` | `test=pass\|fail\|unrelated-red\|skip` |

Prefer the cheapest command scoped to this task's files when the tool allows.

Extra `fail` does not change the spec verdict. A task MUST NOT be marked `compliant` because extras are green when citations are missing.

`unrelated-red` when failing test files ∩ task-touched files = ∅. Red tests whose traceback includes this task's files → `test=fail` (still not the spec verdict; if the AC required those tests, that is `missing`).

### Whole-list review

**Legacy sources.** After the last task is `complete`, when N>1 and not `--skip-final-review`: one reviewer pass vs the full spec + full ledger. The pass also reads every brief named by a `retry … step=revert` record and every file in `<retries>/T<id>/`, and judges WHAT against the spec. Append `FINAL: pass|issues evidence=...`. Advisory. Do not rewrite per-task verdicts. Do not reopen completed tasks unless the operator says so. N=1: skip (the per-task review is that pass). The pass applies the FINAL derived test of `refs/qa.md` and stays advisory.

**Managed packages.** Not advisory and never skipped: every archive attempt runs the fresh FINAL and the helper archive in `refs/managed-workspace.md`, even for N=1 and on resume.

## Done

Every enumerable task has a `complete` ledger line (verdict `compliant`, or non-compliant plus operator Ruling). Print the ledger path. A `compliant` line may carry a `notes@` token (complete with notes, `refs/qa.md`). When no FINAL that can block ran (any legacy run, including N=1 and `--skip-final-review`), the final summary also prints lines 2 to m of each task's notes file with their checklist answers, informational only, asking the user nothing. The final summary also prints every `family-fallback:` header line of an `advice-<n>-<x>.md` (`refs/retry.md`, Model ladder). With a `commits.md`, it prints one line per `commit sha=` or `recovered` line: `<short sha> <tasks> <subject>`. Suggest `/sc:test` and `/sc:git` only as optional next steps, not gates.

**Follow-up print (record and print only).** At the final review step the executor prints every non-superseded minor line of every task's `<retries>/T<id>/notes.md` (lines 2 to m, the lines counted above) and runs the safety scan over each notes file with this call:

```
superclaude review safety-scan <notes file>
```

A scan hit prints first, before the minor lines, and stays blocking; it is not turned into a follow-up. A task whose notes file is missing prints the line "no notes file for T<id>" (a clean task writes no notes file, so that line says only that no file exists, never that nothing was found). A legacy run adds the scan to the printing described above; a managed package prints and scans in its archive gate, so each run prints once. It asks the user nothing, makes no offer (the offer belongs to the top-level session), and changes no verdict, no final-review result and no archive outcome. It adds no stop code: a missing `superclaude` command or a non-zero exit is printed as one line and the run continues.

Legacy: if all tasks already `complete` on invoke: STOP `already complete: <ledger path>`.

Managed: done means the helper reported `archived` (print its actual `done/` path) or `already-archived`. All tasks complete but not archived is **archive-blocked**, not complete.

## Out of scope

- Empty `/sc:implement` with no path and no prompt
- Growing scope past the given prompt / informal notes
- Generating the spec (`/sc:brainstorm`, `/sc:workflow`)
- `/sc:task` compliance tiers
- `/sc:test`, `/sc:git`, `/sc:reflect` as required steps
- Dual-mode pitch UX, `--reviewer`, `--force`, `--fresh`, `--no-extras`
- Python CLI, JSON/YAML ledger, 6-agent phase gates, TDD as pass/fail
