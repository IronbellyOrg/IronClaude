```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.82
citations_total: 57
citations_revalidated: 57
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the second review, made before any work starts, of the plan for issue 322 (refresh the design document for a fixed worktree write boundary, that is, a rule that keeps a session's file writes inside its own checkout). The first plan failed its review and was rebuilt; this review covers the rebuilt plan `.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-012726/TASK-WF-issueSummaryR1-20261226-012726.md`, checked against its driving document `source.md` in the same folder, the design text of 2026-10-28 and the hook scripts. Two independent reviewers read it, a third reader calibrated their cards, and a structured debate merged them.
What each answer does: No answer needed. The plan is repaired by the planning tool's own fix step, and the coordinator approves the repaired plan afterwards.
Risks: The verdict is FAIL with two blocking findings. If the plan ran unchanged, the delivered folder list could leave out three places that a helper program of the session hooks writes to (a later full-confinement build made from the list could then block session naming), and the delivered evidence list would say two hooks limit writes while its own table shows three. The seven faults of the first plan are fixed; one of them (the three hooks kept outside the hook script folder) is only half fixed, which is finding 1.

## Verdict

FAIL. Merged by adversarial debate (convergence 0.889; base card: reviewer 1). Finding counts: 2 blocking, 3 medium, 2 notes; no finding carries the reviewer label CRITICAL.

Coverage of the driving document: no requirement id could be parsed from it, so 24 requirement sentences were inferred (table below). 21 of 24 matched a task or the plan's constraints by wording (0.875). Reviewer 2 read all 24 by meaning and reported every one covered except the folder rows of INF-021, which is finding 1. The three rows without a wording match (INF-012, INF-013, INF-016) are covered in substance by Task 1, the Constraints and Task 2.

## Inferred requirements (Pass 2)

"Spec" below is `.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-012726/source.md`.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Remove every Serena row and reference. Serena was retired by pull request 329. | SPEC:36 | Task 1 |
| INF-002 | Re-check the "Repository evidence inspected" section against the hooks that exist today in `src/superclaude/hooks/hooks.json` and `src/superclaude/hooks/scripts/` | SPEC:37 | Task 2 |
| INF-003 | say for each one why it is or is not part of a write boundary. | SPEC:37 | Task 2 |
| INF-004 | Add a proposed allowlist of folders outside the checkout that agents may write to. Start from `/tmp` and separate three kinds: per-session temporary and cache folders, framework state (for example the freshness hook's state and logs), and everything else (denied). | SPEC:38 | Task 3 |
| INF-005 | Align the design with the Orca worktree rules in `CLAUDE.md` (worktrees are created by Orca at its default location). | SPEC:39 | Task 2 |
| INF-006 | Keep the design's own distinction between a limited direct-edit guard and full confinement of every process, and say which of the two the refreshed design recommends building first. | SPEC:40 | Task 4 |
| INF-007 | The design text in this issue no longer mentions Serena. | SPEC:44 | Task 1 |
| INF-008 | The design holds an allowlist section with each folder, its kind and the reason. | SPEC:45 | Task 3 |
| INF-009 | Every hook named in the design exists in the repository today. | SPEC:46 | Task 3 |
| INF-010 | A closing section lists the questions a person must answer before any build, each with what every answer would do. | SPEC:47 | Task 4 |
| INF-011 | Do not write a hook, installer, sandbox, Git broker, settings change, enforcement change or implementation plan. | SPEC:30 | Constraints |
| INF-012 | The original proposal's future filenames must not be presented as existing hooks. | SPEC:49 | no wording match (nearest: Task 1) |
| INF-013 | they forbid presenting the proposed boundary as proven or implemented. | SPEC:84 | no wording match (nearest: Constraints) |
| INF-014 | Keep limited direct-edit checks distinct from confinement of every process. | SPEC:15 | Task 4 |
| INF-015 | The refresh must state what each answer to its remaining questions would do | SPEC:13 | Task 3 (by wording; the work is in Task 4) |
| INF-016 | The proposed strict-mode design must account for this existing rewriting hook. | SPEC:67 | no wording match (nearest: Task 2) |
| INF-017 | the refreshed design is delivered as one file, `docs/designs/worktree-write-boundary.md`, starting from the design text in the issue body | SPEC:91 | Task 1 |
| INF-018 | The new plan must restate the limited guard with that rule and with the file tools the design lists (Write, Edit, MultiEdit, NotebookEdit) | SPEC:95 | Task 4 |
| INF-019 | The new plan must name, per framework-state row, evidence that exists, and must give the agent-written memory folder its own row marked as an open point. | SPEC:96 | Task 3 |
| INF-020 | The new plan must have that row say "partly" with this limit (governed sessions only, selected control paths only), and must qualify the sentence "no hook limits writes" with it. | SPEC:97 | Task 2 |
| INF-021 | The new plan must assess every hook file registered in `hooks.json` as well as every file in the hook script folder, must let the design name those three files, and must have the folder section cover what they write. | SPEC:98 | Task 2 |
| INF-022 | The design's text on this point is the paragraph under component 2 that says "Initially reject any other hook/mod/tool middleware permitted to rewrite tool arguments; vetted non-rewriting hooks such as freshness checks may coexist." | SPEC:102 | Task 2 |
| INF-023 | The plan dropped one open design question: "which OS/runtime backend can cover all local tool servers". The closing questions must keep it. | SPEC:103 | Task 4 |
| INF-024 | three limits of this source (no owner build approval is supplied; no live containment tests; `tests/cli/test_verify_sync_hooks.py` is not run during evidence gathering) must stay visible as plan constraints. | SPEC:104 | Constraints |

## Findings

"Plan" is the reviewed plan file. "Design" is the design text saved at `.dev/reflect/pre-issueSummaryR1-20261226013235/artifacts/design-body.md` (the body of issue 322 as stored in `.dev/issues/322/issue.json`). "Helper program" is `src/superclaude/skills/ccsession-tag/ccsession`, the program the session-naming hook starts. Citation numbers in square brackets refer to the list in the next section.

### Finding 1. Blocking (Decision): the folder list can leave out what the session-naming helper program writes, and no acceptance check would notice

- The driving document requires the folder section to cover what the three hooks kept outside the hook script folder write [C1].
- The plan asks for a row for what a program they start "is shown by the script text" to write [C2], then allows one sentence instead of a row when "reading the two files shows no such write" [C3]. Rows are "checked against the files named" [C4], and the plan never names the helper program.
- The session-naming hook starts the helper program [C5] and writes no file itself. The session-start hook runs the session-naming hook [C16].
- In the calls the hooks make, the helper program writes to three places outside the checkout: the repository's session name list [C6], a tab-title cache [C7] and tab state [C8].
- No acceptance check compares those places with the finished table: the search check bars other rows [C9] and the other evidence check names only three rows [C10]. In Task 2 the rows for the three hooks kept elsewhere are asked for what they write outside the checkout [C14], but no Task 2 criterion checks that statement (the reason column need only be non-empty [C15]).
- Apart from the conditional row at plan line 121, no planned row covers them. The row for the client's session records is for files "written by the client program itself" [C11], while the helper program builds its own folder key (from the network origin when there is one), not the client's key [C12]. The planned state-folder row is the `superclaude` subfolder [C13].
- Without rows these places fall under "every other path: kind C" (denied), and a later full-confinement build made from the list could block session naming.
- Affected action: writing and accepting the allowlist in Task 3 (and the two hook table rows in Task 2). Source: reviewer 1 finding 1 and reviewer 2 finding F1; the debate merged the two and its fault-finding step added the points on the folder key and the session-start hook.

### Finding 2. Blocking (Decision): the plan has the document say two hooks limit writes when its own table says three

- The plan orders the sentence "no hook limits writes" to be "qualified with the two hooks that do limit some writes" [C17] and names two.
- The same task marks a third hook "partly" [C18] and describes it as rejecting a write by its location [C19]; the script does so [C20].
- The delivered evidence list would contradict its own table.
- Grade: the count is a number in the evidence a person decides from, and the plan orders it written. No acceptance check depends on it and the fix is one word plus the third name; the debate advocate for reviewer 2's card held the grade open to argument.
- Affected action: rewriting the evidence list in Task 2. Source: reviewer 1 finding 2; confirmed by both debate advocates.

### Finding 3. Medium: the writer list for the framework state folder is incomplete

- The plan lists the scripts that write `$HOME/.claude/state` [C21] and leaves out `launch-level-guard.sh`, which creates its session folder there [C22] under the name `launch-level` [C23].
- The row's kind does not change. Source: reviewer 1 finding 3.

### Finding 4. Medium: nothing checks that several required folder rows exist

- The plan asks for rows for the installed framework [C24] and for every other path [C25], among others, but no Task 3 criterion requires them. A table without them passes.
- The search check says its output "contains the three rows that cite it" [C26]; it reads scripts the worker does not change, so it cannot show that a table row exists.
- Source: reviewer 1 finding 4.

### Finding 7. Medium: the limited guard is described as checking file-tool paths against the allowlist as a whole

- The plan has the file tools checked "against the session's fixed checkout and the allowlist" [C27].
- The allowlist also holds framework-state rows that agents must not write [C28], denied rows and one open row. The kind definitions allow the right reading, so this is an ambiguity, not a contradiction.
- Source: the debate's invariant probe (item INV-005). No reviewer card carried it.

### Finding 5. Note: one wrong section label

- The plan places the sentence that all new interfaces and file names are proposed in the Executive Summary [C29]. It is in the "Evidence limit" paragraph [C30]. The instruction is to leave it in place, so nothing changes. Source: reviewer 1 finding 5.

### Finding 6. Note: the coverage table of this review leaves out the instruction not to add a unit test

- The driving document says "no new unit test" [C31]. The coverage row for that line quotes only the delivery-file requirement [C32]. The plan already respects the instruction through its document-only constraint [C33], so nothing in the plan changes. Source: reviewer 2 finding F2.

## Citations

Paths: PLAN = `.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-012726/TASK-WF-issueSummaryR1-20261226-012726.md`; SPEC = `.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-012726/source.md`; DESIGN = `.dev/reflect/pre-issueSummaryR1-20261226013235/artifacts/design-body.md`; NAMEHOOK = `src/superclaude/skills/ccsession-tag/hooks/session-name.sh`; STARTHOOK = `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`; HELPER = `src/superclaude/skills/ccsession-tag/ccsession`; GUARD = `src/superclaude/hooks/scripts/launch-level-guard.sh`; RWW = `src/superclaude/hooks/scripts/reject-workspace-writes.sh`; MATRIX = `.dev/reflect/pre-issueSummaryR1-20261226013235/artifacts/coverage-matrix.json`.

- C1: SPEC:98, quote "must have the folder section cover what they write"
- C2: PLAN:121, quote "or that a program they start is shown by the script text to write"
- C3: PLAN:121, quote "When reading the two files shows no such write, the section says so in one sentence instead of a row."
- C4: PLAN:110, quote "Rows to include, each checked against the files named:"
- C5: NAMEHOOK:229, quote "\"$_ccs\" --sync-name \"$SESSION_ID\" \"$NAME\""
- C6: HELPER:582, quote "dir=\"$PROJECTS_DIR/${CCSESSION_NAME_KEY:-$(name_key)}/topics\""
- C7: HELPER:744, quote "${XDG_CACHE_HOME:-$HOME/.cache}/ccsession/orca-titles/"
- C8: HELPER:784, quote "ORCA_TABS_DIR=\"${XDG_STATE_HOME:-$HOME/.local/state}/ccsession/orca-tabs\""
- C9: PLAN:135, quote "No other row is checked against this output."
- C10: PLAN:136, quote "for the `mktemp` row, the `CLAUDE_ENV_FILE` row and the memory folder row"
- C11: PLAN:122, quote "written by the client program itself"
- C12: HELPER:264, quote "if id=$(origin_id); then"
- C13: PLAN:118, quote "`${XDG_STATE_HOME:-$HOME/.local/state}/superclaude`"
- C14: PLAN:79, quote "including anything it writes outside the checkout"
- C15: PLAN:90, quote "Each row has a non-empty reason in the \"Part of a write boundary?\" column."
- C16: STARTHOOK:50, quote "bash \"$(dirname \"$_self\")/session-name.sh\" 2>/dev/null || true"
- C17: PLAN:69, quote "qualified with the two hooks that do limit some writes"
- C18: PLAN:77, quote "`reject-workspace-writes.sh`: partly (one misplaced-folder pattern)."
- C19: PLAN:66, quote "it rejects one pattern (a skill workspace folder beside an installed skill)"
- C20: RWW:28, quote "if [[ \"$TARGET\" =~ \.claude/skills/([^/]+)-workspace/(.*)$ ]]; then"
- C21: PLAN:116, quote "written by the freshness scripts, `auggie-flag-clear.sh`, `worker-stop-guard.sh`, `ask-format-check.sh` and `launch-job-identity.sh`"
- C22: GUARD:486, quote "mkdir -p -- \"$LL_SESS\" 2>/dev/null"
- C23: GUARD:22, quote "LL_S3=launch-level"
- C24: PLAN:124, quote "The installed framework under `$HOME/.claude/` (hooks, skills, agents, commands, settings): kind C"
- C25: PLAN:126, quote "The rest of the home folder and every other path: kind C."
- C26: PLAN:135, quote "contains the three rows that cite it"
- C27: PLAN:152, quote "against the session's fixed checkout and the allowlist"
- C28: PLAN:108, quote "kind B, framework state (written only by the trusted framework's own hooks and services through fixed-purpose code, never by agent-chosen paths)"
- C29: PLAN:44, quote "the Executive Summary sentence that all new interfaces and file names are proposed"
- C30: DESIGN:32, quote "All new interfaces and file names below are proposed, not existing product capabilities."
- C31: SPEC:91, quote "no new unit test"
- C32: MATRIX:212, quote "the refreshed design is delivered as one file"
- C33: PLAN:19, quote "Document only. The single delivery file is `docs/designs/worktree-write-boundary.md`."

The 24 rows of the inferred-requirements table are citations too (INF-001 to INF-024), each with its quote and spec line.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 57` = 0.00

