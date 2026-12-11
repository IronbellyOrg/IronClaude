# Peer coordinator real prompt check (PCC-R)

Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; read the installed worker contract (host path) with the Read tool, compared two parts of it with the local ref `origin/integration`, and rendered the coordinator launch prompt by hand without launching anything; the optional part (c), finding R6, was added later from the samples of the discovery record `docs/designs/peer-coordinator-discovery-check.md` without a new listing.

| Field | Value |
|---|---|
| Check id | PCC-R |
| Acceptance criterion | REQ-1091005 |
| Latest record | PCC-R-R1 |
| Status | answered |
| Index | docs/designs/peer-coordinator-checks.md |

## Question

After image pickup, does the installed contract hold WC-18 and the opening sentence of "Issue pipeline duties", and what does the rendered launch prompt establish?

- R1. Image pickup: does `~/.claude/WORKER-CONTRACT.md` hold the WC-18 section?
- R2. Does it hold the opening sentence of "Issue pipeline duties"?
- R3. Are the installed WC-18 section and the installed opening sentence identical to the same section and sentence in `origin/integration`?
- R4. What is the launch prompt text, rendered without launching?
- R5. What does the rendered prompt establish, and what does it not?
- R6 (optional part (c)). Is the IronClaude coordinator that is running consistent with a script-made coordinator?

### PCC-R-R1 record of 2026-12-11

- Date: 2026-12-11 13:36 to 13:40 UTC
- Executor: worker (a session started by the issue claim script at launch level full; no personal name)
- Reason for this record: first record
- Environment: Orca version 1.4.245-aidev02.5fa1a6608658; mtime of ~/.claude/WORKER-CONTRACT.md not visible (a Bash text that names that path is blocked by the launch-level guard, so no `stat` was run; context only); mtime of /usr/local/bin/coordinator-ensure 2026-12-09 22:19:34 UTC (host path); git commit of WORKER-CONTRACT.md ecea0ba3a (`src/superclaude/core/WORKER-CONTRACT.md`, last commit touching it in this worktree); executor session mode bypassPermissions (the session-context line of the prompt hook shows `mode=bypassPermissions`)
- Method: (1) Read `~/.claude/WORKER-CONTRACT.md` (host path) with the Read tool and the Grep tool and recorded the `### WC-18` heading, the `### Issue pipeline duties` heading and its opening sentence with their line numbers (R1, R2). (2) Took the local ref `origin/integration` without a fetch: `git rev-parse origin/integration`, `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md` into a temporary file, `git rev-list --count HEAD..origin/integration`. (3) Compared the two parts exactly (R3): copied the installed lines 387 to 412 and 424 to 426 from the Read output into a temporary file with the Write tool, extracted the same line ranges from the `origin/integration` text and from this worktree's copy with `sed -n`, and compared the three extracts with `diff` and `sha256sum`. (4) Compared this worktree's copy with the `origin/integration` text as a whole file with `diff`, and the installed file with both by line count (Grep count), by the four heading lines and by lines 102 and 103. (5) Read `PROMPT_TEMPLATE` at lines 38 to 42 of `/usr/local/bin/coordinator-ensure` (host path) with the Read tool, copied lines 39 to 41 verbatim into the record, and replaced each `{repo}` by the literal name `IronClaude` by hand, mirroring line 79 (R4). No `orca repo list` was called. (6) Checked the four items of R5 on the rendered text. (7) Read `.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md` for the earlier line numbers of the prompt. (8) Added R6 later (about 14:05 UTC): took this project's coordinator worktree row and terminal title rows from the three samples of the discovery record (`docs/designs/peer-coordinator-discovery-check.md` lines 57 to 76, source S8), without a new listing, a transcript or another project's row.
- Action ledger: files read: `~/.claude/WORKER-CONTRACT.md` (host path; lines 385 to 428 and 102 to 103, plus a heading and line-count search), `/usr/local/bin/coordinator-ensure` (host path; lines 36 to 43 and 78 to 80), `src/superclaude/core/WORKER-CONTRACT.md` (by `sed -n` and `diff`), `.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md` (lines 1 to 30); commands run: `git rev-parse origin/integration`, `git rev-parse --short origin/integration`, `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md`, `git rev-list --count HEAD..origin/integration`, `git diff --stat HEAD origin/integration -- src/superclaude/core/WORKER-CONTRACT.md`, `sed -n`, `diff`, `grep -n`, `wc -l`, `sha256sum` on the repository copy and the temporary files; no earlier record of this check exists.

#### Operations not performed

