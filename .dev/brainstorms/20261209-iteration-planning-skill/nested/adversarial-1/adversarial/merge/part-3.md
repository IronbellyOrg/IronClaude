## 10. Outputs

Outputs land in four places: the run folder (private, written by the driver and the workers), the Project board and the issues (written by `apply` only after approval), the handoff repository (written by a person's pull request, never by the skill), and the people themselves (messages a person pastes). Nothing else is written anywhere.

<!-- Source: Base (original) -->

### 10.1 The run folder

The run folder is `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/`, its name made by `slug()` (section 7.4). It sits outside every checkout because raw snapshots hold the bodies of every configured repository, whose readers differ (in run B the light person could not read one of the repositories, PR 6.3), because it is large (run B kept 975 snapshot files, sources list section 2), and because an installed skill runs in other projects (PR 12 item 7). Nothing in it is deleted by the skill. The table below is the single list of run-folder files; each file keeps exactly one writer verb.

| Path | Holds | Writer |
|---|---|---|
| `state.json`, `run.lock`, `config.lock.json`, `facts.json` | wave status and hashes, the lock, the frozen config, every fact read at wave 0 with its source | `intake`, `lib/state.py` |
| `receipts/` | one receipt per verb call | each verb its own file |
| `workers.tsv` | the stub, the worker id and the session id of every worker the session started, and the stubs a take-over marked abandoned (section 7.2) | `worker` |
| `record.md` | the run record (replaces `PROCESS.md`) | the driver, plus the session's failure rows |
| `PLAN.md` | the plan and decisions record, 12 sections (section 8.2) | `build map` |
| `snapshot/<stamp>/`, `snapshot/current`, `keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv`, `known.tsv`, `prs.tsv` | the snapshots, the one-line pointer to the current complete snapshot (section 7.5, `pull`), and the tables built from them; every TSV has a header row (run B's had none, dC 6) | `pull`, `prs` |
| `carryover.tsv`, `ongoing.tsv`, `live/<stamp>.tsv` and `.md`, `live/plan-facts.tsv` | state of work; the full live read, never a wave input, and its plan projection (section 7.5, `live`) | `carryover`, `ongoing`, `live` |
| `inputs/`, `manifest.tsv`, `batches/`, `cards/` (batch files, re-check files, `closed.tsv`), `prompts/`, `heartbeats/` | worker inputs, the cards, the keys of issues closed since their card was made, the filled prompts | `prepare`, `pairs`, `prepare qa`, `pull` (`cards/closed.tsv`), workers |
| `plan/` | `buckets.md`, `theme-additions/<stamp>.md`, `links/`, `link-dependencies.tsv`, `overlaps.tsv`, `same-owner.tsv`, `questions.tsv`, `connected.tsv`, `selection.tsv`, `assignment.tsv`, `themes.tsv`, `map.json`, `lanes.tsv` | one verb per file (section 7.5) |
| `rulings.tsv` | every ruling, append-only | `ruling add` |
| `approvals.tsv` | every approval line, append-only, outside the plan hash | `ruling approve` |
| `overview/<person id>.md`, `approval-brief.md` | what the owner reads before approving | `build map`, `brief` |
| `handoff/` | the generated tree | `build handoffs` |
| `qa/` (with `qa/counts.tsv`) | every review report, kept after a later PASS; the review count of every finding id across generations (section 9.3) | `prepare qa`, reviewers |
| `apply-plan.tsv` | what yes writes: one row per write, written before the brief (section 7.5, `plan-writes`) | `plan-writes` |
| `apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md` | the dry run, the journal of intents and observed results (section 7.8), the append-only write and read-back log, the writes left for someone else | `apply` |
| `publish/`, `publish-brief.md`, `messages/<person id>.md` | what a person publishes and pastes | `publish-prep` |
| `backup/before-<verb>-<n>/` | outputs saved before a `--rebuild` | the rebuilding verb |
| `drift/`, `status/`, `tmp/` | refresh reports, status reports, the run's own temporary files | `pull --refresh`, `status`, any verb |

The plan hash (section 9.6) is SHA-256 over the sorted (path, bytes) pairs of exactly these inputs: `config.lock.json`, `rulings.tsv`, `keys.tsv`, every file under `cards/` and `plan/`, `apply-plan.tsv`, and the fenced bodies (the text between `BUILT-START` and `BUILT-END`) of every file under `handoff/`. `approvals.tsv` is outside it.

<!-- Source: Base (original, modified) - numbered heading per Change #3; rows per Changes #26, #27, #28, #29, #36, #45, #55, #56, #57, #63, #72; live rows per consistency rule 13 (Change #54); run folder name per Change #66; single list per consistency rule 13; plan hash file list per consistency rule 17 (Change #55) -->

### 10.2 Board writes and read-back

Only `apply --approved <id>` writes to GitHub, and only the six write kinds of section 7.8: `board-add` (add the issue to the Project), `iteration` (set its Iteration), `assignee-add` (add the planned assignee), `assignee-remove` (remove one login from one issue by its own approved row, reason `reassign` or `left`, sections 6.7 and 6.9), `blocked-by` (per Q7, a link for a `hard` dependency between two approved stories) and `blocked-by-remove` (only a link this skill wrote). Proof is four files: `apply-dry.md` (the dry run, read before the live run, as run B's final QA did, dD 6), `apply-journal.tsv` (an `intent` row before each call and the observed result after it, section 7.8), `apply-log.md` (one header per run with the UTC time, the approval id and the approver's approval line, one line per write and one per read-back, `READBACK <repository> #<number> OK|MISMATCH|SKIPPED` in run B's format, dD 6) and `restricted-writes.md` (each write the writer account could not make, with the capability, the refusal and the proposed person). The record gets one line with the counts (planned, written, unchanged, restricted, failed). Run B's 7 December apply is the model: 129 planned, 117 read back, 12 restricted and left for one account (dD 6).

<!-- Source: Base (original, modified) - numbered heading per Change #3; six write kinds per Change #30 and consistency rule 14; restricted-writes description per Change #37; journal file per Change #29; approval line per Change #41 --> <!-- Source: Variant 3 (haiku:backend), Section 10 (restricted writes) - merged per Change #37 -->

### 10.3 The published handoff

`publish-prep` puts the reviewed tree into `publish/<handoff folder>/`: `README.md`, `epics/`, `features/`, `stories/` and `restricted-writes.md`: the files story agents and owners read, and nothing else. `map.json`, `PLAN.md` and `record.md` stay in the run folder (run B published `stories.json` and `work-map.json`, two copies of the same facts with no named reader, dC 5.1). A person publishes it with a pull request to the handoff repository's `pr_role` branch through `/sc:pr-submit --monitor 3`, and merges only after the monitor has handled every review comment: pull request 1221 was merged with four review comments open, and Codex and Augment had found three instruction conflicts the run's own reviews missed (PR 11 rows "Process escape" and "Route precedence"). Owners start from the `read_role` branch, which may need a promotion first (M21; H R23; PR 7.3 item 5, "we cannot start if it is not on master"); `iterplan status` reports whether the folder is present there, so no message claims the handoff is readable before it is (run B's links on the release branch still returned 404 on 7 Dec, PR 4 row 13a). Each story's own base branch is its repository's `daily` role, resolved and shown with its source on the story's Branches line; the read point and the base are separate (dG 2.5 items 1 and 2). The publish brief lists every repository whose story text the folder carries, so the person can confirm the handoff repository's readers may see it (UNVERIFIED: no source checked whether every reader of the handoff repository could read each story's repository).

<!-- Source: Base (original, modified) - numbered heading per Change #3; published list replaced per Change #44 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 10.2 - merged per Change #44 -->

### 10.4 How hand edits survive a rebuild

Answers SB open question 9. Run B's generated files said "Do not edit by hand", and people edited them anyway: an epic's decided answers were rewritten, and two stories had decisions appended by their own implementing pull requests (dG 6.2); a rebuild would have lost all three. The design accepts that people edit: the tail after the fence is kept by every rebuild, and an edit inside the fence stops the rebuild until it becomes a ruling or is overwritten on purpose:

1. Every file of the handoff tree is `<!-- BUILT-START -->`, then the line "Generated by `/sc:iteration-plan` run <run id>. Change the text between the BUILT markers only by a ruling and a rebuild; text after BUILT-END is kept by every rebuild, is not reviewed, and never overrides the text above it.", then the built text, then `<!-- BUILT-END sha256:<64 hex> -->` (the hash of the text between the markers), then a tail that starts empty. The story steps tell agents to append decisions only in the tail.
2. A rebuild reads the published copy (section 10.4a, Change 61), copies its tail forward unchanged and replaces only the fenced text.
3. Before it replaces anything, `build handoffs` recomputes the hash of the published fenced text. A mismatch means someone edited the built part: the verb stops with `E-ITER-HAND-EDIT` (exit 4), prints the difference and names the ruling kind that would hold the edit (`answer`, `route`, `scope`, `note`, `gate` or `goal`). The person either records that ruling and rebuilds, or accepts the loss with `build handoffs --accept-overwrite <file>`, which logs the file and the old hash in `record.md`.
4. A story whose issue left the plan is not deleted silently: its file stays until `build handoffs --prune`, and HND-7 fails until then.

<!-- Source: Base (original, modified) - numbered heading per Change #3, its source citation moved into the first sentence; lead sentence adjusted to the fence per Change #45 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 10.3 - merged per Change #45 (steps 1 to 4 replace the base notes-section steps) -->

### 10.4a Which copy the fence check reads, and what the hash covers

The fence check reads the published copy of each managed file from the handoff repository's `pr_role` branch through `lib/gh.py` (contents API, read only) and records the commit it read in `record.md`. The run folder's `handoff/` is never the comparison source. If the read fails for any file, the check is pending and `build handoffs` stops with `E-ITER-HAND-EDIT-UNVERIFIED` (exit 3); it never passes silently. When the handoff folder does not yet exist on `pr_role` (before the first publication), there is nothing to compare, and `record.md` gets a `first-build` line. The reviewed and approved hash covers the fenced bodies only; the tail after `BUILT-END` is outside it, is published unchanged, and the story template marks it as not reviewed. `publish-prep` re-verifies every fence hash against the approved tree before it writes `publish/`.

<!-- Source: Base (original, modified) - new sub-section 10.4a per Change #61 (invariant probe INV-028 and INV-029) -->

### 10.5 Moves into another iteration

Answers M11. A `move` ruling with `--to-iteration` takes the issue out of this plan (`moved`), adds an `iteration` row with that board value to the apply plan (written and read back after approval like any other row), and makes `build handoffs` write an addendum into that iteration's folder, `<that folder>/addenda/<run id>/` (its own README, one epic file per affected person, the story files), from the same templates. The other iteration's published files are not rebuilt. This is run A's practice (addenda E2B, E4B and E1B by three one-off scripts, PR 4 row 12e and dG 5.2 F) done by the one generator. The addendum's `iteration` row passes the same checks, approval line and apply journal as every other row, and the addendum files are built from the same templates and fenced like the rest of the handoff tree.

<!-- Source: Base (original, modified) - numbered heading per Change #3; addendum sentence appended per Change #46 --> <!-- Source: Variant 3 (haiku:backend), Section 7 `move` - merged per Change #46 -->

### 10.6 Messages

One file per person in `messages/`, built from `message.md`, ready to paste, finalized with the apply results by `publish-prep`. The skill sends nothing; a person pastes them (run A kept them as files, run B delivered them in chat only, PR 9 M27).

<!-- Source: Base (original, modified) - numbered heading per Change #3 -->

### 10.7 Status reports

`--status <run-id>` writes a new `status/<stamp>.md` from live reads every time it is called, named by its read time, with the "waiting on a person" table (section 8.2). Run B's two status files were byte-identical under two dates (PR 13 item 11).

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3 -->

## 11. Coverage of gaps M1 to M34 and the 13 contradictions

Gap numbers and the "design must" of each are PR section 9; contradiction numbers are PR section 13. "Designed in" names the section that does it; "non-goal" gives the reason.

Result: 31 of the 34 gaps are designed in; 3 are deliberate non-goals (M23, M26, M28); all 13 contradictions are settled by a stated choice.

<!-- Source: Base (original, modified) - lead tally inserted per Change #47 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 11 lead - merged per Change #47 -->

### 11.1 The 34 gaps

| # | Gap | Verdict | Where, or why not |
|---|---|---|---|
| M1 | several repositories, one key per issue, `--repo` per call, default branch per repository | designed in | sections 2.2 (canonical identity and display keys), 4.2 (`repositories[]`), 7.4 (`lib/keys.py`, `lib/gh.py`, `lib/branches.py`), 7.5 (`intake` records each default branch as a fact; roles resolve by section 4.6) |
| M2 | people differ by login, access and capability; the writer may be read-only somewhere | designed in | sections 4.2 (people fields, `access`, `writer`), 6.1 (who may take a story), 7.8 (`apply` restricted rows), 10.2 (`restricted-writes.md`) |
| M3 | light-load person | designed in | sections 4.2 (`light_profile`), 6.6 (the light rule: a ceiling, never padded) |
| M4 | a person leaves | designed in | sections 4.2 (`status`), 6.7 (the leaving person), 6.9 (exact removal rows), 7.6 (MAP-13), 7.8 (`assignee-remove` rows) |
| M5 | the decisions step and `questions.tsv` | designed in | sections 3.4 (step dropped), 5.2 (card `open-questions`), 7.5 (`apply links` writes `plan/questions.tsv`), 8.2 (`PLAN.md` section 3) |
| M6 | cross-issue analysis as a wave with checker, apply step and synthesis review | designed in | sections 3.1 (wave 4), 7.5 (`pairs`, `check links`, `apply links`), 9.2 (G4, G5) |
| M7 | owner gates as first-class data; authority check | designed in | sections 5.2 (card `gate`), 7.5 (`check cards` and `check links` authority checks), 7.6 (MAP-9 and MAP-10), 8.2 (the gate section of `story.md`) |
| M8 | selection accounts for every issue with a closed reason | designed in | sections 5.4 (selection rules), 7.5 (`select` checks) |
| M9 | one dependency grammar with every kind | designed in | sections 5.6 (the grammar, `refs/dependencies.md`), 7.5 (`check buckets`) |
| M10 | carry-over from the ending iteration | designed in | sections 5.4 (rule 5), 7.5 (`carryover`; `pull --refresh` never drops a carried-over key; `build handoffs` stops without a status note) |
| M11 | moves between iterations or people | designed in | sections 7.9 (`move` ruling), 10.5 (addendum) |
| M12 | ongoing-work check before approval | designed in | sections 3.1 (waves 1, 10, 11), 5.3, 7.5 (`ongoing`, `live`), 8.2 (Scope line) |
| M13 | lanes from a topological order, build order as code, person-change regression, fix at the source | designed in | sections 5.5 (lanes per owner), 7.2 (`ends_<wave>()`, one writer per file), 7.5 (`build map`), 7.6 (MAP-6 and MAP-7), 9.2 (G8, G9) |
| M14 | producer self-check; each reviewer finding becomes a check | designed in | sections 7.6 (`check map`), 9.2 (G8) |
| M15 | handoff templates for several repositories | designed in | section 8.2 (`epic.md`, `feature.md`, `story.md`, `readme.md`, `restricted-writes.md`) |
| M16 | regression script as a gate, with negative witnesses | designed in | sections 7.7 (`check handoffs`, `data/witnesses/`), 9.2 (G9) |
| M17 | brainstorm and design never skipped | designed in | sections 7.5 (routes read from `chains.md`), 7.7 (`check handoffs` phrase checks), 12.1 (test) |
| M18 | board writes across repositories with a failing read-back | designed in | sections 7.8 (`apply` and its journal), 10.2 |
| M19 | the review cap and which changes are exempt | designed in | sections 9.3 to 9.5a (loops, cap, no fourth review, no reset, no exempt change) |
| M20 | model pin | designed in, as a record and not a pin; the departure from H R13 needs the person's yes (Q11) | sections 8.2 (`record.md`, first line of `approval-brief.md`), 13 (Q11) |
| M21 | merged is not delivered; the read point is a config value | designed in | sections 4.2 (`handoff.read_role`), 10.3 (`status` reports presence on that branch) |
| M22 | refresh with re-check and pull request reads built in | designed in | sections 3.1 (wave R), 7.5 (`pull --refresh`, `prs`, `prepare place`, `pairs --new`) |
| M23 | supervision of story agents | non-goal | running and supervising story agents belongs to `/sc:coordinator` (section 3.4, dropped steps 13a and 13b); this skill ends at publication and messages, and its `--status` is a read-only snapshot, not a supervisor, so the boundary is stated in one place and a second supervisor is not built. Not addressed here: the 22 hours lost over a weekend (PB 65) and H R40 ("something that makes you and the lead stay on top of things"); the handoff README says who leads, and nothing in this skill watches. |
| M24 | templates for the recurring status and chase documents | designed in | section 8.2 (`approval-brief.md`, `status.md` with the "waiting on a person" table). One-issue findings and cluster pages had no recurring shape (dC 8 item 7) and stay outside the skill |
| M25 | Clay's formatting rules | designed in | sections 7.4 (`lib/render.py`), 7.6 (MAP-18 to MAP-20), 8.5 (owner-facing style) |
| M26 | evidence-based time projections against rule 12 | non-goal | rule 12 governs planning; the per-story estimate belongs to the claim's estimator (section 6.8, Q3) |
| M27 | owner messages as a template | designed in | sections 8.2 (`message.md`), 10.6 |
| M28 | ClickUp | non-goal | no ClickUp writer existed in either run (the Iteration 3 receipt was made by hand, and the one ClickUp script found reads comments and chat only, dG 3); Clay's 28 Nov request is unrecorded and was for one-off tasks (H R35); a second outward system doubles the approval and read-back surface. If the owner asks, it becomes one more `apply` row kind with its own read-back, not a separate wave |
| M29 | hand edits of generated files | designed in | section 10.4 (fence, hash, kept tail, `E-ITER-HAND-EDIT`) |
| M30 | branch roles and one source that agrees with the identity file | designed in | sections 4.1 and 4.6 (identity file first, then the config `branches` map, refused once an identity file exists; the live default branch never resolves a role), 4.7 (reading the identity file), 7.4 (`lib/branches.py`), 13 (Q8) |
| M31 | one design document; contradictions settled | designed in | this specification; the contradiction table of section 11.2 |
| M32 | count check in the apply read-back | designed in | section 7.8 (`apply`: approved count per iteration, minus the listed skips, equals the board count read back). No milestone is written (Q7), so the check applies to the Iteration value |
| M33 | size of the generated files | designed in | section 8.3 ("What is repeated in every story file") |
| M34 | the skill ships with tests; no Iteration-N literal | designed in | sections 4.4 (`check_no_literals`), 12.1 (test list) |

<!-- Source: Base (original, modified) - numbered heading per Change #3; section numbers per consistency rule 1; M5 per Change #36; M19 per Change #42; M20 per Change #40; M23 per Change #47; M26 per Change #22; M29 per Change #45; M30 per consistency rule 19 (Change #14); M32 per Change #67 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 11.1 M23 and M26 - merged per Changes #47 and #22 -->

### 11.2 The 13 contradictions

| # | Contradiction | Settled as | Where |
|---|---|---|---|
| 1 | umbrella: in only if all real sub-issues are in (P 2c) against never selected (SA 3.9.8) | never selected, unless an `umbrella-real-work` ruling; run B enforced SA 3.9.8 twice (PB 37, 85), and P's rule needs a judgment of "real" sub-issues on every run | sections 5.4 (rule 8), 7.9 (rulings) |
| 2 | overlap threshold: three shared title words (P) against two (SA) | three shared title words, one constant `overlap_title_words` in `data/thresholds.json`, as one signal beside declared pairs, explicit references, shared paths and shared identifiers; no source gives the false-positive rate of two (UNVERIFIED which is better), and the person can lower it after a run | section 7.5 (`pairs`) |
| 3 | watchdog ladder: 15 then 10 minutes (P) against 60 seconds, 10, then 5 (SA) | neither timed ladder: a worker's file is judged by its checker and `iterplan quiet` (90 seconds), with one replacement on the same stub and a 20-minute deadline; both ladders assumed a Monitor loop and message nudges that this skill's tools do not hold. Partly settled if background Bash is not available to the installed skill (section 7.10). | section 7.10 (Workers) |
| 4 | large architecture changes: never without Clay's say-so (SA 3.2) against left out and never offered (P rule 14) | P rule 14, which Clay answered on 25 Nov (P section 12, "Answered by the owner"); the owner can still add one by an approver `include` ruling, which the skill never proposes | sections 5.4 (rule 11), 7.9 (rulings) |
| 5 | rule 12 against PB 61's day-weighted load and R39, R42 | rule 12 governs every planning decision; the day-weighted load is not repeated; R39 and R42 belong to the issue 721 estimator, and this skill shows no projection | section 6.8; Q3 |
| 6 | P says no skill reads blocked-by links, then that the claim enforces them | the claim reads them and stops with `E-BLOCKED` for every pipeline value (`src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 46, read in this worktree); the skill reads them in wave 1 as `hard` dependencies and writes them per Q7 | sections 5.6, 7.8; Q7 |
| 7 | rule 15 against owner holds | rule 15 covers open questions; gates cover hold, permission, spend and removal, and a `gate`-kind question is never answered inside the work | sections 5.2, 7.5 (`check cards`, `check links`) |
| 8 | the decisions step: defined in P, skipped in run B | dropped; its useful part, a recommended answer per open question, lives in the card and the link reports | sections 3.4, 5.2 |
| 9 | build order: `apply-xlink.sh` before or after `mapinputs.sh` | no order to remember: every file has one writer verb and the wave order is code with an end check per wave | section 7.2 |
| 10 | P's counts of scripts and templates against its own lists | no count is typed: the protocol test checks the skill's file table against the folder | section 12.1 |
| 11 | two byte-identical status files under two dates | each status report is a new file named by its own read time | sections 8.2, 10.7 |
| 12 | authority "renewed" on 7 Dec with no typed message found | authority is only the approver's typed approval line, kept verbatim with the time, the plan code and the kinds; a paraphrase or a relay is refused | sections 9.2 (G12), 9.6 |
| 13 | published handoffs: epics, features and stories (brief) against epics and stories (P) | features are a published file layer, as in run B | sections 2.1, 8.2 (`feature.md`) |

<!-- Source: Base (original, modified) - numbered heading per Change #3; section numbers per consistency rule 1; row 2 per Change #24; row 3 per Changes #76 and #82; row 5 per Change #22; row 12 per Change #41 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 11.2 C2 and C12 - merged per Changes #24 and #41 -->

## 12. Test plan, error codes, result block, registration checklist

### 12.1 Tests

The skill ships with its own tests (M34), in the style of the coordinator and closeout tests: static checks of the primitive with paired negative tests ("break one thing and the check raises", IC section 3 Model 1 item 9), and unit tests of every verb against a fake `gh` transport, so no test reads or writes GitHub. Every rule of sections 5 to 10 has at least one case that must fail. Fixtures of GitHub responses (organization issue fields, Project v2 GraphQL, sub-issue links, issue dependencies, collaborator permissions) are scrubbed copies of recorded live responses, kept under `tests/skills/iteration_plan/fixtures/recorded/` with a note of when and from which endpoint each was recorded (the `tests/issue_pipeline/fixtures/recorded/` precedent). A hand-written fixture is marked as hand-written and proves logic only. The opt-in live smoke test (`test_live_smoke.py`) checks that the recorded shapes still hold.

| File | What it pins | Paired negative (break one thing, the test must raise) |
|---|---|---|
| `tests/commands/test_iteration_plan_command.py` | frontmatter delimiter; at most 100 lines; section order Triggers, Usage, Outputs, Boundaries, Activation, STOP rules, Related Commands, with STOP rules after Activation; Activation names `Skill sc:iteration-plan-protocol` with both the installed and the project path (IC R5, R7); Boundaries equal Will Do and Will Not Do word for word (IC R22); no `## Unattended mode` heading and no `--unattended` token (IC R17); each usage stop of section 1.1 | change one Boundaries bullet; add an Unattended heading; put STOP rules before Activation |
| `tests/skills/test_iteration_plan_protocol.py` | `SKILL.md` at most 127 lines; its error section names codes only; every code has a row in `refs/errors.md`; `name: sc:iteration-plan-protocol`; `allowed-tools` exactly `Read, Write, Edit, Bash, Task`; the file table equals the folder (contradiction 10); every wave row has Ref, Commands, Template and Ends when, every named ref and template exists, and every row has an `ends_<wave>()` function; the wave 10 row lists `plan-writes` before `brief`; every ref at most 60 lines (the coordinator's `MAX_BUILT_REF_LINES`, `tests/skills/test_coordinator_protocol.py` line 29, set in this skill's own test with its reason); class A templates in `templates/*.md` pass the stub-first shape and class P and class B pass their own checks (IC R19); every error code in the `SKILL.md` list is in `data/error-codes.json`, in the table of `refs/errors.md`, and in a script or ref, and the reverse (IC R20); no `orca` command anywhere in the folder (an empty allowed table and a deny list, IC R21); `check_no_literals` (section 4.4); no `src/superclaude/` path and no home-directory path (CLAUDE.md rule on installed primitives); no `gh` call outside `lib/gh.py`; one writer verb per run-folder file, and the one-writer table lists every `cards/` file; `DECISION NEEDED:` named only for the four wait kinds of section 1.1, pinned by kind, never by wave number; QA check lists hold no key, count or name; every file under `fixtures/recorded/` has its provenance note | delete a table row; add a ref of 61 lines; quote a marker in a template; add `integration` to a script; add an unlisted code |
| `tests/skills/test_iteration_plan_return_contract.py` | the root key and its exact nine keys; `complete` with a stop code or a non-zero `restricted` fails; fixtures `normal.md`, `partial.md` and `early_stop.md` (the coordinator's `test_coordinator_return_contract.py` pattern) | add a tenth key; `complete` with a stop code |
| `tests/skills/iteration_plan/test_config.py` | closed keys at every level; each invalid shape; a token-shaped value refused without being echoed; two approvers; a leaving person who owns an area; a `writer` that names no person is refused; `templates/team.example.json` refused as shipped, accepted after a fixture substitution; `org/App` and `org/app` are a duplicate | one case per refusal |
| `tests/skills/iteration_plan/test_keys.py` | parse and format; a bare number is refused; a key of one repository never resolves against another (the planning key 20013 defect, PR 11); a node id of another repository is refused; two keys for one issue are refused | let a display key resolve against the wrong repository |
| `tests/skills/iteration_plan/test_gh.py` | every built call names `--repo <owner>/<name>` or a `repos/<owner>/<name>/` path; an owner other than `organization` is refused; the `{owner}/{repo}` form never appears | a `gh` call without `--repo` |
| `tests/skills/iteration_plan/test_state.py` | a changed input marks its wave and every later wave stale; each `ends_<wave>()` with a passing and a failing run folder; the lock; an old lock whose process is alive is kept; a lock is never removed for age; `state.json` rebuilt from the receipts equals the recorded one; a started file is not overwritten without `--rebuild`; `--rebuild` keeps the old file in `backup/`; a TSV row with a wrong column count is refused; a resume from a second session is refused with `E-ITER-RUN-LOCKED`; `--take-over` marks a started, unaccepted stub abandoned and stubs it again, keeping the old file in `backup/`; an amended `people[].status` marks wave 5 onward stale and keeps waves 0 to 4; an amended `repositories` is refused; titles holding `/`, `..` and a newline give a safe slug; a built path outside `run_root` is refused; a stub unchanged for 20 minutes makes `quiet` report `deadline`; one changed inside that time does not; a file changed 10 seconds ago makes `quiet` exit 1; one unchanged for 91 seconds makes it exit 0 | change one input after its wave ended and leave the later waves marked done; remove a lock because it is old |
| `tests/skills/iteration_plan/test_rulings.py` | append-only; supersede; approver-only kinds refused without a quote; `person` refused for a non-candidate; `before` is filled from the plan; `review-extra` is an unknown kind; a bare yes, a wrong plan code, an unknown kind and a non-approver are each refused; recording an approval and then running `apply --approved` does not raise `E-ITER-APPROVAL-STALE`; a `note` ruling added after the approval does | each refusal |
| `tests/skills/iteration_plan/test_branches.py` | identity file, then config map, then a ruling; never the live default; a map plus an identity file is refused; an unresolved role exits 5; no branch name in the module; a repository with no identity file and no map entry stops at wave 0 even when its default branch is readable; the identity file is read from the default branch with its commit recorded, and the default branch still resolves no role | resolve `daily` from the live default branch |
| `tests/skills/iteration_plan/test_pull_and_refresh.py` | a refresh keeps carried-over and owner-added keys (PB 84); a count mismatch re-pulls once then exits 1; a closed issue's card stays in its batch file and its key is in `cards/closed.tsv`; a failed pull leaves `snapshot/current` unchanged; a refresh with one new issue gives it exactly one theme before any slice is built; `prepare merge --rebuild` during a refresh is refused | a refresh that drops a carried-over key |
| `tests/skills/iteration_plan/test_ongoing_live.py` | picked up by a closing pull request, a naming pull request or a branch name; fixed columns; a listed issue that closed makes `live` exit 1; two live reads that differ only in `updatedAt` leave `state.json` unchanged, and `brief` then exits 5 (the approval wait); a repository renamed after wave 0 stops `live` with `E-ITER-REPO-RENAMED`; `issue-12` does not match `issue-120-x` or `issue-1234`, and matches `login/issue-12-words`; an unreadable issue-fields endpoint stops wave 0 | match issue 12 to the branch `issue-120-x` |
| `tests/skills/iteration_plan/test_checks_cards_buckets_links.py` | each card check, including the #926 title-word case and a gate question with an answer; a dependency cycle; a path through other lines counts; umbrella and self edges exempt (P row 10's eleven false alarms as passing fixtures); each link adjustment form; the authority check; `apply links` changes nothing on a second run; no candidate pair gives `no-pairs` and `ends_4` passes without a review; an edge with no evidence is refused; a `completion` edge does not order a lane; an `answered` question with no comment link is refused; three shared title words alone make a pair; two do not; a theme of 25 issues fails with `E-ITER-THEME-TOO-LARGE`; split into two parts it passes | the fixtures are the negatives |
| `tests/skills/iteration_plan/test_select.py` | each selection rule; in plus out equals all; the fixpoint; a carried-over issue behind an out issue gets an "after" line instead of removal; a closed issue is never in; a story nobody can write is out `no-writer`, also when carried over or owner-added; every issue out gives an empty plan whose run can end `complete` with no published folder | drop one issue from both in and out |
| `tests/skills/iteration_plan/test_assign.py` | each assignment rule; whole themes; write access and capability filters; the light ceiling is not padded; each exclude tag with one story it removes; 10 percent of 8 stories gives a ceiling of 0; a leaving person's assignee is ignored and their stories move by theme bundle; `E-ITER-NO-OWNER` when an input changed after `select`; area rule 3 overriding a GitHub assignee produces a removal row or a start check, never neither; an outsider gets a start check, never a removal row; an unreadable access read with config `write` keeps the person eligible and lists the pair; a live `read` makes them ineligible; a split theme gets one proposed owner | pad the light person up to the ceiling |
| `tests/skills/iteration_plan/test_map.py` | lanes per owner from the topological order; a partial edge; a prerequisite after its dependent is refused (PR 7.1 rank 6); every MAP id with one fixture that fails it, including the person-change regression and "12 days left" as a reason (P row 23); a cross-owner `hard` edge gives a "between people" start check and no shared lane; a lane holding two owners fails MAP-24; an issue with no Priority sorts after Low and is flagged `unset` | the fixtures are the negatives |
| `tests/skills/iteration_plan/test_handoffs.py` | the generator stops on a missing route, scope, note or goal; an edit inside the fence stops the rebuild with `E-ITER-HAND-EDIT`; text after the fence is kept; `--accept-overwrite` logs the old hash; `--prune` removes a story that left the plan; a rebuild with unchanged inputs changes no byte; a fake transport whose published file has an edited fenced body stops the rebuild with `E-ITER-HAND-EDIT`; a failed read stops with `E-ITER-HAND-EDIT-UNVERIFIED`; a changed tail changes neither the plan hash nor the review state; no build time outside `README.md` and `record.md`; `check handoffs` passes a good tree and fails each of the three kept witnesses; every HND id with one fixture that fails it; every story route keeps "brainstorm and design remain mandatory" (M17) | edit the fenced text of a published fixture; a regenerated tree that keeps one old instruction set |
| `tests/skills/iteration_plan/test_apply.py` | a dry run writes nothing; refused without an approval and with a stale hash; a closed issue is skipped and listed; an assignee counts only when the login is in the response; a read-back mismatch exits 1 (the `apply-approved.sh` defect, dB 2c); restricted rows; the per-iteration count; a second run writes nothing; no Priority, milestone, label or comment call exists; no removal without its own row; a `left` login on an issue outside the plan gets its own row; an `assignee-keep` ruling drops one row; intent is written before the call; a timeout followed by a read of the desired value is `verified` with no second write; a third value is `drift` and is not overwritten; a journal cut after each call resumes safely (V3 line 290); a timeout after a successful add; an assignee removal keeps other assignees; `apply --approved` leaves `apply-plan.tsv` byte-identical; one closed-since-approval issue and one restricted row pass the count; one unexplained missing value fails it; an add into a set that also holds an outsider is `verified`; a removal that finds the login already gone is `already-correct`; a story moved out after its link was written gets a `blocked-by-remove` row; a link the run did not write gets none; a `no` result makes every `board-add` and `iteration` row restricted; `unknown` heads the brief's write list | a fake `gh` that returns a wrong read-back (the three silent-exit scripts of PR 9 M18) |
| `tests/skills/iteration_plan/test_render_status.py` | no bare issue number; the time-zone label; two status calls write two files | a bare issue number in a message fixture |
| `tests/skills/iteration_plan/test_replay_fixture.py` | a small run shaped like Iteration 4, run offline through waves 0 to 9 with stored worker outputs: 3 repositories (one the writer cannot write to), 4 people (one `light`, one `leaving`), about 30 issues including an umbrella, a large change, a picked-up story, a carry-over, an issue closed since the snapshot, a gate and a partial prerequisite; it asserts every reason and rule, every MAP and HND check passing, and byte-equal rebuilds | this is the end-to-end witness that the design is checkable (V2 line 411) |
| `tests/skills/iteration_plan/test_shared_code_import.py` | `scripts/iterplan.py` run with the exact `uv run --no-project python "<skill base>/scripts/iterplan.py"` form from another working directory finds `scripts/lib/` | move `lib/` and the test must raise (V2 line 412) |
| `tests/skills/iteration_plan/test_review_cap.py` | finding ids, review counts across rebuilds and refreshes, the acceptance rule at the cap (Changes 57 and 58); a fourth round is refused; `ends_9` is never PASS at the cap; a refresh that leaves a finding's subject unchanged keeps its count at 3 and `prepare qa` exits 5; a refresh that changes the subject's card restarts that id; a `goal` ruling at wave 10 opens no new loop; an open Safety finding refuses `brief` and the approval line; an accepted Decision finding lets `brief` run with the finding at its head and `ends_9` record `capped-accepted` | a refresh that leaves a finding's subject unchanged and resets its count |
| `tests/skills/iteration_plan/test_live_smoke.py` | an opt-in live smoke test, skipped unless the person names an authorized test config; no test contacts a real team by default (V3 line 280) | runs only when opted in |

Repository tests this change touches: `tests/skills/test_worker_contract.py` (the never-as-worker list), `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py` (the routing row), and `tests/commands/test_frontmatter_delimiters.py` (runs over every command). Whether `tests/skills/test_turn_end_marker.py` needs an entry for a new person-facing command is UNVERIFIED.

<!-- Source: Base (original, modified) - numbered heading per Change #3; fixture provenance appended per Change #81 (shared assumption A-004); Paired negative column and four rows per Change #48; row edits per Changes #4, #6, #9, #10, #11, #12, #13, #14, #15, #18, #20, #21, #23, #24, #25, #26, #27, #28, #29, #31, #32, #33, #35, #41, #42, #45, #49, #50, #52, #54, #55, #56, #57, #58, #59, #60, #61, #62, #63, #64, #65, #66, #67, #68, #69, #70, #71, #72, #73, #74, #75, #76, #77, #78, #79, #80, #81, #82 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12.1 - merged per Change #48 (Paired negative column, replay and import rows) --> <!-- Source: Variant 3 (haiku:backend), Section 12 - merged per Change #48 (opt-in live smoke test, journal interruption cases) -->

### 12.2 Defect class to check to test

From PR 7.1's eight ranks, so no recurring defect class is left without a failing fixture.

| Rank | Class | Check | Test fixture |
|---|---|---|---|
| 1 | live-state drift | `live` (G11), `ongoing`, MAP-2 | an issue closed since the snapshot; a pull request merged into a branch that is not the read point; a claimed issue |
| 2 | owner or person inconsistency | MAP-6, MAP-7, MAP-11, MAP-13, MAP-14 | a story moved to another owner with the old name left in its text; a title-word area mismatch (#926) |
| 3 | producer broke a planning rule | MAP-9, MAP-10, MAP-21, MAP-23 | "12 days left" as a reason; "waits on the owner"; a selected umbrella; a selected large change |
| 4 | text fixed at the wrong source, or a normaliser lost data | MAP-8, MAP-15, HND-10 | a normaliser that drops a reference; a route that omits a recorded `route` ruling |
| 5 | gate or safety bypass | the authority checks of `check cards` and `check links`, MAP-9, MAP-10 | a `hold` gate answered in the work |
| 6 | lane or start-condition error | MAP-4, MAP-5 | a prerequisite placed after its dependent; "start now" on a story with an open prerequisite |
| 7 | required item missing | HND-1, HND-6, HND-7 | a story file without start checks |
| 8 | count or derived file out of date | MAP-16, `ends_<wave>()` hashes | an overview count off by one; an input changed after a build |

<!-- Source: Variant 2 (sonnet:analyzer), Section 12.2 - merged per Change #48 (checks renamed to MAP and HND ids, fixtures adapted to this design) -->

### 12.3 Error codes

Every code is named in `SKILL.md`, and its row is in `refs/errors.md` and in `data/error-codes.json`, in both directions (IC R20). "Wait" means the session ends its message with one `DECISION NEEDED:` line and prints no block until the run ends.

| Code | Wave | When | Effect | Exit |
|---|---|---|---|---|
| (usage) | before 0 | a flag outside section 1.1, `--refresh` or `--status` without a run id, `--resume` with `--config`, `--take-over` or `--amend-config` without `--resume` | the command prints usage; no write, no block | |
| `E-ITER-NOT-A-PERSON-SESSION` | before 0 | started as a worker | stop; no block (section 1.1) | |
| `E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID` | 0 | no config file; a static validation failure | stop | 2 |
| `E-ITER-GH-AUTH` | 0 | `gh auth status` fails, before any other call | stop | 4 |
| `E-ITER-WRITER` | 0 | the `gh` account is not the configured `writer` | stop | 4 |
| `E-ITER-REPO-REFUSED` | 0 | a repository owner other than `organization`, or a discovered fork parent | stop | 4 |
| `E-ITER-REPO-UNREADABLE` | 0 | a configured repository cannot be read | stop | 3 |
| `E-ITER-REPO-RENAMED` | 0, 10 | a configured repository's live full name or node id differs from the config or the run (Change 70) | stop; both names shown | 4 |
| `E-ITER-PROJECT-FIELD` | 0 | the Project or its iteration field is not found | stop | 2 |
| `E-ITER-NO-ITERATION` | 0 | the named or next iteration is not on the board | stop | 2 |
| `E-ITER-ROLE-UNRESOLVED` | 0 | a needed branch role has no identity file entry, no config `branches` entry and no ruling; the live default branch never resolves it (section 4.6) | wait (the branch-role wait, G1) | 5 |
| `E-ITER-RUN-NOT-FOUND` | before 0 | `--resume` or `--status` names no run folder | stop | 2 |
| `E-ITER-RUN-LOCKED` | any | another holder has the run lock; a resume from another session without `--take-over` (Change 63) | stop | 4 |
| `E-ITER-GH-READ` | any | a GitHub read failed after three tries | stop; nothing was written | 3 |
| `E-ITER-SNAPSHOT-COUNT` | 1, R | counts still differ after one re-pull | stop | 1 |
| `E-ITER-OVERWRITE-REFUSED` | 2 to 4, R | a verb would overwrite a started worker file without `--rebuild` | refuse | 4 |
| `E-ITER-WORKER-STALLED` | 2 to 4, 9, R | a replacement worker also failed, or passed its deadline, on the same stub (Change 76) | stop the wave; blocker recorded | |
| `E-ITER-RULING-INVALID` | any | `ruling add` refused: unknown kind, no reason or source, bad key, or an approver-only kind without quoted words | refuse; nothing written | 2 (4 for the missing quote) |
| `E-ITER-CYCLE` | 3, 7 | a cycle among `hard` edges, or a lane that runs a prerequisite after its dependent | not a stop: a `dependency` ruling with evidence, then rebuild | 1 |
| `E-ITER-THEME-TOO-LARGE` | 3, R | a theme holds more issues than one slice (Change 68) | not a stop: the merge worker splits it | 1 |
| `E-ITER-NO-OWNER` | 6 | a selected story has no candidate because an input changed after `select` | not a stop: resume at wave 5 | 1 |
| `E-ITER-ROUTE-MISSING` | 8 | the generator needs a route, scope, note or goal it cannot know | not a stop: rulings, then rebuild | 1 |
| `E-ITER-HAND-EDIT` | 8 | the published fenced text does not match its hash (Change 45) | stop; show the difference and the ruling kind | 4 |
| `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | the published copy could not be read (Change 61) | stop | 3 |
| `E-ITER-LIVE-DRIFT` | 10, 11 | `live` finds a change that affects the plan | not a stop: resume at the first stale wave | 1 |
| `E-ITER-LIVE-STALE` | 10 | `brief` without a live read newer than the last build and without an equal plan projection (Change 54) | refuse; run `live` | 4 |
| `E-ITER-REVIEW-CAP` | 4, 9, R; 10 to 12 (section 9.5a) | a loop of any review target reached three reviews with blocking findings open | wait (the review-cap wait, section 9.5) | 5 |
| `E-ITER-REVIEW-STALE` | 10 | `brief` or `ruling approve` without an ended wave 9 for the current hashes | refuse | 4 |
| `E-ITER-NOT-APPROVER` | 10 | `ruling approve` by anyone but the approver | refuse | 4 |
| `E-ITER-APPROVAL-REFUSED` | 10 | no valid approval line, an unknown kind, or an `accept-findings` the cap rule forbids | refuse; print the exact line | 4 |
| `E-ITER-APPROVAL-STALE` | 10 to 12 | the plan hash changed after the approval, or the approval line names a plan code that is not the current one | refuse; back to wave 10 | 4 |
| `E-ITER-NOT-APPROVED` | 11, 12 | `apply --approved` or `publish-prep` with no recorded approval | refuse | 4 |
| `E-ITER-KIND-NOT-APPROVED` | 11 | a row of a write kind the approval line dropped or the config switched off | refuse that row | 4 |
| `E-ITER-WRITE-FAILED` | 11 | a write failed, did not read back, or the per-iteration count differs (Change 67) | not a stop: listed; outcome `partial` | 1 |
| `E-ITER-WRITE-DRIFT` | 11 | a third observed value (Change 29) | not a stop: listed; outcome `partial` | 1 |

<!-- Source: Base (original, modified) - numbered heading per Change #3; opening sentence per Change #75; Wave column, rename, new rows and changed rows per Change #49 (with Changes #10, #12, #14, #20, #29, #63, #67, #76); 35 codes in the order of consistency rule 4 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12.3 - merged per Change #49 (Wave column, `E-ITER-WRITER`, `E-ITER-PROJECT-FIELD`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-HAND-EDIT`, `E-ITER-LIVE-STALE`, `E-ITER-APPROVAL-REFUSED`, `E-ITER-NOT-APPROVED`) -->

### 12.4 Result block

`refs/return-contract.md` and `templates/result.md` hold it; it is printed last, once, when the run ends and also after a stop, and not during a wait (the coordinator prints its block when the workflow ends or stops early, `sc-coordinator-protocol/refs/return-contract.md` line 12, and ends a wait with a `DECISION NEEDED:` line, `SKILL.md` line 104). `--status` prints it too. A usage stop and `E-ITER-NOT-A-PERSON-SESSION` print none (section 1.1).

```yaml
iteration_plan_return:
  run: <run id or null>
  wave: <last wave whose ends_<wave>() held, 0 to 13, or null>
  outcome: complete | partial | stopped
  plan: <12 hex plan code or null>
  board: {written: <n>, unchanged: <n>, closed: <n>, restricted: <n>, mismatches: <n>}
  published: <publish folder or null>
  escalations: ["<item>: <one sentence: why it waits on a person, and the one next step>"]
  stop: <E-ITER code or null>
  next: <one exact next action, or null>
```

`board` counts the apply journal (Change 29): `written` is `verified`, `unchanged` is `already-correct`, `closed` is `skipped-closed`, `restricted` is `restricted`, `mismatches` is `failed` plus `drift`; all are 0 before wave 11. `published` is set only after `publish-prep` wrote the folder and HND checks passed; the block never says "delivered". `complete` means nothing waits on a person: every wave ended, `restricted` and `mismatches` are 0, and the handoff folder is present on the `read_role` branch (or the plan holds no story, Change 69); `escalations` is `[]`, `stop` and `next` are `null`. `partial` means something still waits on a person (restricted writes, a failed or drifted write, an acceptance of open findings, publication not done); each has one sentence, and `next` names the one action. `stopped` means a stop code fired; `stop` holds it. The block is printed last, once, when the run ends and after a stop, and not during a wait; a usage stop and `E-ITER-NOT-A-PERSON-SESSION` print none. The block never names the agent or the model.

<!-- Source: Base (original, modified) - numbered heading per Change #3; YAML and the complete and partial paragraph replaced per Change #50; empty-plan case per Change #69 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12.4 - merged per Change #50 --> <!-- Source: Variant 3 (haiku:backend), Section 12 result block `next` - merged per Change #50 -->

### 12.5 Registration checklist

The closeout feature commit `8b2ce556c` touched 27 files (PR 12 item 5); each item below is one of them or a rule from the project CLAUDE.md.

1. `src/superclaude/commands/iteration-plan.md` (section 1).
2. `src/superclaude/skills/sc-iteration-plan-protocol/`: `SKILL.md`, `refs/`, `scripts/` (`iterplan.py`, `lib/`), `templates/` in three folders (`templates/`, `templates/prompts/`, `templates/build/`) with `qa-checks/` under `templates/prompts/`, `data/` (`vocabulary.json`, `thresholds.json`, `error-codes.json`, `tsv-schemas.json`, `witnesses/`).
3. The test files above.
4. `src/superclaude/core/HOW-WE-WORK.md`: one row in the "Other commands" table, ending "For a person or a coordinator, never a worker." like the `/sc:closeout` row (line 297 in this worktree); then the byte copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The level table does not change, so the level-table copy into `src/superclaude/core/CLAUDE.md` is not needed (project CLAUDE.md, "Key Documentation Files").
5. `src/superclaude/core/WORKER-CONTRACT.md`: add `/sc:iteration-plan` to the never-as-worker list (line 24) and its pin in `tests/skills/test_worker_contract.py`.
6. `CHANGELOG.md`.
7. `docs/user-guide/commands.md`.
8. `docs/designs/sc-iteration-plan.md`: this design, stating that it follows IronClaude skill rules R1 to R24 and models `sc-coordinator-protocol` and `sc-closeout-protocol` (SB constraints; H R76).
9. `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, the developer guide file the closeout commit touched (named by V2 line 486; which line it changed is UNVERIFIED).
10. Not touched: `NOTICE` (no adopted code); the `plugins/superclaude/` skill mirror (8 of 31 skills are mirrored, and whether a new skill needs one is UNVERIFIED, PR 12 item 4).
11. `make sync-dev` and `make verify-sync`; nothing under `.claude/` is staged except `.claude/settings.json`, which this change does not touch.
12. The path scan `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, every hit justified (project CLAUDE.md).
13. `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/commands/test_iteration_plan_command.py -v`, then `make test` and `make lint` green.
14. The pull request through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, from a branch based on `integration`, with the returned URL checked (project CLAUDE.md).
15. No `.gitignore` entry: run folders live outside every checkout (section 10.1).

<!-- Source: Base (original, modified) - numbered heading per Change #3, its parenthetical moved into the first sentence; item 2 per Change #35 and consistency rule 12; items 4 and 9 per Change #51 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12.5 - merged per Change #51 (items 9, 12, 13, 14; item 15 from the dropped `.gitignore` row) -->

## 13. Open questions

Each of the twelve open questions of SB is one item: what the sources say (research), the choice in plain words (overview), and what this variant recommends.

<!-- Source: Base (original) -->

### Q1. Name, command shape, and where run records live

- **Research.** Clay called it a "release planning skill", "issue prioritization", "backlog / iteration planning" and last "sprint planning, but iteration planning", and fixed no name (dH section 5; PR 10). The release skills now in flight own the word "release" (ID; dG 2.3), and `/sc:workflow` already means an implementation plan (CLAUDE.md level 3). Both runs kept their run folder in IronFlow `.dev/research/release-planning-<date>/` (P section 7); whether IronClaude `.dev/iterations/` should hold run records is unverified (PR 13, unverified facts). Run B kept 975 snapshot files (sources list section 2) holding issue bodies of eleven repositories with different readers (PR 6.3).
- **Overview.** Names: `/sc:iteration-plan`, `/sc:plan-iteration`, `/sc:sprint-plan`. Shapes: one command with run modes, one command with `--wave <n>`, or one command per phase. Records: a tracked folder in IronClaude, an untracked folder in the handoff repository, or a state folder outside every checkout.
- **Recommendation.** `/sc:iteration-plan` with `sc-iteration-plan-protocol`: it is Clay's own last word, it does not collide with the release skills or `/sc:workflow`, and "sprint" is not the team's term. One command with `--resume`, `--refresh` and `--status` and no `--wave`, because a wave flag lets a person start past a gate, while `--resume` computes the start from the recorded hashes (section 1.1); a resume can add `--take-over` (section 7.2) or `--amend-config` (section 4). Run folders under the configured `run_root`, outside every checkout (section 10.1). Whether the default `~/.local/state/...` survives a workspace rebuild is UNVERIFIED, which is why `run_root` is a config field.

<!-- Source: Base (original, modified) - numbered heading per Change #3; `RECORD.md` clause deleted per Change #44; resume flags per Changes #63 and #64 -->

### Q2. Weights: tier rules and sort keys, or a declared scoring table

- **Research.** No weight exists in either run or in anything Clay typed (dH 3.2; PR 6); every factor was a tier rule (`tiers.sh`), a wave rule (`expand.sh`), a split rule (`split4.sh`) or a sort key (`work-map.sh`) (dE 3.1 to 3.3). The one numeric table, days per size, was the capacity cut Clay rejected twice (P rows 11, 21) and survived only in templates nobody used after 25 Nov (dE 3.3 row "Size weights").
- **Overview.** A scoring table in the config makes the order tunable but hides why an issue is in or out, lets a high priority outweigh a missing dependency, and adds a knob nobody asked for. Rules give one reason per row and one failing test per rule.
- **Recommendation.** Rules and sort keys in code, with a closed reason vocabulary (sections 5.1 and 5.4). An owner change of order is a code change with a test, or a ruling for one issue; no weight table.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3 -->

### Q3. Capability and capacity fields, and whether rule 12 survives R39 and R42

- **Research.** Capability was a set of case-by-case rulings (host access, organization owner, not design-shaping; dE 2.1; H R67); access was a per-person, per-repository fact learned during the run (dH 3.5); capacity was never estimated after 24 Nov (P rule 12; H R6, R10). R39 and R42 (28 Nov) ask that time projections come from the team's own completed issues and include human response time; digest H reads both as being about issue 721, a separate estimator, and notes that Clay's later words are the newer ones (dH 3.7). IronClaude already estimates hours per piece at claim time (`sc-issue-protocol/data/estimate-table.json`, read in this worktree).
- **Overview.** Fields: `access`, `capabilities` with `capability_tags`, `areas`, `load` with `light_profile`, `share`, `status` (section 4.2); no capacity field. Rule 12 can stay a planning rule while R39 and R42 govern the estimator, or the planner can cut by evidence-based time.
- **Recommendation.** The fields of section 4.2, and rule 12 for every planning decision (section 6.8). Because Clay's R39 and R42 are newer than rule 12, ask him once, when this design is walked through, whether they were meant for the estimator only: yes keeps this design; no means a time projection becomes an input to selection, which this design does not have. An informational projection from the claim's estimator is a non-goal of this version (section 6.8); whether it is ever wanted is the person's decision (end of section 13).

<!-- Source: Base (original, modified) - numbered heading and cross references per Change #3; `push` became `access` per Change #11; projection sentence deleted per Change #22; non-goal sentence added to match Change #22 and item 5 of Change #53 -->

### Q4. Which shape of the cut survives: a decisions step (run A) or open points answered in the work (run B)

- **Research.** Run A's decisions agent wrote 46 decision blocks, 26 with a suggested answer, over two review rounds (P step 7; PR 8). Run B skipped the step under rule 15 and kept 189 open points in `questions.tsv` plus 32 owner gates (PR 8; PB 31); it admitted the decision-level check was not done (PB 44). Clay: "nothing waits on me" (H R16) and no stop for his approval unless there is ambiguity or conflict (H R28).
- **Overview.** A decisions step gives the owner one list to answer and makes work wait on it; open points answered in the work never wait, but need a guard against a worker deciding what only the owner may decide.
- **Recommendation.** Run B's shape, with the guard it lacked: card `open-questions` and `gate`, the authority checks of `check cards` and `check links`, and the gate rows of `check map` (sections 5.2, 7.5, 7.6). Run A's "already answered on GitHub" check is kept inside `check cards` (an `answered` question needs a link to the answering comment) and in the plan review's sampled live read (sections 5.2, 7.5, 8.2). The decisions step stays dropped (section 3.4).

<!-- Source: Base (original, modified) - numbered heading and cross references per Change #3; already-answered check named to match Change #21 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 4 - merged per Change #21 -->

### Q5. Cross-issue analysis: a mandatory wave or optional

- **Research.** Clay asked for it on 27 Nov after the first work-map review (PR 4 row 4b; H R32). It produced 24 reports, 625 adjustment rows (542 overlaps, 58 dependencies, 25 same-owner) and a synthesis review that found 8 blocking contradictions (PR 4 row 4b; dE 2.4). Rounds took 15 to 40 minutes (dD 8 item 6).
- **Overview.** Optional saves those minutes on a small iteration, but then dependencies, same-owner pairs and gate context vary with a flag, and the overlap pass would still be needed.
- **Recommendation.** Mandatory, as wave 4, with the overlap pass folded into it (section 3.3, "Order change against P"): one worker kind and one report format replace two passes. A small iteration gets one slice and one worker; an iteration with no candidate pair ends wave 4 with a logged `no-pairs`.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; last sentence replaced per Change #9 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 5 - merged per Change #9 -->

### Q6. How much stays an agent job, and how many worker kinds

- **Research.** P rule 4: numbers come from scripts, hand text only for judgment. P section 11: the steps worth their time were the cards, the decisions list and the review; the blind planners and their merge were not. Run B used card, overlap chunk and scan, merge, xlink, re-check and review agents (PR 4); issue 731's signed consensus says no new planner agent (P section 12).
- **Overview.** Agents for reading and judging; scripts for every count, selection, assignment, order, file build, check and write.
- **Recommendation.** Four `rf-analyst` prompt kinds (card, merge with modes `merge` and `place`, links, re-check) and one `rf-qa` prompt with four check lists (links, plan, handoffs, refresh); no new agent definition; no model override (section 7.10, Workers). Everything else is a verb of `iterplan`.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; merge prompt modes per consistency rule 21 (Change #62) -->

### Q7. What the skill writes: blocked-by links, ClickUp, Priority, milestones, or only Iteration and assignees

- **Research.** P's default was "show only" for Priority (P section 12). Run A wrote Iteration and milestone for 58 issues and 16 blocked-by links (dB 2e; dD 6). Run B wrote board adds, Iteration and assignee adds and removals, no milestone and no blocked-by link, because a link would have blocked a whole story that only partly waited (dB 2e, I4 PROCESS line 76). The claim stops on any open blocker for every pipeline value (`refs/claim.md` line 46). Clay on 25 Nov asked for blocked-by links and the claim change that reads them (PR 7.3 item 4). ClickUp was pushed once by hand (dG 3).
- **Overview.** Each write kind is one more outward action to approve and read back. Blocked-by links make the claim enforce hard order for anyone who claims outside the handoff; Priority and milestones belong to the owner and the release skills.
- **Recommendation.** Write the six kinds of section 7.8: board add, Iteration, assignee add, assignee removal by exact approved rows (sections 6.7 and 6.9), blocked-by links only for a `hard` dependency between two approved stories (never `partial`, `conditional` or `completion`, never to an issue outside the plan), and the removal of a blocked-by link this skill wrote. Never Priority (proposals appear in the brief), never a milestone (the release skills own release names; run B wrote none), never ClickUp (section 11.1, M28). Whether GitHub accepts a blocked-by link whose blocker is in another repository is UNVERIFIED; if it does not, a cross-repository hard dependency stays a start check in the story file only. Each kind is a config switch and a word the approval line can drop, so the person opts in twice; whether `blocked-by` is on for the first run is the person's decision (closing list of section 13).

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; write list made the six kinds per consistency rule 14 (Changes #23, #30, #60, #74); switch sentence appended per Change #30 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 `writes` and Section 10.1 - merged per Change #30 -->

### Q8. Branch and base-branch handling

- **Research.** The identity-file work will put branch names by role (daily, staging, release, remote name) in one file per repository and has not decided what a skill does when a repository has none (ID section 2 item 1). The release model now has three long-lived branches (dG 2.3). Run B's 129 stories had base `integration` in one repository and `main` in the rest (dG 2.4), each repository's daily branch; whether each was also the default branch is UNVERIFIED, and it is not true of IronClaude today (R2-B New evidence 5), and the handoff read point moved from the daily branch to the release branch between the two runs (dG 2.5 item 4). One issue's text named the wrong base (dG 2.5 item 3). `sc-post-release-protocol` resolves the default branch live and records the source (CC).
- **Overview.** Names in the config would be a second source beside the identity file; role words alone cannot build a checkout command; reading the identity file needs its format, which is not decided.
- **Recommendation.** No branch name in the skill; branch names appear only in the external config, in identity files and in generated files (section 4.4). `lib/branches.py` resolves each role from the identity file, else the config `branches` map (refused once an identity file exists), else a `branch-role` ruling from the approver at wave 0; the live default branch is recorded but never resolves a role (sections 4.6 and 4.7). Each story's base is its repository's `daily` role, shown on its Branches line with the resolved name and its source; an issue whose text names another base gets a `note` ruling shown on that line. The handoff's read point is `handoff.read_role`. Build the identity-file reader when that work fixes its format.

<!-- Source: Base (original, modified) - numbered heading per Change #3; Research and Recommendation clauses replaced per Change #14; opening sentence per consistency rule 19 (Change #14, section 4.4 text) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 "Branch roles and the identity file" - merged per Change #14 -->

### Q9. Where handoffs are published and how hand edits survive a rebuild

- **Research.** Both runs published through a pull request to IronClaude's daily branch and read from the release branch after a promotion (dG 2.4). Hand edits happened despite "Do not edit by hand" (dG 6.2). A one-rule rebuild touched 63 and 169 files because of timestamps (PR 11 row "Churn"). Pull request 1221 was merged before its review comments were fixed (PR 11 row "Process escape").
- **Overview.** Forbid hand edits (they happen anyway), or keep them through the rebuild.
- **Recommendation.** Sections 10.3 and 10.4: a person publishes the reviewed tree to the `handoff_home` repository's `pr_role` branch with `/sc:pr-submit --monitor 3` and merges only after the monitor ends; owners read from `read_role`. Every built file is fenced and hashed; the tail after the fence is kept by every rebuild; an edit inside the fence stops the rebuild until it becomes a ruling or is overwritten on purpose. Only the README and the record carry a build time.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; hand-edit sentence replaced per Change #45 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 9 - merged per Change #45 -->

### Q10. Which of the 13 contradictions the design settles, and how

- **Research.** PR section 13 lists them; the design must not pick a side silently (PR 13 header).
- **Overview.** The four named in the question: the umbrella rule, large changes, the watchdog ladder and the overlap thresholds.
- **Recommendation.** All 13 are settled in section 11.2. The four named: an umbrella is never selected unless an `umbrella-real-work` ruling says it is real work (SA 3.9.8, run B's practice); a large change is left out and never offered, and only the approver can add one (P rule 14); neither timed watchdog ladder is kept, because completion is judged by the checker and a quiet file; three shared title words, as one signal among several, in one constant the person can lower.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; title-word clause replaced per Change #24 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 10 - merged per Change #24 -->

### Q11. The model-tier pin: keep, drop, or make configurable

- **Research.** Clay on 25 Nov: the skill "must run on a tier 1a model" (H R13). P section 2 stops at step 0 on any other model. Run B ran on tier 1b and recorded a deviation (PB 23; M20). SB constraint: no design decision may rest on a rule that run B itself ignored. Run B's story routes typed model lines into every story (dB 3d).
- **Overview.** Keep the stop (run B shows it was not kept), drop it silently (loses Clay's ruling), make it a config knob (one more setting for one value), or record the model where the owner sees it.
- **Recommendation.** Record, do not stop: the models of the session and of every worker and reviewer it started go in `record.md`, and the session's and the reviewer's models are on the first line of the approval brief, so the owner approves knowing which models planned and reviewed. No config field. The generator types no model line into a story; a route's model comes only from the claim skill's own route table. If Clay says the pin is a hard rule, it becomes one STOP code at wave 0; nothing else changes. Dropping the pin departs from Clay's ruling H R13, so it needs the person's yes before the skill ships; it is first in the list of decisions that belong to the person (end of section 13).

<!-- Source: Base (original, modified) - numbered heading per Change #3; recorded models per Change #40 (section 8.2 `record.md` and `approval-brief.md` text); departure sentence appended per Change #40 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 11 - merged per Change #40 -->

### Q12. Size: one skill under the 127-line ceiling with refs, or a skill plus a small CLI package

- **Research.** The newest skills keep `SKILL.md` between 117 and 127 lines (CC); the release brief sets 127 as the ceiling (PR 12 item 1). `sc-sweep-protocol` is a 66-line skill over a tested `superclaude` CLI package (IC section 2); `sc-issue-protocol` keeps Python scripts in its own folder (PR 12 item 3). Package code is not installed to `~/.claude/`, and a primitive reaches it only through the `superclaude` CLI (project CLAUDE.md, installed-primitives rule).
- **Overview.** A CLI package gives a cleaner test import path but adds CLI registration and release coupling; scripts in the skill folder install with the skill.
- **Recommendation.** One skill, scripts in the skill folder (the issue and closeout precedent), `SKILL.md` as a router at most 127 lines. The router lists the error codes by name only, as few to a line as IC R20 allows; the full table (code, wave, when, effect, exit) lives in `refs/errors.md` and `data/error-codes.json`, with the two-way test of section 12.1, and the result block's keys live in `refs/return-contract.md`. `SKILL.md` stays at most 127 lines, pinned by this skill's own test (no existing test pins 127; the coordinator's caps a router at 200). The earlier estimate of about 126 lines counted 22 codes and no longer holds for 35. Move `lib/branches.py` to a shared package only when a second skill needs the same identity-file reader. Each ref holds the HOW of one wave in at most 60 lines; the long closed tables (selection rules, assignment rules, ruling kinds, vocabularies, thresholds, error codes) live in `data/` and are read by the scripts and the tests. The first build reports the line count of `SKILL.md` and of every ref.

<!-- Source: Base (original, modified) - numbered heading per Change #3; router budget sentence and over-budget sentence replaced per Change #75 (invariant probe INV-034); ref cap sentences appended per Change #52 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12 opening and Section 13 item 12 - merged per Change #52 -->

### Decisions that belong to the person

In order of consequence: (1) the model pin: dropping it departs from H R13 (Q11); (2) whether Clay's R39 and R42 were meant for the issue 721 estimator only, asked once (Q3); (3) the command name (Q1); (4) whether `blocked-by` writing is on for the first run (Q7); (5) whether an informational projection from the claim's estimator is ever wanted (Q3).

<!-- Source: Variant 2 (sonnet:analyzer), Section 13 closing list - merged per Change #53 (bold run-in label made the rule 1 heading) -->