## Recommendations

### Recommendation R-001: Make the folder list cover the helper program's writes and check it

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-012726/TASK-WF-issueSummaryR1-20261226-012726.md`
- **Change:** At plan line 121 name the helper program `src/superclaude/skills/ccsession-tag/ccsession`, have the worker read it, and require framework-state rows for its three places (the name list as its own row). Add an acceptance check that every destination found by tracing the helper calls has a row whose Evidence cell cites the helper's line, with those lines saved in the evidence log. In Task 2, have the rows for `session-name.sh` and `session-start.sh` say what the helper program writes.
- **Verifier:** The finished table has a row for each of helper lines 582, 744 and 784; the evidence log holds those lines.
- **Linked deviation(s):** Finding 1
- **Priority:** P0

### Recommendation R-002: Name all three hooks that limit some writes

- **File:** the same plan file
- **Change:** At plan line 69 say "the three hooks" and add `reject-workspace-writes.sh` (one misplaced-folder pattern).
- **Verifier:** Plan lines 69 and 75 to 77 name the same three hooks.
- **Linked deviation(s):** Finding 2
- **Priority:** P0

### Recommendation R-003: Complete the writer list of the state folder row

- **File:** the same plan file
- **Change:** At plan line 116 add `launch-level-guard.sh` to the scripts that write `$HOME/.claude/state`.
- **Verifier:** Re-read `src/superclaude/hooks/scripts/launch-level-guard.sh` lines 20 to 23 and 486.
- **Linked deviation(s):** Finding 3
- **Priority:** P1

### Recommendation R-004: Require each listed folder row by name

- **File:** the same plan file
- **Change:** Add a Task 3 criterion that the finished table has the rows for the installed framework, the shared Git folder and other checkouts, and every other path.
- **Verifier:** A table without one of those rows fails the criterion.
- **Linked deviation(s):** Finding 4
- **Priority:** P1

### Recommendation R-005: Say which folders the file tools may write

- **File:** the same plan file
- **Change:** At plan line 152 say the file tools are checked against the session's fixed checkout and the kind A folders of the allowlist.
- **Verifier:** Re-read plan line 152 against the kind definitions at plan line 108.
- **Linked deviation(s):** Finding 7
- **Priority:** P1

### Recommendation R-006: Record the "no new unit test" instruction in the coverage table of a later review

- **File:** n/a (review record; no plan change)
- **Change:** A later review of this plan adds a row for the "no new unit test" clause of spec line 91. The section label at plan line 44 (finding 5) may be corrected at the same time as any other edit; it changes nothing the worker does.
- **Verifier:** The next coverage table has a row quoting "no new unit test".
- **Linked deviation(s):** Finding 5, Finding 6
- **Priority:** P2