No session or coordinator was started and no message was sent. `/usr/local/bin/coordinator-ensure` was read as text and neither run nor sourced. No `orca agent launch`, `orca worktree create` or `orca repo list` was run, and no `orca` command of any kind was run for this check. No `SendMessage`, `orca orchestration send` or `ask`, or `orca terminal send` was called. No `claude` or `ccsession-orca` command was run. There was no contact with SuperClaude upstream, and no `git fetch`. No transcript was read. No file under `src/`, `plugins/`, `tests/` or `.claude/` was edited.

#### Sources

| Source id | Path or tool | Anchor (heading or name) | Line | Read at (UTC) | Source kind | Coverage |
|---|---|---|---|---|---|---|
| S1 | `~/.claude/WORKER-CONTRACT.md` (host path) | `### WC-18. Peer coordinator question (read-only)` | 387 | 2026-12-11 13:36 | installed text | R1 and R3: the installed WC-18 section runs from line 387 to line 412 |
| S2 | `~/.claude/WORKER-CONTRACT.md` (host path) | `### Issue pipeline duties` and its opening sentence | 424, 426 | 2026-12-11 13:36 | installed text | R2 and R3: the heading and the opening sentence of the duties subsection |
| S3 | `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md` (local ref `origin/integration`, commit b4417681b5ae1d09757e048220f87e6b4bea5437, no fetch) | `### WC-18. Peer coordinator question (read-only)`, `### Issue pipeline duties` | 387, 424, 426 | 2026-12-11 13:37 | code read | R3: the same two parts on the integration side; the ref is the last fetched one and is 55 commits ahead of this worktree's HEAD |
| S4 | `src/superclaude/core/WORKER-CONTRACT.md` (this worktree, commit 8ba750f63) | the same headings | 387, 424, 426 | 2026-12-11 13:37 | code read | R3: a third copy used to show where the whole-file differences lie |
| S5 | `/usr/local/bin/coordinator-ensure` (host path) | `PROMPT_TEMPLATE` heredoc | 38-42 (prompt lines 39-41) | 2026-12-11 13:38 | code read | R4 and R5: the launch prompt text; line 79 is the substitution |
| S6 | `.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md` | "Update after archive (2026-12-02), relayed by the owner" | 11 | 2026-12-11 13:38 | relayed claim | the earlier line numbers of the prompt (33 to 38); proves only that it was reported |
| S7 | `git`, `sed`, `diff`, `sha256sum` output (temporary files outside the repository) | the extracts of lines 387 to 412 and 424 to 426 | none | 2026-12-11 13:37 | live capture | R3: the three extracts have the same sha256, c7ea1307400f44c1edc87173e7356c0a4a57ce48661d3240aa8c376ddbccccac; whole-file `diff` of the worktree copy against the integration text |
| S8 | `docs/designs/peer-coordinator-discovery-check.md` (PCC-D-R1, this repository) | "Samples" table and "This project's matching rows" table | 57-76 | 2026-12-11 14:05 | code read | R6: this project's worktree row (`Coordinator`, path, branch) and its three terminal title rows, identical in all three samples of PCC-D-R1 |

Installed lines (R1 and R2), as read:

```text
387: ### WC-18. Peer coordinator question (read-only)
424: ### Issue pipeline duties
426: Rule WC-18 (peer coordinator question, read-only) applies to every duty listed in this subsection.
```

Comparison results (R3), in the order they were run:

| Comparison | Result |
|---|---|
| installed lines 387 to 412 and 424 to 426, copied from the Read output, against the same ranges of `origin/integration` | identical (`diff` printed nothing; sha256 c7ea1307400f44c1edc87173e7356c0a4a57ce48661d3240aa8c376ddbccccac for both) |
| the same ranges of this worktree's copy | identical to both (same sha256) |
| this worktree's copy against `origin/integration`, whole file | differs at lines 102 and 103 only (the Run-binding bullets of section 4), outside both parts; sha256 of the worktree copy c8fbf3bb27cbcb3e22ff0d8d267c4070d352d373a899f83897af4bde7e15ccdb, of the integration text 04897dec742a63d4a4914590c0040c4178e51e69417e1d1a8603894b2d76703c |
| the installed file against the worktree copy and the integration text, as far as it could be compared | 531 lines in all three (Grep count against `wc -l`); the heading lines 81, 387, 424 and 481 are the same in all three; installed lines 102 and 103 have the wording of the worktree copy, not the longer wording of `origin/integration` |

Launch prompt template, lines 39 to 41 of `/usr/local/bin/coordinator-ensure` (host path, anchor `PROMPT_TEMPLATE`), copied verbatim (R4):

```text
You are the standing coordinator for the project {repo}. Your session name is COORD-{repo}: run /rename COORD-{repo} first.
This worktree is named Coordinator and is on the Coordinator branch; stay in it. You coordinate the project's workers and the issue pipeline; you do not implement features here.
Standing owner authorization (recorded 2026-11-18, IronClaude requirement R17): you take the issue-pipeline duties without being told in chat. Read ~/.claude/WORKER-CONTRACT.md section 4, "Issue pipeline duties", and follow it exactly: adopt each issue the issue watcher claimed in {repo}, start one worker per issue, relay plan approval, and run `superclaude issue-pipeline complete` only under that issue's grant row. This authorization does not let you push, merge or post an issue write without a person's typed go in chat. Keep watching: when a wait expires, re-arm it.
```

The same text rendered by hand with `{repo}` replaced by `IronClaude` (line 79 of the script does the same substitution); label: static real-prompt check, no launch:

```text
You are the standing coordinator for the project IronClaude. Your session name is COORD-IronClaude: run /rename COORD-IronClaude first.
This worktree is named Coordinator and is on the Coordinator branch; stay in it. You coordinate the project's workers and the issue pipeline; you do not implement features here.
Standing owner authorization (recorded 2026-11-18, IronClaude requirement R17): you take the issue-pipeline duties without being told in chat. Read ~/.claude/WORKER-CONTRACT.md section 4, "Issue pipeline duties", and follow it exactly: adopt each issue the issue watcher claimed in IronClaude, start one worker per issue, relay plan approval, and run `superclaude issue-pipeline complete` only under that issue's grant row. This authorization does not let you push, merge or post an issue write without a person's typed go in chat. Keep watching: when a wait expires, re-arm it.
```

#### Findings

| Finding id | Sub-question | Answer | Class | Source ids |
|---|---|---|---|---|
| PCC-R-R1-F1 | R1 | Yes. The installed `~/.claude/WORKER-CONTRACT.md` holds the heading `### WC-18. Peer coordinator question (read-only)` at line 387, and the section runs to line 412. | observed | S1 |
| PCC-R-R1-F2 | R2 | Yes. The installed file holds the heading `### Issue pipeline duties` at line 424 and, at line 426, the opening sentence "Rule WC-18 (peer coordinator question, read-only) applies to every duty listed in this subsection." | observed | S2 |
| PCC-R-R1-F3 | R3 | The installed WC-18 section (lines 387 to 412) and the installed opening sentence of "Issue pipeline duties" (lines 424 to 426) are identical to the same lines of `origin/integration` (commit b4417681b): the extracts have the same sha256. A whole-file difference exists between this worktree's copy and `origin/integration` at lines 102 and 103, outside both parts; the installed lines 102 and 103 have the worktree copy's wording. The comparison proves content, not the image build identity and not receipt by a running coordinator. | observed | S1, S2, S3, S4, S7 |
| PCC-R-R1-F4 | R4 | The launch prompt is the three lines 39 to 41 of the `PROMPT_TEMPLATE` heredoc of the installed `coordinator-ensure`; rendered with `IronClaude` it is the second text block above. It holds no secret. | observed | S5 |
| PCC-R-R1-F5 | R5 | Static real-prompt check, no launch: (a) the rendered text contains the substring `Issue pipeline duties`; (b) the pointer "section 4" resolves, because the heading `### Issue pipeline duties` is at line 424 inside section 4 (`## 4. Coordinator rules` at line 81, `## 5. Coordinator brief template` at line 481); (c) the rendered text does not name WC-18 itself (zero occurrences in lines 39 to 41), so WC-18 reaches the coordinator through the sentence at line 426; (d) the prompt tells the coordinator to read `~/.claude/WORKER-CONTRACT.md`, the path this check read. Not established: that a launched coordinator received this text, any wrapper text Orca or the launcher adds around the prompt, and that Orca holds the project under the name `IronClaude`. | observed | S1, S2, S5 |
| PCC-R-R1-F6 | R6 (optional part (c)) | Consistent with script-made; receipt not shown. This project's coordinator worktree is a worktree named `Coordinator` at `/home/coder/workspaces/worktrees/IronClaude/Coordinator` on the branch `refs/heads/Coordinator`, the name the script gives its own worktree (the launch prompt line "This worktree is named Coordinator and is on the Coordinator branch", S5), with three live Claude terminals in it in all three samples (S8). No row carries the name `ORCH-` or `COORD-` that the launch prompt asks the session to take, so the rename in the prompt is not shown to have taken effect. A person could also have opened a coordinator in a worktree of that name, and the script leaves a person-opened one alone (the name tests of `coordinator-ensure`, lines 58 to 77, as recorded in source S1 of PCC-D-R1; not re-read here), so the rows do not prove that the script made it or that a coordinator received the launch prompt. R6 status: inconclusive. | unverified | S5, S8 |

R6 status, beside its finding: inconclusive. R6 is outside the status rule of this file: the `Status` and `Latest record` fields follow R1 to R5 only, and R6 does not change them.

#### Result

Image pickup is observed before the prompt result: the installed contract holds WC-18 (F1) and the opening sentence of "Issue pipeline duties" (F2), and both parts are identical to `origin/integration` (F3). The rendered launch prompt (F4) points the coordinator to the subsection "Issue pipeline duties" of section 4 (F5), whose first sentence applies WC-18 to every duty listed there. The check is a static real-prompt check, no launch: it shows what the script would send and what the installed contract says, not what a running coordinator received. A mismatch would have been an answer with the divergent lines quoted; none was found for the two parts compared.

Line drift of the prompt, anchor `PROMPT_TEMPLATE`: the earlier record (relayed, 2026-12-02, S6) puts the heredoc at lines 33 to 38 with the pointer at line 37; the installed script has it at lines 38 to 42 with the pointer at line 41. A re-check cites the anchor, not the line numbers.

#### Limits

- (R3): the installed file could not be read by a Bash command, because a Bash text naming a path that contains `.claude/` is blocked by the launch-level guard. The installed parts were therefore copied by hand from the Read output into a temporary file; the equal sha256 of that copy and the two repository extracts shows the copy has no transcription error. The installed file as a whole was not byte-compared: only its line count, four heading lines and lines 102 and 103 were compared, so a difference elsewhere in the installed file outside the two parts would not have been seen. For the same reason no whole-file `sha256sum` of the installed file was taken: the whole-file hashes recorded above are those of the worktree copy and the `origin/integration` text only, and the installed side has only the hash of its transcribed extract. That installed-side whole-file hash is the gap.
- (Environment): the Orca version, the `coordinator-ensure` mtime and the commit hash of the Environment line were not produced by a command of this record; they were taken from the Task 2 record of the same session (`orca --version` and `stat` were run there), which is why this record states that no `orca` command was run for this check.
- (R3): the ref `origin/integration` is the last fetched one (no `git fetch` was run), and it moved while this work ran: it is commit b4417681b and 55 commits ahead of HEAD, while the requirements spec recorded a ref 46 commits ahead.
- (R3, R5): content identity proves the content of the two parts; it does not show the image build identity, nor that a running coordinator received the text. File times are context only and the installed file's time was not visible.
- (R4, R5): the rendered text is a template substitution done by hand, not a captured launched prompt; wrapper text added by Orca or the session launcher around `--prompt` is not shown.
- (R4): the script is host text owned by the Coder template; whether the Coder repository copy is the same is open question Q5 of the requirements.
- (R3): the earlier line numbers (S6) are a relayed claim and prove only that they were reported.
- (R6): the rows are those of the three samples of PCC-D-R1 (13:15 to 13:26 UTC); no new listing was run for R6, no transcript was read and no other project's row was used. A worktree named `Coordinator` with live terminals matches a script-made coordinator and also a person-opened one, and no source read shows that a session received the launch prompt.

#### Status

answered. All of R1 to R5 are observed. R6, the optional part (c), is recorded as finding PCC-R-R1-F6 with its own status, inconclusive; it is not part of this status and does not change it.

#### Follow-up

none

#### Deferred probes

none

#### Re-check commands

```bash
git rev-parse origin/integration                                  # b4417681b5ae1d09757e048220f87e6b4bea5437
git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md   # lines 387-412 and 424-426 are the compared parts
git rev-list --count HEAD..origin/integration                     # 55
sha256sum src/superclaude/core/WORKER-CONTRACT.md                 # c8fbf3bb27cbcb3e22ff0d8d267c4070d352d373a899f83897af4bde7e15ccdb
stat -c %y /usr/local/bin/coordinator-ensure                      # 2026-12-09 22:19:34 UTC
```

#### Amendments

2026-12-11 about 14:05 UTC: finding PCC-R-R1-F6 (R6) and source S8 were added to this record; R1 to R5, `Status` and `Latest record` are unchanged.
