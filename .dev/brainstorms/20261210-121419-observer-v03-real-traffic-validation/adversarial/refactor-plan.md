# Refactoring Plan: Merge into Base (Variant A)

## Overview

- Base: Variant A (`blind/variant-A.md`, architect persona), selected in Step 3 with 0.917 (B 0.855, C 0.846).
- Incorporating strengths from: Variant B (34 debate points won) and Variant C (10 debate points won).
- Planned changes: 48
  - 4 mandatory invariant changes (INV-001 to INV-004, accepted unanimously in Round 2.6).
  - 2 fact and capture changes.
  - 19 changes from Variant B, and 8 from Variant C.
  - 13 one-sentence closures of UNADDRESSED MEDIUM invariants (INV-005 to INV-017).
  - 2 housekeeping changes (stale references, traceability).
- Changes not made: 23 (12 points the base won, 11 ties).
- Risk level: Medium overall. Most changes add or replace one requirement. Six changes rewrite a whole block: the capture method, the committed files, FR-014, the NFR section, the acceptance section and the production-read method. Each one is quoted in full below.
- Inputs: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`, `base-selection.md`, `debate-transcript.md` (Scoring Matrix), `invariant-probe.md`, `debate/round2-6-A.md`, `debate/round2-6-B.md`, `debate/round2-6-C.md`, `diff-analysis.md`. Two facts were also re-read on 2026-12-10 for this plan: `/opt/uv/tools/superclaude/uv-receipt.toml` pins rev `51f0c9a13`, and `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:51` says `delivered_at` stayed null even after a consuming read.

## How to read this plan

- Locations use the base's own labels: "section N" is the base's H2 number, and FR, NFR, K and OQ ids are the base's ids. FR numbers are **kept**: no FR is renumbered. Two FRs (FR-021, FR-022) get new content.
- Only one change adds a section: Change 24 inserts a new section 9, so base sections 9 to 12 become 10 to 13. In this plan, "section 9 Risks", "section 10 Out of scope", "section 11 UNVERIFIED" and "section 12 Traceability" always mean the **base** numbering.
- Text in a `text` block or inside quotes is the exact text to insert. `<checkout>` stands for the absolute path of the checkout, `/home/coder/workspaces/worktrees/IronClaude/issue-1172`. Write it as `<checkout>` in the spec.
- **Application order.** Some targets are touched by more than one change, and a whole-block replacement must land before the sentences appended to the same block.
  1. Section-level replacements: 5, 6, 7, 21, 22, 23, 24, 25, 48.
  2. Whole-FR and whole-OQ replacements: 1 (OQ 4 part), 2, 4, 8, 10, 11, 12, 13, 14, 15, 16, 17, 19 (OQ 5 part), 26, 27, 33.
  3. Every remaining append, insert or sentence replacement, in change-number order.
- **Single-source targets.** Changes 21 (NFR table), 22 (acceptance table), 7 (committed-or-posted table), 25 (risk table) and 48 (traceability) hold the final text of those tables, already merged with every change that touches them. Other changes that mention those tables say "carried in Change N" and need no edit of their own.
- **Provenance.** Tag each merged block `<!-- Source: Variant <X>, <section>; plan Change <n> -->`, and tag each invariant closure `<!-- Source: invariant-probe INV-0NN; plan Change <n> -->`.

## Planned Changes

### Group 1: Mandatory invariant changes (INV-001 to INV-004)

#### Change 1: Sweep scope is an explicit production Run list (INV-001)

- **Source**: `invariant-probe.md` INV-001 (HIGH). Wording merged from `debate/round2-6-A.md`, `round2-6-B.md` and `round2-6-C.md`, all ACCEPT.
- **Target**:
  - FR-014: append a paragraph after Change 12's step list.
  - Section 4 OQ 4, "Decision" cell: replace one clause.
- **Integration**:
  - Append to FR-014, after the step list of Change 12:

    ```text
      Sweep scope (INV-001). The V-8 and "could not determine" sweep runs with one `--run <id>` per production Run whose workers appear in the step-1 observer snapshot. It never names a throwaway test Run, is never run from the isolated test terminal (which `run-create` binds), and never relies on the default binding: with no `--run`, `sweep run` calls `run-current` and reads only the Run bound to the calling terminal, and it uses the ledger only when no Run is bound (K-25). The record compares `scope.runs` from the sweep JSON with the observer's Run set, and gives the number of Runs in each set and in both; the Run ids themselves stay in the private temp folder (FR-021). Matched and one-sided id counts are taken only over workers of Runs that are in both sets. A "matched 0 of 0" row is not a V-8 result: at least one shared id must join. A "not reproduced" verdict against the original 201-of-201 run is allowed only when the two Run populations are shown to be comparable; otherwise the comparison is recorded as "not comparable (limited in scope)".
    ```

  - In OQ 4's Decision cell, replace "else one manual run with the guide's job command line (K-18) and `--run` for each Run in the session" with:

    ```text
    else one manual run as FR-014 step 2 gives it (one `--run` per production Run of the step-1 snapshot, never a test Run, stdout to `/dev/null`)
    ```

- **Rationale**: INV-001 HIGH, unanimous ACCEPT in Round 2.6. The base's "`--run` for each Run in the session" would include the throwaway test Runs. A bare `sweep run` reads one bound Run, not the host (`src/superclaude/cli/sweep/commands.py:548-566`). Either way the counts would show a false join failure or a false "not reproduced".
- **Wording merged from**:
  - A: the step-1 Run list, `scope.runs`, counts only over shared Runs, "not comparable".
  - B: never the test terminal, never the default binding, "matched 0 of 0".
  - C: comparable populations, "limited in scope".
  - New in the plan: the Run ids stay out of the committed files, which reconciles C-002 (B, 92%).
- **Risk**: Medium. It changes the sweep command and the V-8 population. It interacts with Changes 12 and 41.

#### Change 2: Build identity for every observer and sweep step (INV-002)

- **Source**: `invariant-probe.md` INV-002 (HIGH). Wording merged from the three Round 2.6 files: A and B ACCEPT, A "narrowed"; C ACCEPT.
- **Target**: Section 5, FR-001 (replace the whole FR). The build part of NFR-003 is carried in Change 21.
- **Integration**: Replace FR-001 with:

  ```text
  - **FR-001 (REQ-1172001), O/A.** Before any read, record: UTC start time, host name, worktree commit SHA (`git rev-parse HEAD`), `orca --version` output, the reachability check result, and the `crontab -l` output lines that name `superclaude` (no other lines). Build identity (INV-002): every observer and sweep step the agent runs uses `uv run --project <checkout> superclaude ...`, so that the code that runs is this checkout at the recorded SHA. Before the first step, `uv run --project <checkout> python -c 'import superclaude; print(superclaude.__file__)'` must print a path inside the checkout, and the record holds that path. The record lists the exact command prefix, `command -v superclaude` and the `superclaude --version` string, and states that the version string alone does not identify the build: the checkout and the PATH tool install both printed 6.1.0 on 2026-12-10 (K-29). Any step run with the PATH `superclaude` instead, such as the owner's interactive screen or a scheduled sweep, is named in the record as a separate build, with the `rev` from `/opt/uv/tools/superclaude/uv-receipt.toml`. If `git log <rev>..HEAD -- src/superclaude/cli/observe src/superclaude/cli/sweep` is not empty, the step is marked as run on a different build, and its verdict cites files at that revision.
  ```

- **Rationale**: INV-002 HIGH, unanimous ACCEPT. `/usr/local/bin/superclaude` is a uv tool install pinned to `51f0c9a13`, and both builds print 6.1.0. This supersedes the A-008 tie, which only asked to "record `command -v` and the version".
- **Wording merged from**:
  - A: the receipt `rev` and the `git log` test limited to `cli/observe` and `cli/sweep`.
  - B: the `uv run --project` prefix, `git rev-parse HEAD`, and "the version string alone does not identify the build".
  - C: the import-path check.
- **Risk**: Low. It adds preflight lines and changes the command prefix only.

#### Change 3: Sweep stdout to `/dev/null`, counts by `jq` on named keys (INV-003)

- **Source**: `invariant-probe.md` INV-003 (HIGH). Wording merged from the three Round 2.6 files, all ACCEPT.
- **Target**:
  - FR-014: append a paragraph after Change 1's paragraph.
  - The NFR-001 sentence is carried in Change 21.
- **Integration**: Append to FR-014:

  ```text
    Sweep output (INV-003). Stdout of every `sweep run` goes to `/dev/null`, because the command prints its whole JSON payload (K-26) and the payload's `asks` group holds question text and option labels (K-27). The command writes its report and `latest.json` itself. Stderr goes to a mode-600 file in the private temp folder and is never printed; only its line count and the sweep exit code are reported. Counts are taken only with `jq` on named keys of `latest.json`: `scope`, `counts`, `summary`, the row ids, and the worktree `removable` and `removable_reason` fields. The `asks` key is never projected, printed or copied, and no tool transcript, record or comment holds the sweep's raw JSON or report.
  ```

- **Rationale**: INV-003 HIGH, unanimous ACCEPT. `src/superclaude/cli/sweep/commands.py:612` is `click.echo(payload)`, and the base FR-014 has no redirect.
- **Wording merged from**:
  - A: stdout to `/dev/null`; no raw JSON in any transcript, record or comment.
  - B: stderr to a private file, checked before it is read; the named-key whitelist.
  - C: "never from `asks` ... or a raw report".
- **Not adopted**: C's "block the sweep step if no text-free route is established". C-014 and X-012 settled on disclose and contain, not block (Change 29).
- **Risk**: Low.

#### Change 4: #706 links #954 in every outcome (INV-004)

- **Source**: `invariant-probe.md` INV-004 (HIGH). Wording merged from the three Round 2.6 files, all ACCEPT. Combined with B's #706 and #954 posting (C-017, B 92%).
- **Target**: Section 5, FR-016 (replace the whole FR).
- **Integration**: Replace FR-016 with:

  ```text
  - **FR-016 (REQ-1172004), O/A.** Post on #706 one comment that records both the V-8 result and the sweep result (FR-014, FR-015) and links #954 in every outcome row of FR-015, including "not reproduced" and "by design (`classify.py:613`)", each time with the per-class counts. Only a comment on #954 itself, or a new sweep issue, depends on the outcome row. The phrase "where it applies" is not used for the #954 link anywhere in this spec.
  ```

- **Rationale**: INV-004 HIGH, unanimous ACCEPT. The decided line (`.dev/issues/1172/issue-summary.md:58`) has no condition. The base already links #954 in FR-016. This change keeps that link in place while Change 13 brings in B's four-row outcome table, whose rows lacked the link.
- **Wording merged from**:
  - A: "every outcome", including "by design (`classify.py:613`)".
  - B: "per-class counts"; "where it applies" is removed.
  - C: an unconditional link does not require a #954 update.
- **Risk**: Low.

### Group 2: Facts and capture

#### Change 5: Correct K-8 and add facts K-25 to K-30 (from Variant B and the invariant probe)

- **Source**: Variant B, sections 4 (FR-002) and 11. Variant C, S12 and S21. `invariant-probe.md` INV-001, INV-002, INV-003 and INV-024. `debate/round2-6-A.md` (receipt rev).
- **Target**: Section 2 fact table. Replace row K-8, then append six rows after K-24.
- **Integration**:
  - Replace row K-8 with:

    ```text
    | K-8 | With the question link on, the question payload text is shown on screen only, never in the record or snapshot; the plain-text record still carries each question's subject (K-28); the link is on | `src/superclaude/cli/observe/commands.py:505-514`, `:70` |
    ```

  - Append these rows after K-24:

    ```text
    | K-25 | With no `--run`, `sweep run` calls `run-current` and reads only the Run bound to the calling terminal; the ledger is used only when no Run is bound | `src/superclaude/cli/sweep/commands.py:548-566`, `src/superclaude/cli/sweep/probes.py:472-482`; `sweep run --help`: "Default: the Run bound to this terminal" |
    | K-26 | `sweep run` prints its whole JSON payload to stdout | `src/superclaude/cli/sweep/commands.py:612` (`click.echo(payload)`) |
    | K-27 | The sweep JSON `asks` group holds each question (sanitized, never cut) and its option labels; the Markdown report can hold blocked-question text; the observer drops `asks` when it reads the file, which does not undo what the sweep wrote | `src/superclaude/cli/sweep/report.py:8-11`, `:450`, `:1001-1007`; `src/superclaude/cli/observe/sweepfile.py:1-5` |
    | K-28 | Each plain-text record line of a questions read is `f"{q.qid} \| {q.text}"`, and `text` carries the question subject; `--once` prints the record whenever `--width` is not set | `src/superclaude/cli/observe/export.py:110-111`, `src/superclaude/cli/observe/view.py:1164`, `src/superclaude/cli/observe/commands.py:273-279` |
    | K-29 | `superclaude` on PATH is a separate uv tool install (`/usr/local/bin/superclaude` -> `/opt/uv/tools/superclaude/bin/superclaude`, pinned to rev `51f0c9a13` on 2026-12-10); it and `uv run superclaude` both print version 6.1.0 | `/opt/uv/tools/superclaude/uv-receipt.toml`; `pyproject.toml:7` |
    | K-30 | The observer reads the `latest.json` of the nearest `.dev/sweeps` above its working directory unless `--sweep-dir` is given | `src/superclaude/cli/observe/sweepfile.py:120-137` |
    ```

- **Rationale**:
  - X-001 went to B at 92%: record lines carry the subject. The base's K-8 ("never in the record") is factually wrong (base-selection, Correctness).
  - K-25 to K-30 are the facts that Changes 1 to 3, 12 and 29 cite. They were verified in `invariant-probe.md` and the Round 2.6 files.
- **Risk**: Low. Rows are added, and one row is corrected.

#### Change 6: Capture rule, stdout to `/dev/null` and `jq` on `questions` (from Variant B)

- **Source**: Variant B, section 4, FR-002, and NFR-002.
- **Target**:
  - Section 2: replace the second paragraph ("Correction to the observer's capture surface ...").
  - Section 3: replace part 1, "Instruments".
- **Integration**:
  - Replace the section 2 paragraph with:

    ```text
    Correction to the observer's capture surface (K-7, K-8, K-28): `--once --questions` without `--width` prints the plain-text record, and every record line carries the question subject; with `--width` it prints the screen text, which carries question text too. Evidence capture therefore always discards stdout: `uv run --project <checkout> superclaude observe --once --questions --run <id> --snapshot <private file> > /dev/null`, and only the snapshot's `questions` group is extracted with `jq`. No stdout of a questions read and no screen text of a questions screen is ever saved.
    ```

  - Replace section 3, part 1, with:

    ```text
    1. **Instruments (read only).** `uv run --project <checkout> superclaude observe --once --questions --run <id> --snapshot <tmp>/cycle-<n>.json > /dev/null`, repeated every 15 s (K-6) during the test-Run phases, plus the interactive screen run by the owner for on-screen checks. Stdout of every questions read is discarded because each record line carries the question subject (K-28); only the snapshot's `questions` group is used, extracted with `jq`. `uv run --project <checkout> superclaude sweep run` once, with stdout to `/dev/null` (FR-014). `jq` over snapshot files and over named keys of `latest.json`. The adapter's forbidden set (K-2) is the mechanical guarantee that the observer itself cannot write.
    ```

- **Rationale**:
  - C-003 (B, 92%): "`> /dev/null` plus `jq` on `questions` is the only capture the code proves safe".
  - X-001 (B, 92%) and A-003 (B, 92%).
  - It replaces the base capture that INV-020 shows leaks question subjects.
- **Risk**: Medium. It replaces the capture method that every reading step uses. Changes 10, 11 and 12 depend on it.

### Group 3: Points won by Variant B

#### Change 7: Two committed files, procedure inside the record, no production ids (from Variant B)

- **Source**: Variant B, sections 2 (OQ-1), 4 (FR-003, FR-007) and 6.
- **Target**:
  - Section 4, OQ 1 Decision cell.
  - Section 3: part 3 and the "Extension points" paragraph.
  - FR-020, FR-021 and FR-022 (replace each).
  - Section 7 table (replace the whole table).
- **Integration**:
  - **OQ 1 Decision cell.** Replace it with:

    ```text
    Both. The record and the extract file (FR-020, FR-021) are committed under `.dev/issues/1172/evidence/` in the pull request; a comment on #1172 gives the summary counts and links to the committed record by commit permalink.
    ```

    In the OQ 1 Reason cell, delete "and is the input shape for 1.105".
  - **Section 3, part 3.** Replace it with:

    ```text
    3. **Evidence store (counts and ids only).** A private temp folder (mode 700) holds the raw snapshots, the write log, the sender id lists, production Run and message ids, and sweep stderr during the session, and is deleted at the end. Only the record and the extract file (FR-020, FR-021) are kept.
    ```

  - **"Extension points" paragraph.** Replace it with:

    ```text
    Reuse: the record's numbered procedure (FR-022) names the Run ids, the read gap, the burst sizes and the message total as parameters, so v0.4 or #727 release 1.105 can repeat the run by changing parameters, not steps. No schema and no second file are built for reuse.
    ```

  - **FR-020, FR-021 and FR-022.** Replace them with:

    ```text
    - **FR-020 (REQ-1172001..004), A.** Commit to the pull request exactly two new evidence files: `.dev/issues/1172/evidence/real-traffic-record-<YYYYMMDD>.md` (the record: every step with its UTC time, command, exit code and build, the counts, the two verdicts, the burst-loss decision, the V-8 and sweep section, the finding list, the procedure of FR-022 and the done section of FR-023) and `.dev/issues/1172/evidence/questions-extract-<YYYYMMDD>.json` (FR-021). Post on #1172 one comment with the summary counts, the two verdict lines, the decision and every link, with the record linked by commit permalink.
    - **FR-021 (REQ-1172001), A.** The extract file holds, for each test-Run phase only (smoke, steady, fresh, B1, B2, B3, and any rerun as its own phase), the Run id, the phase name, the accepted sent id set S, the unresolved send count, and the `questions` group of each snapshot of that phase (per item `id`, `createdAt`, `ageSeconds`, `inWindow`, plus the group's counts, K-9). Production Runs appear only in the record, as counts and peak figures; no production Run id or message id is committed or posted. Every value is a count, an id, a UTC time, a flag or a phase name, and `jq 'keys'` on every object returns only `runId`, `phase`, `sent`, `unresolved`, `questions`, or a key that the snapshot `questions` group already has (K-9).
    - **FR-022 (REQ-1172001), A.** The record includes the procedure as numbered steps, each with its command as run, its pass condition and its actor, shaped like `.dev/issues/409/live-test-guide.md`. The production Run ids, the read gap, the burst sizes and the message total are named parameters, so a later run changes parameters, not steps. There is no separate runbook file and no schema version.
    ```

  - **Section 7 table.** Replace the whole table with the one below. It is single-source: it already includes Changes 3, 4, 13, 15, 18, 19 and 29.

    ```text
    | Artifact | Committed in the PR | Posted on an issue | Never kept |
    |---|---|---|---|
    | Record, verdicts, procedure and done section | `.dev/issues/1172/evidence/real-traffic-record-<date>.md` | summary and permalink on #1172 | |
    | Test-Run ids and counts | `.dev/issues/1172/evidence/questions-extract-<date>.json` | | |
    | Production reads | counts and peaks inside the record | | production Run ids and message ids (temp folder only) |
    | V-8 and sweep result | counts inside the record | full result on #706 with #954 linked in every outcome; a #954 comment when the no-contract note reproduces | sweep `latest.json` and report (local, gitignored, hold question text, K-27); sweep stdout |
    | Burst decision | inside the record | #1172; one comment on #726 and one on #727; fix issue | |
    | Bugs | finding list in the record | one issue each, linked on #1172 | |
    | #1171 tick list and the #727 release 1.105 handoff | done section of the record | not posted | |
    | Raw snapshots, write log, sender id lists, sweep stderr | | | deleted with the temp folder |
    | Question text, subjects, stdout of questions reads and of `sweep run`, screen text of questions screens | | | never written |
    ```

- **Rationale**:
  - C-001 (B, 92%): "B's record plus extract, extended with C's sender-id sets, is enough". The S set and the unresolved count in FR-021 are C's sender-id sets.
  - C-002 (B, 92%): "Counts only for production Runs; ids only for the test Run".
  - C-029 (B, 75%): "write it as numbered steps with parameters so it doubles as the procedure; no schema and no second file".
  - A-003 (B, 92%).
  - It also fixes base references that do not resolve: "the derived evidence file (section 6)", "the runbook (FR-016)" and "`schemaVersion` (FR-017)".
- **Risk**: Medium. It removes the base's `schemaVersion` JSON and its separate runbook file (U-002). The acceptance and traceability tables follow it (Changes 22 and 48).

#### Change 8: Owner go before any Orca write, one Run per phase, `reply` only if the go allows it (from Variant B)

- **Source**: Variant B, section 4, FR-001 and FR-006 (the `reply` needs its own mention in the go).
- **Target**:
  - FR-002 (replace).
  - Section 3: part 2, first sentence.
  - Section 4: OQ 3 Decision cell.
  - FR-009: one clause.
- **Integration**:
  - **FR-002.** Replace it with:

    ```text
    - **FR-002 (REQ-1172001, constraint), O then A.** Before the first Orca write, the owner gives a go in chat that names: the number of throwaway test Runs (one steady Run plus one per burst, four with the default sizes), the burst sizes, the fresh message, the total synthetic-message count, and whether the optional FR-009 `reply` is allowed. The agent quotes the go, with its date, in the record. Then, in one plain Orca terminal opened for the test (FR-003), the agent runs `run-create` for each Run of the go when that Run's phase starts, and records each new Run id. Every Orca write of this work (the `run-create` calls, the `send` calls and, only if the go allows it, one `reply`) happens in that terminal against those Runs. No `run-use`, `send`, `ask` or `reply` is ever run against a production Run. Every write argv is appended to a write log in the temp folder, with message bodies shown as `<canary body>`; the record quotes the count of writes and their verbs, never bodies.
    ```

  - **Section 3, part 2.** Replace "A plain Orca terminal opened for this test, a Run made in it with `run-create`, and synthetic questions sent with `send --to run:<id> --type question` (K-23)." with:

    ```text
    A plain Orca terminal opened for this test and, after the owner's go (FR-002), one Run made in it with `run-create` for the steady phase and the fresh question and one for each burst; synthetic questions are sent with `send --to run:<id> --type question` (K-23).
    ```

    The heading changes from "Test Run" to "Test Runs".
  - **OQ 3 Decision cell.** Replace it with:

    ```text
    Partly. After the owner's go in chat (FR-002), the agent may run every scripted step on the test Runs and every read-only step (sweep, V-8 diff, counting) in the dedicated test terminal. The owner must (a) give that go, (b) take the production reads from a terminal already bound to a production coordinator Run, (c) do the interactive on-screen checks, and (d) confirm the burst-loss decision in chat. The record names the actor of every step.
    ```

  - **FR-009.** Replace "answer the test question through the test terminal" with "answer the test question through the test terminal, only if the owner's go allowed it (FR-002),".
- **Rationale**:
  - C-004 (B, 92%): "An owner go before Orca writes; keep A's FR-003 separate-terminal rule".
  - X-014 (B, 92%).
  - It fixes base contradiction 1 (the FR-009 `reply` against a write set of "only `run-create` and `send`").
  - The Run count in the go comes from C-009's evidence ("the owner's go must name the number of Runs"). That stops B's one-Run versus Run-per-burst conflict from carrying over.
- **Risk**: Medium. It adds an owner gate before every test write and changes the FR-002 actor to "O then A".

#### Change 9: Canary with a counter, and leak checks that do not hit the spec itself (from Variant B)

- **Source**: Variant B, sections 4 (FR-004) and 5 (NFR-002).
- **Target**:
  - Section 3, part 2: second sentence.
  - The NFR-001 leak-check text is carried in Change 21.
- **Integration**: Replace "Every body is the fixed canary string `Q1172-SYNTHETIC-CANARY` so leak checks can grep for it." with:

  ```text
  Every body is `Q1172-SYNTHETIC-CANARY-<n>`, where n is the message counter in its phase, so leak checks can grep for it and each message is distinct.
  ```

- **Rationale**:
  - C-005 (B, 92%): "a fixed token plus a counter, with grep and a `jq 'keys'` whitelist, is a superset of A's check".
  - The plan also limits the grep to `.dev/issues/1172/evidence/` and the drafts, and quotes send commands with `<canary body>`. Without that, the check fails on this spec, on the brainstorm folder that the PR now carries (INV-017), and on the verbatim send commands that NFR-003 requires.
- **Risk**: Low.

#### Change 10: Production traffic, two reads at least 60 minutes apart, rate from `createdAt` (from Variant B)

- **Source**: Variant B, sections 3 (E1, peak rule) and 4 (FR-003).
- **Target**: FR-004 (replace). Risk row "Quiet production Run": carried in Change 25.
- **Integration**: Replace FR-004 with:

  ```text
  - **FR-004 (REQ-1172001), O.** After FR-007 and FR-008 have passed, on at least one busy production coordinator Run, from a terminal that already holds it, the owner takes two snapshot reads at least 60 minutes apart: `uv run --project <checkout> superclaude observe --once --questions --run <id> --snapshot <tmp>/prod-<n>.json > /dev/null`. Record per read: UTC time, read ok or failed with its code, row count, `windowFull`, the peak per 15 s interval and per hour from bucketing the snapshot `createdAt` values, and the number of new ids between the two reads (a count only). If no new question arrives in the gap, say so; the whole-history peak (up to 100 rows) still stands as the rate evidence, labelled "observed-sample peak" with the times it covers. State the 2026-11-17 reference (K-21) beside the new figures. Production Run ids and message ids stay in the private temp folder and are never committed or posted (FR-021).
  ```

- **Rationale**:
  - C-006 (B, 92%): "Two reads plus `createdAt` bucketing measure arrivals between reads with the least load on the coordinator's terminal".
  - A-002 (tie, 75%): "B's two reads are the lightest load ...; A's ordering guard is the best answer to (c); take both". The guard is kept in the first clause.
  - C-002 (B): no production ids.
  - The "observed-sample peak" label comes from the INV-030 consensus.
- **Risk**: Medium. It replaces the base's 60-minute, 15 s loop on production with two reads.

#### Change 11: Bursts of 60, 100 and 130, one fresh Run each, labelled "post-burst worst case" (from Variant B)

- **Source**: Variant B, sections 2 (OQ-2), 4 (FR-004) and 9 (R-4).
- **Target**: Section 4 OQ 2 (replace the Decision and Reason cells), and FR-010 (replace).
- **Integration**:
  - **OQ 2 Decision cell.** Replace it with:

    ```text
    Bursts are sent only into throwaway test Runs, one fresh Run per burst: 60, 100 and 130 messages, each read once after its sends finish (FR-010). Production traffic is only measured for its rate and peak (FR-004). One over-cap burst is enough to trigger the iteration-4 rule; the 60 and 100 bursts show the boundary below and at the cap.
    ```

  - **OQ 2 Reason cell.** Replace it with:

    ```text
    The 100-row window is fixed code (K-4, K-5), so one burst over 100 shows the cap loss deterministically. The 60 burst separates cap loss from other loss: PR #586 lost 30 of about 415 with only 4 of them from the burst (26 unattributed, `.dev/analysis/20261117-issue-review/drafts/409.md:10`). The 100 burst shows `windowFull` firing with nothing lost. A second 130 burst adds cost, not information, and a fresh Run per burst keeps older messages from crowding the window.
    ```

  - **FR-010.** Replace it with:

    ```text
    - **FR-010 (REQ-1172002), A.** Three bursts, B1 = 60, B2 = 100 and B3 = 130, each in its own fresh test Run made by `run-create` in the test terminal (FR-002). Per burst: one `--once` read of the empty Run (expecting an empty OK state, not `consumer_fenced`); send the burst as fast as the CLI allows; one `--once` read after all sends have finished. Record per burst: Run id, attempted, accepted, failed and unresolved sends, S, R and L (section 3 counting rules), send start and end times, rows returned, and `windowFull`. Expected from the code (a check on understanding, not a pass condition): B1 L = 0 with the flag off; B2 L = 0 with the flag on (a known false alarm, K-5); B3 L = 30 with the flag on. The result is labelled "post-burst worst case" (a source-window probe) and is kept apart from "live loop observed" (what the owner's screen showed, FR-017); a reproduction at the normal 15 s interval is not claimed when the sends took longer than 15 s.
    ```

- **Rationale**:
  - C-009 (B, 92%): "60, 100 and 130 cover below, at and above the cap".
  - X-009 (B, 92%): "The 100 boundary adds information; a second 130 burst does not".
  - C-010 (B, 92%) and X-007 (B, 92%): a post-burst read, the send time recorded, and what the live screen showed labelled separately.
  - It fixes base contradiction 2: the 90 "under-cap control" landed on about 21 rows in the one shared Run.
  - INV-026 (fresh Run per burst) and INV-028 (labels) were settled this way.
- **Risk**: Medium. It replaces the burst design, and FR-011's control-burst clause follows it (Change 14).

#### Change 12: The V-8 and sweep recipe as ordered steps (from Variant B)

- **Source**: Variant B, section 4, FR-012. Amended by C-015's evidence ("add C's conflicting-id count and E4's `--sweep-dir`"), by A-005 (`--sweep-dir`, local-only `latest.json`), and by Changes 1, 2 and 3.
- **Target**: FR-014 (replace the whole FR). Changes 1, 3, 29 and 41 then append paragraphs to it.
- **Integration**: Replace FR-014 with:

  ```text
  - **FR-014 (REQ-1172004), O/A.** V-8 and one real sweep, in one session, in this order:
    1. Whole-host observer read: `uv run --project <checkout> superclaude observe --once --snapshot <tmp>/v8-before.json --sweep-dir <checkout>/.dev/sweeps > /dev/null` (no `--questions`, so no Run binding is needed). The production Runs whose workers appear in it are the sweep's Run list.
    2. The sweep (OQ 4): the scheduled run's `latest.json` if the job exists and meets the conditions below, otherwise one manual `uv run --project <checkout> superclaude sweep run --root <checkout> --run <id> [--run <id> ...] > /dev/null 2> <tmp>/sweep-stderr.txt`, with a 10-minute limit; a cut run is recorded as partial.
    3. A second observer read that joins the new `latest.json`: the command of step 1 with `<tmp>/v8-after.json`.
    4. Record, in the record and on #706: observer rows, sweep rows, matched, observer-only, sweep-only and conflicting dispatch ids, the count (not a list) of ids not of the form `ctx_` plus 12 hex digits, the number of snapshot rows that carry `sweepLifecycle` against the total, `bound_reached` from the sweep summary, and the collection times of steps 1 to 3. `--sweep-dir <checkout>/.dev/sweeps` is passed on every observer read that joins, so that the observer reads this checkout's sweep file (K-30).
  ```

- **Rationale**:
  - C-015 (B, 75%): "Ordered steps, default folder, `bound_reached` and odd id forms; add C's conflicting-id count and E4's `--sweep-dir`".
  - A-005 (B, 75%).
  - C-013 and X-003 went to A, so the base's hybrid (scheduled `latest.json` if the job exists, else one manual run) is kept in step 2.
  - B's `sweep ledger` step is dropped: with an explicit `--run` list the ledger is not needed (`round2-6-B.md`, INV-001 note).
  - Odd-form ids are kept as a count to stay within C-002.
- **Risk**: Medium. FR-014 is rewritten, and four other changes append to it.

#### Change 13: "Could not determine": three fields kept apart, with an outcome table (from Variant B)

- **Source**: Variant B, section 4, FR-013.
- **Target**: FR-015 (replace).
- **Integration**: Replace FR-015 with:

  ```text
  - **FR-015 (REQ-1172004), A.** From the session's `latest.json`, using only the `jq` keys of FR-014, count rows per session class and, separately, worktrees by `removable` and `removable_reason`, and the `safe_to_close` values. The verdict keeps three meanings apart, because the same words appear in three fields: the session class "could not determine" (K-14), broken down by rule ("fallback" versus forced) and by the count of `NOTE_NO_CONTRACT`; the worktree `removable` field, which ends in "could not determine" for any worktree with no blocking condition and never returns "yes" (K-15), so 201 of 201 there is by design; and the `safe_to_close` values (`src/superclaude/cli/sweep/classify.py:616-634`). The record selects one row of this outcome table:

    | Finding | Action |
    |---|---|
    | Session class is not 201 of 201 any more (changed by #1207 and #1211), and the populations are comparable (FR-014) | Record "not reproduced", with counts per class; no new issue |
    | Reproduced, and the notes are "no contract read" (`NOTE_NO_CONTRACT`, `classify.py:89`) | Comment on #954 with the counts and reason strings; no new issue |
    | Reproduced with another cause | File one sweep issue (FR-018), linking #954, #766 and #939 |
    | Only the `removable` field is all "could not determine" | Record "by design (`classify.py:613`)"; if the guide or report wording lets a reader take it for a failure, that wording is a document gap (FR-019) |

    The current state of #954 is read before any comment or link is posted. In every row, #706 links #954 (FR-016).
  ```

- **Rationale**:
  - C-016 (B, 92%): "Three fields kept apart, with an outcome table that includes 'not reproduced'".
  - A-007 (B, 92%).
  - C-017 (B, 92%): "a #954 comment when the no-contract note reproduces".
  - The base's split by rule and note is kept inside the session-class meaning. The "populations are comparable" condition comes from Change 1, and the #706 link in every row from Change 4.
- **Risk**: Low.

#### Change 14: Fix-issue content and decision wording (from Variant B, with Variant C's read-only rule and no-loss phrase)

- **Source**:
  - Variant B, section 4, FR-008.
  - Variant C, section 4, FR-005 (the read-only rule and the "no loss observed at the measured rates" phrase).
- **Target**: FR-011 (replace).
- **Integration**: Replace FR-011 with:

  ```text
  - **FR-011 (REQ-1172002), A.** Record the decision by the iteration-4 rule. If B3 loses messages (L greater than 0), the decision is "file a fix issue": file one issue on `IronbellyOrg/IronClaude` whose body states that the fix stores no question text (ids and counts only, the #781 rule) and keeps the observer read-only, and gives the measured L, the production peak from FR-004, the longest gap between reads the observer can have (backoff up to 60 s, K-6, and longer during an Orca outage), and the fact that the read is one call with no paging (K-3), so a fix is likely an Orca-side or read-cadence change; `orca orchestration check --help` is re-read when filing. If B3 loses nothing, the decision is "no loss observed at the measured rates", the owner's explicit acceptance is recorded (FR-012), and the earlier burst-loss evidence is not repealed. If B1 or B2 loses any message, that is filed as its own high bug: loss at or below the window, which the rule does not cover.
  ```

- **Rationale**:
  - C-019 (B, 92%): "L, the real peak, the 60 s worst-case gap and the no-paging fact; add C's read-only rule".
  - C-018 went to A (owner confirmation on both branches), with the note "adopt C's no-loss phrase". The base's "no repeat, accept" therefore becomes C's wording.
  - The base's control-burst clause is kept and moved to B1 and B2.
- **Risk**: Low.

#### Change 15: One comment on #726 and one on #727 (from Variant B)

- **Source**: Variant B, section 4, FR-008, last bullet.
- **Target**: FR-012 (replace). Section 3, part 4, is edited in Change 18.
- **Integration**: Replace FR-012 with:

  ```text
  - **FR-012 (REQ-1172002), O/A.** Post one comment on #726 and one on #727 (same owner), each with the decision, the burst counts, the fix-issue link and the no-question-text rule; #726 needs it because a vote keyed by (Run id, message id) can be complete only if the retained list is complete. The owner confirms the recorded decision in chat, on either branch of FR-011, and the agent records the confirmation line. The release 1.105 handoff is not posted; it lives in the done section (FR-023).
  ```

- **Rationale**:
  - C-020 (B, 92%): "One comment on each issue keeps each issue's thread complete".
  - X-013 (B, 92%).
  - The owner confirmation on both branches is kept, because C-018 went to A.
- **Risk**: Low.

#### Change 16: Criterion (a) verdict, one row per sub-claim, naming tests, goldens and the age lines (from Variant B)

- **Source**: Variant B, sections 2 (OQ-6) and 4 (FR-009).
- **Target**: FR-013, the criterion (a) bullet (replace).
- **Integration**: Replace the criterion (a) bullet with:

  ```text
    - Criterion (a), "tokens, elapsed time, cost and subtotals are not shown as progress": one verdict per sub-claim, each naming the files read.

      | Sub-claim | Verdict | Evidence and files |
      |---|---|---|
      | Tokens | Met by absence: no token figure exists | the grep command and its zero result over `src/superclaude/cli/observe/view.py`, `render.py`, `export.py` and `parse.py` (the word "token" there is the `CountsToken` type and argv tokens) |
      | Subtotals and total spend | Met by absence | the same grep; the guide sentence of K-17 |
      | Cost, settled, policy frozen | Met: shown as unavailable (K-11) | `view.py:127-128`, `:1421-1423`, `:1427`; `tests/observe/test_view.py`, `tests/observe/test_render.py`, `tests/observe/golden_release1_surface.json` |
      | Elapsed time is not progress | Met if the live screen labels ages as ages (the owner's look, FR-017) and the code agrees | ages are shown only as ages of data or questions at `view.py:282,296,1176,1299`; a search for progress, percent, ETA and remaining in the same files finds no figure shown as progress; the guide sentence of K-17 |

      The guide sentence ("Elapsed time is not progress, and a missing cost is not zero cost") is cited by its words, not by line number alone: the issue points at line 138, and the sentence was at line 157 on 2026-12-10. The same holds for `view.py` line 128 (`NO_SOURCE_TOKEN`).
  ```

- **Rationale**:
  - C-021 (B, 92%): "'met by absence' per sub-claim, naming the grep, the tests and the goldens".
  - X-004 (B, 92%): the base already says "met by absence", so only the per-sub-claim form and the named tests are new.
  - C-022 (B, 75%): "Code lines for ages plus a search for progress words, with A's live look added".
  - The three test files were confirmed to exist on 2026-12-10.
- **Risk**: Low.

#### Change 17: Criterion (b) verdict walks every register row (from Variant B)

- **Source**: Variant B, section 4, FR-010.
- **Target**: FR-013, the criterion (b) bullet (replace).
- **Integration**: Replace the criterion (b) bullet with:

  ```text
    - Criterion (b), "uses confirmed source contracts and marks unsupported coverage", in three parts. (1) Read paths are fixed templates (K-1), and every other argv is refused before any call (K-2). (2) Walk every row of the UNVERIFIED table at `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:41-67` and the "Seen on probe Runs and the coordinator's own Run only" list (`:29-37`), and give each row one outcome: "confirmed by this run" (with the evidence line), "still unconfirmed and marked on screen" (with the on-screen wording, taken from the snapshot or the guide, never question text), or "unconfirmed and not marked" (a gap, FR-019). Items this run can confirm include `message.id` form and stability on real traffic, the non-consuming read (FR-007, FR-008), `--types question` server filtering, and the 100-row cap after the filter (FR-010). (3) The dispatch-id join: K-12, K-20, and this session's V-8 (FR-014).
  ```

- **Rationale**:
  - C-023 (B, 92%): "Walking every register row is what 'marks unsupported coverage' requires".
  - The base covered only the entries "touched by this run".
- **Risk**: Low.

#### Change 18: #1171 tick list goes in the done section, no #1171 comment (from Variant B)

- **Source**: Variant B, section 4, FR-015.
- **Target**:
  - FR-023: append a sentence after Change 33.
  - Section 3, part 4: one clause.
  - FR-020 and the section 7 table are carried in Change 7.
- **Integration**:
  - Append to FR-023:

    ```text
    The done section lists the #1171 carried-over items that can now be ticked, each with the record line that supports it; no comment is posted on #1171.
    ```

  - In section 3, part 4, replace "comments on #1172, #706, #726/#727 (same owner), #1171, plus new bug issues" with:

    ```text
    comments on #1172, #706, #726, #727 and, when FR-015 says so, #954, plus new bug issues
    ```

- **Rationale**: C-027 (B, 92%): "The done record lists what #1171 can tick, with no extra GitHub write (`issue-summary.md:62`)".
- **Risk**: Low.

#### Change 19: The release 1.105 handoff lives in the done section (from Variant B)

- **Source**: Variant B, sections 2 (OQ-5) and 4 (FR-015).
- **Target**:
  - Section 4, OQ 5 (replace the Decision cell).
  - FR-023: append a sentence after Change 18.
- **Integration**:
  - Replace the OQ 5 Decision cell with:

    ```text
    Leave it to #727. The done section (FR-023) names release 1.105 as #727's own step and lists each step of this run that a test could replace; no ticket is filed and no 1.105 comment is posted.
    ```

  - Append to FR-023:

    ```text
    The done section names release 1.105 of #727 as the owner of tests that replace the person-run check and lists each step of this run that a test could replace, as input for #727; no 1.105 ticket is filed and no separate 1.105 comment is posted (OQ 5).
    ```

- **Rationale**: C-028 (B, 92%): "`issue-summary.md:62` names the done record as the place for the #727 handoff".
- **Risk**: Low.

#### Change 20: Bounded load, a message cap and one observer process at a time (from Variant B)

- **Source**: Variant B, section 5, NFR-007.
- **Target**: A new NFR-008, carried in Change 21's table.
- **Integration**: The NFR-008 row of Change 21. The cap figure comes from Change 39 (INV-010).
- **Rationale**:
  - C-031 (B, 92%): "An explicit cap of 300 messages".
  - The figure is raised to 350 because the required phases alone total 312 (INV-010, Change 39). Keeping 300 would make the plan break its own cap.
- **Risk**: Low. It differs from B's number, and the reason is stated in Change 39.

#### Change 21: NFR section as a table with a "Maps to" column (from Variant B)

- **Source**: Variant B, section 5.
- **Target**: Section 6 (replace the whole bullet list with this table). This is the single source for NFR-001 to NFR-008.
- **Integration**: Replace section 6's body with:

  ```text
  | ID | Requirement | Maps to |
  |---|---|---|
  | NFR-001 | No question text anywhere (#781). No committed file, issue comment, log, tool transcript or kept temp file holds question text, subjects, option labels or payload bodies. Stdout of every questions read (section 2 correction, K-28) and of every `sweep run` (FR-014, K-26) goes to `/dev/null`. Leak checks: `grep -rc Q1172-SYNTHETIC-CANARY` over `.dev/issues/1172/evidence/` and over the comment and issue drafts returns 0 (the spec and brainstorm files name the canary by design and are not searched); `jq 'keys'` on the extract passes the FR-021 whitelist; send commands are quoted with the body shown as `<canary body>`. No screen text of a questions screen is saved, and PTY session logging is off during interactive checks. The sweep's `latest.json` and report hold question text (K-27): they stay local in the gitignored `<checkout>/.dev/sweeps/`, are read only with `jq` on named keys, and the record states this hazard (disclose and contain, not block). | REQ-1172001 to REQ-1172004 |
  | NFR-002 | Read-only observer. Only the K-1 template and the worker-list template reach Orca from the observer (K-2). All Orca writes are in the FR-002 write log, against test Runs only. | REQ-1172001, REQ-1172002 |
  | NFR-003 | Reproducible and dated. Every command is quoted verbatim, with send bodies shown as `<canary body>`, its UTC time, its exit code and its build (FR-001); every verdict names files; every count can be recomputed from the extract file or the record. | REQ-1172001, REQ-1172003 |
  | NFR-004 | Fork only. Every GitHub write uses `--repo IronbellyOrg/IronClaude` or a `repos/IronbellyOrg/IronClaude/...` path. No Orca `--issue` or `--pr` flag. The pull request is opened with `/sc:pr-submit --monitor 3`. | REQ-1172002, REQ-1172004 |
  | NFR-005 | Temp hygiene. The temp folder is created with mode 700 under `/tmp`, raw snapshots and sweep stderr are mode 600, and the folder is removed at the end; the record states the removal. | all |
  | NFR-006 | Interruption tolerance and completeness. The session may be cut by an Orca outage (one happened on 2026-12-09). Each phase writes its counts into the record before the next starts. Every table carries a completeness status (complete, partial, or SOURCE UNAVAILABLE from the snapshot `source.status`) and a reason. An observer restart starts a new retention epoch, and counts from different epochs are not added as one store. A partial attempt is kept, and its rerun is recorded as a separate phase, never stitched to it. Missing send ids, fenced calls and failed reads make a count incomplete, not zero. | REQ-1172001, REQ-1172003, REQ-1172004 |
  | NFR-007 | No product code change. The pull request changes only `.dev/issues/1172/`, `.dev/tasks/` (any task package for this work, always staged by the project rule), `.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/`, and, if a document gap is fixed, `docs/user-guide/observer.md`; `git diff --name-only origin/integration...HEAD` lists no other path. | REQ-1172003, constraints |
  | NFR-008 | Bounded load. At most the synthetic-message total named in the owner's go (FR-002), and never more than 350; one observer process at a time on any terminal (`docs/user-guide/observer.md:170`); per-call limits as built (`src/superclaude/cli/observe/adapter.py:57-63`). | REQ-1172001, REQ-1172002 |
  ```

- **Rationale**: S-005 (B, 75%): "The NFR table with a 'Maps to' column is the easiest to trace". The rows merge the edits of Changes 2 (NFR-003 build), 3 and 29 (NFR-001 sweep), 9 (NFR-001 leak checks), 20 and 39 (NFR-008), 31 (NFR-006), 33 (NFR-004) and 46 (NFR-007).
- **Risk**: Medium. The whole section is restructured and carries eight merged edits. Each base NFR sentence is either kept or replaced as listed.

#### Change 22: Acceptance per FR and NFR (from Variant B)

- **Source**: Variant B, section 7.
- **Target**: Section 8 (replace the whole table). This is the single source for acceptance.
- **Integration**: Replace section 8's table with:

  ```text
  | Req | Check | Pass when | Maps to |
  |---|---|---|---|
  | FR-001 | Read the record header | Start facts present; command prefix `uv run --project <checkout>`; import path inside the checkout; `command -v`, the version string and the line that the version does not identify the build; any PATH-build step named with its `rev` | REQ-1172001 |
  | FR-002 | Read the quoted go, the write-log summary and the action ledger | The go is quoted with its date and names the Run count, burst sizes, fresh message, message total and whether `reply` is allowed; every write is `run-create`, `send` or (if allowed) one `reply` against a test Run id; the ledger has four classes and no production write | REQ-1172001, constraints |
  | FR-003 | Read the terminal line and the read times | The test terminal id differs from the agent's and every coordinator's; every read of a Run ends before the next `run-create` | constraints |
  | FR-004 | Open the production section | Two dated reads at least 60 minutes apart, taken after FR-007 and FR-008; row counts, `windowFull`, peaks per 15 s and per hour, the new-id count (or "none arrived"); no production id in any committed file | REQ-1172001 |
  | FR-005 | Read the production counts | Sent and lost are "unknown"; read is a count; the line saying which counts meet REQ-1172001 | REQ-1172001 |
  | FR-006 | Open the steady table | The smoke-send method is named; 20 sends; a successful read between consecutive sends, or the gap recorded; attempted, accepted, failed and unresolved sends, S, R, read and lost; a completeness status | REQ-1172001 |
  | FR-007 | Open the fresh-question section | The id, the R0, R1 and R2 times and `inWindow` values; the owner's witness lines with the screen schedule | REQ-1172001 |
  | FR-008 | Read the consumption line | The id is present at R2, or a high bug is filed; `delivered_at` values at R0 to R2 and the stated limit of the guard | REQ-1172003 |
  | FR-009 | Look for R3 or a SKIPPED line | R3 recorded as "still listed open" (a documented limit), or skipped with a reason; `reply` used only if the go allowed it | REQ-1172001 (SHOULD) |
  | FR-010 | Open the burst table | Three bursts in three Runs; per burst S, R, L, unresolved sends, send times, `windowFull` and the parser-skip comparison; the label "post-burst worst case" | REQ-1172001, REQ-1172002 |
  | FR-011 | Compare the decision with B1 to B3 | The decision matches the rule ("file a fix issue", "no loss observed at the measured rates", or "not decided: burst check incomplete"); the fix issue holds the no-question-text and read-only rules, L, the peak, the 60 s gap and the no-paging fact | REQ-1172002 |
  | FR-012 | Open the #726 and #727 comments and the confirmation line | One comment on each issue; the owner's confirmation line recorded | REQ-1172002 |
  | FR-013 | Read the two verdicts | Four sub-claim rows, each with a verdict word, files, the grep command and its result, and the sweep producer files; a register walk that gives every row of `:41-67` and `:29-37` one outcome; every gap has a fix diff or an issue link | REQ-1172003 |
  | FR-014 | Read the #706 comment and the record's V-8 section | All step-4 counts present; Run counts of `scope.runs`, of the observer set and of both; at least one shared id joined; `--sweep-dir` on every joining read; sweep stdout sent to `/dev/null`; the scheduled-file conditions met, or the manual run used | REQ-1172004 |
  | FR-015 | Read the outcome table | One row selected; three field meanings kept apart; the rule and `NOTE_NO_CONTRACT` counts | REQ-1172004 |
  | FR-016 | Read the #706 comment | V-8 and sweep result present; #954 linked, whatever the row | REQ-1172004 |
  | FR-017 | Read the owner's check list | Durations, the five checks, the production session without `--questions`, and a severity with a reason for each finding | REQ-1172004 |
  | FR-018 | List the bug entries | Each high or medium finding has its own issue with the Change 30 content, and is listed on #1172 | REQ-1172004 |
  | FR-019 | Read the gap list | Each gap is fixed (diff shown) or linked to an issue | REQ-1172003 |
  | FR-020 | `ls .dev/issues/1172/evidence/`; open the #1172 comment | Exactly the two files; the comment has counts, verdicts, the decision, links and the permalink | REQ-1172001 to REQ-1172004 |
  | FR-021 | `jq 'keys'` on every object of the extract | Only whitelisted keys; no production id | REQ-1172001 |
  | FR-022 | Read the procedure | Numbered steps with commands, pass conditions, actors and named parameters | REQ-1172001 |
  | FR-023 | Read the done section | The done status, the met lines, the #1171 tick list, the 1.105 handoff list, and "nothing from #727 was built" | constraints |
  | NFR-001 | Run the leak checks | grep returns 0; keys pass; no raw sweep JSON or report in any record, comment or transcript | all |
  | NFR-002 | Read the write log | Only test Run ids appear | REQ-1172001, REQ-1172002 |
  | NFR-003 | Recompute the counts | Each number equals its source in the extract or the record | REQ-1172001 |
  | NFR-004 | The URLs of every issue, comment and PR | Each starts with `https://github.com/IronbellyOrg/IronClaude/`; the PR was opened by `/sc:pr-submit --monitor 3` | REQ-1172002, REQ-1172004 |
  | NFR-005 | Read the end of the record | The removal of the temp folder is stated | all |
  | NFR-006 | Scan every table | Each has a completeness status and a reason; reruns are separate phases | REQ-1172001 |
  | NFR-007 | `git diff --name-only origin/integration...HEAD` | Only the allowed paths | constraints |
  | NFR-008 | Count the sends in the write log | Sends are at most the total in the go, and at most 350; the screen schedule shows one observer process at a time | REQ-1172001 |
  ```

- **Rationale**: S-006 (B, 92%): "Acceptance per FR and NFR is finer than A's per REQ". The rows hold the acceptance consequences of every change in this plan.
- **Risk**: Medium. The whole section is replaced, and every row depends on the FR texts above.

#### Change 23: Evidence classes E1 to E3 and counting rules (from Variant B)

- **Source**: Variant B, section 3.
- **Target**: Section 3. Insert a new H3 at the end, after the "Reuse" paragraph of Change 7.
- **Integration**: Insert:

  ```text
  ### Evidence classes and counting rules

  | Class | Source | Orca writes | Used for |
  |---|---|---|---|
  | E1 production reads (FR-004, FR-005) | Two `--once --questions` reads of one busy production Run, from the terminal that holds it | None | Real rate, peak per interval, whether the read window fills |
  | E2 test-Run steady phase and bursts (FR-006, FR-010) | Throwaway test Runs, synthetic canary messages, `--once` reads | Yes, test Runs only | Sent, read and lost under steady and burst load |
  | E3 fresh question (FR-007 to FR-009) | The steady Run, one message, reads R0 to R2 (R3 optional) | Yes, one message, plus an optional `reply` | Survival across a read |

  Counting rules (by id, never by text):

  - Peak rate: bucket the snapshot `createdAt` values into 15 s intervals and into hours; one read holds the Run's history up to 100 rows.
  - E1 has no sender list, so production sent and lost are "unknown" (FR-005).
  ```

- **Rationale**: S-008 (B, 92%): "Evidence classes E1 to E3, with counting rules, separate the write-carrying classes from real traffic". C's steady phase in the test Run (Change 27) is folded into E2. The test-Run accounting rules are added by Change 28.
- **Risk**: Low. The section is additive.

#### Change 24: Debt found while specifying (from Variant B)

- **Source**: Variant B, section 8.
- **Target**: A new section 9, inserted after section 8. Base sections 9 to 12 are renumbered 10 to 13.
- **Integration**: Insert:

  ```text
  ## 9. Debt found while specifying

  | Item | Disposition |
  |---|---|
  | The issue cites a guide line by number, and that number moved (138 to 157) | The verdict cites the sentence, not the number (FR-013) |
  | "Could not determine" is one phrase for three sweep fields | Kept apart in the verdict (FR-015); a wording gap, if found, is a document fix (FR-019) |
  | No test asserts that no token or spend figure exists | Not added here; the goldens already pin the three unavailable tokens; named in the done section as input for #727 release 1.105 |
  | `windowFull` also fires when exactly 100 rows come back with none lost (K-5) | Shown by burst B2; recorded as a known false alarm, not a bug |
  | The plain-text record lists a subject per question while the snapshot does not (K-28) | Record stdout is never kept (section 2 correction); whether the record should drop the subject is a note for the #781 owner in the done section, not filed |
  | `view.py` and `render.py` are large | No change; out of scope |
  ```

- **Rationale**: S-009 (B, 92%): "The debt table gives each found item a disposition".
- **Risk**: Low. The new section shifts the numbers of the later sections, and the base has no internal references to sections 9 to 12.

#### Change 25: Numbered risks R-n, with B's extra risks (from Variant B)

- **Source**: Variant B, section 9 (R-1 to R-10).
- **Target**: Base section 9 Risks (replace the whole table). This is the single source.
- **Integration**: Replace the table with:

  ```text
  | ID | Risk | Effect | Mitigation |
  |---|---|---|---|
  | R-1 | `check --all` consumes on read (K-22, unverified) | The fresh question vanishes; real counts undercount | FR-008 detects it on the steady Run first; production reads start only after FR-007 and FR-008 pass |
  | R-2 | `run-create` is run in the wrong terminal | A worker or coordinator terminal is rebound | FR-003 forbids it; the record shows the test terminal id |
  | R-3 | The test terminal cannot both send to and read its Run, or `run-create` does not bind (one sample, 2026-11-11, K-23) | Test phases cannot read their Run | The first read of every new Run expects an empty OK state, not `consumer_fenced` (FR-010); the finding is recorded either way |
  | R-4 | `send --type question` is accepted, but the message shape differs from a worker question | The burst result might not match real questions | The burst result depends on the read cap, not the shape; the record states this limit |
  | R-5 | The production Run is quiet in the 60-minute gap | Real counts near zero; the decision is weakly grounded | Choose the busiest Run from a worker-list read; the whole-history peak stands as "observed-sample peak"; state the observed rate honestly |
  | R-6 | Question text leaks through record or screen output, sweep stdout, scrollback logs or comment drafts | The #781 rule is broken | The section 2 capture and the FR-014 sweep output go to `/dev/null`; canary grep; `jq` on named keys; logging off (NFR-001) |
  | R-7 | An Orca outage mid-session | Partial evidence | NFR-006 completeness status and separate rerun phases |
  | R-8 | Sweep detail is cut (`bound_reached`) | Fewer reason strings | Record the flag; rerun with fewer `--run` values |
  | R-9 | `send` rate limiting stretches a burst past one interval | The burst does not test the live 15 s window | Read only after all sends finish; record the send times; label "post-burst worst case" (FR-010) |
  | R-10 | The state of #954 is unknown (UNVERIFIED) | Wrong link target | Read its state before linking; if it is closed, cite it and file only a new cause |
  | R-11 | The PATH `superclaude` differs from the checkout build (K-29) | Verdicts cite files at a SHA that did not run | FR-001 build identity |
  | R-12 | The sweep reads a different Run population than the observer (K-25) | A false join failure or a false "not reproduced" | FR-014 sweep scope |
  | R-13 | A gap fix grows beyond a document line | A product code change | FR-019 and the NFR-007 limit; otherwise filed |
  ```

- **Rationale**: S-011 (B, 92%): "Ten numbered risks with mitigations". The base's eight rows are kept, and their mitigations are updated for Changes 6, 10, 11 and 31. Added rows:
  - B's R-2 (smoke read), R-4 (message shape) and R-9 (gap fix).
  - Two rows for the HIGH invariants.
  - B's R-8 (scheduled versus manual wording) is not added, because X-003 went to A.
- **Risk**: Low.

### Group 4: Points won by Variant C

#### Change 26: Production sent and lost are "unknown" (from Variant C)

- **Source**: Variant C, section 4, FR-002 (last two sentences).
- **Target**: FR-005 (replace).
- **Integration**: Replace FR-005 with:

  ```text
  - **FR-005 (REQ-1172001), A.** Production "sent" and "lost" are recorded as "unknown": there is no sender-side id count on a production Run, and `windowFull` false rules out truncation inside one read but not a consuming read or a missed read. The record states production "read" as a count of distinct ids, together with the number of reads with `windowFull` true, and never presents a production sent or lost number.
  ```

- **Rationale**:
  - C-007 (C, 92%): "Without a sender-side count, production sent and lost are 'unknown'".
  - X-005 (C, 92%): "`windowFull` false does not rule out a consuming read or a missed read".
  - It removes the base's "lost: 0" overclaim (INV-023).
- **Risk**: Low.

#### Change 27: Steady phase, with a successful read between consecutive sends (from Variant C)

- **Source**: Variant C, section 4, FR-003, first sentence.
- **Target**: FR-006 (replace).
- **Integration**: Replace FR-006 with:

  ```text
  - **FR-006 (REQ-1172001), A.** Steady phase, in the steady Run (the first test Run): send 20 questions, one every 30 s, while the snapshot loop of section 3 runs every 15 s, so that at least one successful read falls between consecutive sends. A send with no successful read since the previous send is recorded, and the phase's completeness status says so (NFR-006). Sent, read and lost follow the counting rules of section 3, keyed by Run id and message id.
  ```

- **Rationale**: C-008 (C, 92%): "the invariant of a successful read between sends survives outages; A's 30 s schedule is the way to meet it".
- **Risk**: Low.

#### Change 28: Loss accounting by (Run id, message id), with unresolved sends (from Variant C)

- **Source**: Variant C, section 4, FR-002.
- **Target**: Section 3, the "Evidence classes and counting rules" list from Change 23. Append these bullets.
- **Integration**: Append:

  ```text
  - Accounting for E2 and E3 is keyed by (Run id, message id). S is the set of accepted sends with a confirmed message id (or the FR-006 fallback); R is the set of distinct ids in the phase's snapshots, including its drain reads; read is the size of S ∩ R; lost is the number of ids in S missing from R after the stated drain reads.
  - Attempted, accepted, failed and unresolved sends, duplicate observations and unmatched source ids are recorded separately. A send without an accepted id is unresolved: it is neither sent nor lost.
  - Sent = read + lost is enforced only for phases with complete reconciliation (NFR-006).
  ```

- **Rationale**:
  - C-011 (C, 92%): "Accepted-id intersection, unresolved sends, and reconciliation only on complete phases".
  - A-009 (C, 92%): "The unresolved-send category handles the unverified send-id precondition".
  - It replaces the base FR-006 rule "Sent = `send` calls that exited 0 ... lost = sent minus read". Exit-code counting comes back only as the INV-009 fallback (Change 38).
- **Risk**: Low.

#### Change 29: Sweep privacy, disclose and contain (from Variant C)

- **Source**: Variant C, section 5, NFR-002 (the S21 and S22 facts). The remedy is the one the debate chose, not C's block.
- **Target**:
  - FR-014: append a paragraph after Change 3's paragraph.
  - The NFR-001 sentence is carried in Change 21, and fact K-27 in Change 5.
- **Integration**: Append to FR-014:

  ```text
    Sweep privacy (disclose and contain). The sweep's `latest.json` and report hold question text (K-27). Before the first sweep, the agent records the output of `git check-ignore <checkout>/.dev/sweeps/latest.json` and the names (only) of the files that `sweep run` writes under `<checkout>/.dev/sweeps/`; the files stay local and gitignored, are read only through the `jq` keys of the sweep-output paragraph, and the record states the hazard. The sweep is not blocked for this reason.
  ```

- **Rationale**:
  - C-014 (C, 92%): "Fact verified (`report.py:8-11`); remedy: keep the output local and gitignored, extract counts only, and record the hazard rather than block".
  - X-012 (tie, 75%): "the right remedy is disclose-and-contain".
- **Risk**: Low.

#### Change 30: Severity definitions and defect-issue content (from Variant C)

- **Source**: Variant C, section 4, FR-009.
- **Target**:
  - FR-017: replace its last sentence.
  - FR-018: append a sentence.
- **Integration**:
  - In FR-017, replace "Each finding gets a severity (high, medium, low) with a one-line reason." with:

    ```text
    Each finding gets a severity with a one-line reason: high is a production safety violation or a disclosure; medium is lost questions or a misleading reading that affects supervision; low is anything else, which stays in the record and is never hidden inside a passing verdict.
    ```

  - Append to FR-018:

    ```text
    Each issue holds the revision, the UTC time, safe reproduction commands, the expected and observed result, the affected requirement, text-free evidence (counts and ids), a concrete regression expectation, and whether the defect was seen once or repeated; when an issue for the same defect already exists, it is linked instead of filing a duplicate.
    ```

- **Rationale**: C-025 (C, 92%, changed from B): "expected versus observed, revision, seen once or repeated, and a regression expectation make defect issues actionable".
- **Risk**: Low.

#### Change 31: Completeness status, retention epochs and separate rerun phases (from Variant C)

- **Source**: Variant C, sections 4 (FR-003, last sentence) and 5 (NFR-003).
- **Target**: NFR-006, carried in Change 21.
- **Integration**: The NFR-006 row of Change 21. It replaces the base's "Each phase writes its counts into the evidence file ... a phase is rerun whole, never stitched". The base's no-stitching rule is kept inside the new text.
- **Rationale**:
  - C-030 (C, 92%): "Completeness status per table, retention epochs, and partial attempts kept".
  - INV-025's consensus adds SOURCE UNAVAILABLE from `source.status`.
- **Risk**: Low.

#### Change 32: Action ledger by write class (from Variant C)

- **Source**: Variant C, section 5, NFR-001.
- **Target**: FR-002: append a sentence after Change 8.
- **Integration**: Append to FR-002:

  ```text
  The record carries an action ledger, built from the write log, that groups every action into four classes: source reads, local evidence writes, issue writes, and test-Run-only Orca writes. Any unexpected production write stops the session and is a high finding.
  ```

- **Rationale**: C-032 (C, 92%): "An action ledger by write class; A's write log is its mechanical source".
- **Risk**: Low.

#### Change 33: Three-way done status, and the PR opened with `/sc:pr-submit --monitor 3` (from Variant C, keeping Variant B's PR command)

- **Source**:
  - Variant C, section 6 (the done status).
  - Variant B, section 5, NFR-004 (the PR command).
- **Target**:
  - FR-023 (replace).
  - The NFR-004 sentence is carried in Change 21.
- **Integration**: Replace FR-023 with:

  ```text
  - **FR-023 (constraint), A.** The record ends with a done section that states: the done status, which is one of "completed", "completed with filed defects" or "blocked" (a filed blocker never stands in for a missing measurement or a missing sweep); which acceptance lines of section 8 are met, and where; and that nothing from #727 was built.
  ```

  Changes 18 and 19 append their sentences after this text.
- **Rationale**: C-033 (C, 92%): "The three-way done status, keeping B's `/sc:pr-submit --monitor 3`".
- **Risk**: Low.

### Group 5: UNADDRESSED MEDIUM invariants closed by one sentence

Each entry below is marked **[UNADDRESSED MEDIUM invariant, closed by one sentence]**. The sentence is the text to insert. All 13 MEDIUM findings (INV-005 to INV-017) could be closed this way.

#### Change 34: INV-005, what the ordering guard can see [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-005. Fact: `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:51`, re-read 2026-12-10: `delivered_at` stayed null even after a consuming read.
- **Target**: FR-008. Append a sentence.
- **Integration**: Append:

  ```text
  At R0, R1 and R2 the agent also takes `delivered_at` for the fresh id from a read-only `orca orchestration check --all --types question --run <steady Run> --json` in the test terminal, using `jq` on that one field (no text printed); a value that turns non-null after an observer read is filed as a high bug, and because `delivered_at` stayed null even after a consuming read on probe Runs (`unverified-register.md:51`), the record states that the guard covers what `check --all` returns and does not prove that the coordinator's own delivery path is undisturbed.
  ```

- **Rationale**: The guard was adopted (INV-022), but `check --all` returns delivered rows too. The sentence records the one extra signal there is and states the limit honestly.
- **Risk**: Low.

#### Change 35: INV-006, the owner's screen and the `--once` reads never run at the same time [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-006. Variant C's Round 2 E2 asked for an instrument schedule.
- **Target**: FR-007. Replace the sentence "In parallel the owner watches the interactive screen on the test terminal and confirms the question showed before and after a read."
- **Integration**: Replace it with:

  ```text
  The owner watches the interactive screen on the test terminal and confirms that the question showed before and after a read, but the screen and the agent's `--once` reads never run at the same time: the owner opens the screen after R1, closes it before R2 and opens it again after R2 (and in FR-010 opens it only after each post-burst read), and the record gives this schedule with times.
  ```

- **Rationale**: Only the terminal that holds the Run may read it, and the guide says to run one observer (NFR-008). C-012 and X-008, which A won, are kept: `--once` reads stay the source truth and the screen stays the person's view.
- **Risk**: Low.

#### Change 36: INV-007, finish a Run's reads before the next `run-create` [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-007.
- **Target**: FR-003. Append a sentence.
- **Integration**: Append:

  ```text
  Every read of a Run, including drain and rerun reads, is finished before the next `run-create` in the test terminal, because each `run-create` moves the terminal's binding and earlier Runs are then refused (`consumer_fenced`, K-22); a phase whose Run is no longer bound is rerun in a new Run, not read again.
  ```

- **Rationale**: Change 11 makes one Run per burst, so the binding moves three times. Neither the observer nor the approved write set may use `run-use`.
- **Risk**: Low.

#### Change 37: INV-008, rows skipped by the parser are not cap loss [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-008.
- **Target**: FR-010. Append a sentence.
- **Integration**: Append:

  ```text
  Before a burst's L is put down to the 100-row cap, the row count of a read-only `orca orchestration check --all --types question --run <burst Run> --json`, taken right after the post-burst read and counted with `jq length` (no text printed), is compared with the snapshot item count, and any difference is recorded as "rows skipped by the parser", not as cap loss.
  ```

- **Rationale**: The skip notes go only to the record text, which Change 6 sends to `/dev/null`. The snapshot has no field for them.
- **Risk**: Low.

#### Change 38: INV-009, a smoke send decides the counting method [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-009.
- **Target**: FR-006. Append a sentence.
- **Integration**: Append:

  ```text
  Before the steady phase, one smoke send into the steady Run decides the counting method and is not counted in any phase: if `send` prints the new message id, S is the set of returned ids; if it does not, S is the count of `send` calls that exited 0 in that dedicated Run, matched against the distinct read ids, and the record names the method used for every phase.
  ```

- **Rationale**: Without this, a `send` that prints no id leaves every phase "unresolved", and REQ-1172001 has no sent or lost number. The fallback is valid only in a dedicated Run that nothing else writes to.
- **Risk**: Low.

#### Change 39: INV-010, the message total in the go covers every phase [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-010.
- **Target**:
  - FR-002: append a sentence after Change 32.
  - The NFR-008 cap of 350 is carried in Change 21.
- **Integration**: Append to FR-002:

  ```text
  The total in the go is the sum of the planned phases plus a reserve: with the default sizes, 1 smoke send, 20 steady, 1 fresh and bursts of 60, 100 and 130 make 312, and the go names a total of at most 350; a send beyond the total in the go is a write outside the go, which stops the session, and a rerun that would pass it needs a new go.
  ```

- **Rationale**: B's 300 cap (C-031) sat below its own 310 phases. Raising the cap to 350 with a named reserve keeps C-031's "explicit cap" and C-032's stop rule consistent.
- **Risk**: Medium. It changes the number of a point B won. The change is limited to a 50-message increase, and the go still bounds the total.

#### Change 40: INV-011, a V-8 of "0 of 0" is not a result [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-011. The sentence is B's Round 2.6 wording, already inside Change 1.
- **Target**: FR-014, Change 1's paragraph. No separate edit. The executor confirms that this sentence is present:

  ```text
  A "matched 0 of 0" row is not a V-8 result: at least one shared id must join.
  ```

- **Rationale**: Variant C's "at least one shared id must join" (C-015 approach) had not been adopted. The acceptance row for FR-014 (Change 22) checks it.
- **Risk**: Low.

#### Change 41: INV-012, when a scheduled `latest.json` counts as this session's sweep [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-012.
- **Target**: FR-014. Append a sentence after Change 29's paragraph. It defines the "conditions below" that step 2 refers to.
- **Integration**: Append:

  ```text
    A scheduled sweep's `latest.json` counts as the session's sweep only if its report time (from the JSON, else the file modification time) falls after the step-1 snapshot of this session, it was written to `<checkout>/.dev/sweeps/`, and its `scope.runs` covers every production Run of step 1; otherwise the manual sweep of step 2 runs.
  ```

- **Rationale**: The base's hybrid "one real sweep" (C-013 and X-003, which A won) had no freshness threshold and no scope or folder check.
- **Risk**: Low.

#### Change 42: INV-013, the production interactive session does not occupy the coordinator's terminal [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-013.
- **Target**: FR-017. Append a sentence before the severity sentence of Change 30.
- **Integration**: Insert:

  ```text
  On the production Run the interactive session runs without `--questions` (worker list and sweep join only, no Run binding needed, so the coordinator's terminal is not occupied), and only after FR-007 and FR-008 have passed; the question-screen checks (the window-full notice and question text on screen) are made on the test Runs.
  ```

  In the same FR, replace "on the test Run during FR-007 and FR-010" with "on the test Runs during FR-007 and FR-010".
- **Rationale**: C-026, which A won, keeps timed use on both Runs and the five checks. The sentence assigns each check to a Run that can carry it without binding a production terminal.
- **Risk**: Medium. It narrows how the base runs the production interactive check: no question screen on production.

#### Change 43: INV-014, which counts meet REQ-1172001 [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-014.
- **Target**: FR-005. Append a sentence after Change 26.
- **Integration**: Append:

  ```text
  The record says in one line that the sent, read and lost figures that meet REQ-1172001 come from the test-Run phases (FR-006, FR-007, FR-010), while production sent and lost are "unknown", and the owner's chat confirmation in FR-012 also confirms that reading.
  ```

- **Rationale**: After Change 26 the only numeric sent and lost figures are synthetic. A literal reading of "real-traffic run" needs the owner to accept that.
- **Risk**: Low.

#### Change 44: INV-015, the decision when no over-cap burst completes [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-015.
- **Target**: FR-011. Append a sentence after Change 14.
- **Integration**: Append:

  ```text
  If no over-cap burst completes (unresolved sends, an Orca outage or the message total of FR-002), the decision recorded is "not decided: burst check incomplete", with the reason, the done status is "blocked" (FR-023), and the owner is asked in chat whether to rerun.
  ```

- **Rationale**: C-033 says a blocker never stands in for a measurement. The two branches of FR-011 had no outcome for an incomplete burst.
- **Risk**: Low.

#### Change 45: INV-016, the "met by absence" search covers the sweep text producers [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-016.
- **Target**: FR-013, criterion (a). Append a sentence after Change 16's table paragraph.
- **Integration**: Append:

  ```text
      The token, subtotal and progress-word searches also cover `src/superclaude/cli/observe/sweepfile.py` and the files under `src/superclaude/cli/sweep/` that produce the summary, recommendation and evidence text shown in a row's detail when `JOIN_ENABLED` is true (K-12), and the verdict names them.
  ```

- **Rationale**: With the join on, row detail shows text that the sweep produced. Those producers sat outside the searched files.
- **Risk**: Low.

#### Change 46: INV-017, the PR path list allows `.dev/tasks/` and the brainstorm folder [UNADDRESSED MEDIUM invariant, closed by one sentence]

- **Source**: `invariant-probe.md` INV-017. Project `CLAUDE.md`: "`.dev/tasks/` Is Always Staged".
- **Target**: NFR-007, carried in Change 21.
- **Integration**: The NFR-007 row of Change 21. That row is the sentence.
- **Rationale**: The base's two-path list (C-024 and X-011, which A won) would fail its own `git diff --name-only` check, or would push the implementer to leave `.dev/tasks/` unstaged. The named-path rule that A won is kept and extended.
- **Risk**: Low.

### Group 6: Base housekeeping forced by the changes above

#### Change 47: Fix stale references and name the steady Run (base defects)

- **Source**: `base-selection.md` (DC section: 4 references that do not resolve). Variant B resolves all 91 of its references.
- **Target**: Section 2, FR-007, base section 11.
- **Integration**:
  - **Section 2**, first "Correction to the seed brief" paragraph: replace "(FR-014)" with "(FR-015)".
  - **FR-007**: replace "On the test Run:" with:

    ```text
    On the steady Run, after the steady phase and while it holds fewer than 100 questions:
    ```

  - **Base section 11** (UNVERIFIED items):
    - In the first bullet, replace "(FR-006)" with "(the FR-006 smoke send settles it)".
    - Append the bullet:

      ```text
      - Whether a `check --all` read ever sets `delivered_at`, and what `delivered_at` means (FR-008; `unverified-register.md:51`).
      ```

  - The other three references that do not resolve (section 3, "section 6", "FR-016" and "FR-017") disappear with Change 7's rewrite of section 3.
- **Rationale**: The base's DC score was 0.953 because of these 4 references. With one Run per burst (Change 11), "the test Run" in FR-007 is ambiguous. INV-027's consensus puts the fresh question in the steady Run, below the cap.
- **Risk**: Low.

#### Change 48: Traceability table (base section 12)

- **Source**: The base, section 12, updated for Changes 7, 11, 20 and 21.
- **Target**: Base section 12 (replace the table). It is renumbered 13 by Change 24.
- **Integration**: Replace the table with:

  ```text
  | REQ | Requirements |
  |---|---|
  | REQ-1172001 | FR-001 to FR-007, FR-009, FR-010, FR-020 to FR-022, NFR-001, NFR-003, NFR-005, NFR-006, NFR-008 |
  | REQ-1172002 | FR-010, FR-011, FR-012, NFR-002, NFR-004, NFR-008 |
  | REQ-1172003 | FR-008, FR-013, FR-019, NFR-003, NFR-006 |
  | REQ-1172004 | FR-014 to FR-018, NFR-004, NFR-006 |
  | Constraints | FR-002, FR-003, FR-023, NFR-001 to NFR-008 |
  | Reuse | FR-022 (procedure with named parameters) |
  ```

- **Rationale**: S-010 is a tie, so the table form is kept. Its content must follow the new FR-021 and FR-022 and the new NFR-008.
- **Risk**: Low.

## Coverage of every point won by Variant B or Variant C

Every one of the 44 points won by B or C is carried by at least one change. Where the base already matched the winner's position, the table says so.

| Point | Winner (confidence) | Change(s) | Note |
|---|---|---|---|
| S-005 | B (75%) | 21 | |
| S-006 | B (92%) | 22 | |
| S-008 | B (92%) | 23, 28 | |
| S-009 | B (92%) | 24 | |
| S-011 | B (92%) | 25 | |
| C-001 | B (92%) | 7 | Extended with C's sender-id sets in FR-021 |
| C-002 | B (92%) | 7, 10, 1 | |
| C-003 | B (92%) | 6 | |
| C-004 | B (92%) | 8 | A's FR-003 is kept |
| C-005 | B (92%) | 9, 21 | |
| C-006 | B (92%) | 10 | |
| C-009 | B (92%) | 11, 8 | The go names the number of Runs |
| C-010 | B (92%) | 11 | |
| C-015 | B (75%) | 12 | With C's conflicting ids and `--sweep-dir` |
| C-016 | B (92%) | 13 | |
| C-017 | B (92%) | 13, 4 | |
| C-019 | B (92%) | 14 | With C's read-only rule |
| C-020 | B (92%) | 15 | |
| C-021 | B (92%) | 16 | |
| C-022 | B (75%) | 16 | With A's live look |
| C-023 | B (92%) | 17 | |
| C-027 | B (92%) | 18 | |
| C-028 | B (92%) | 19 | |
| C-029 | B (75%) | 7 | |
| C-031 | B (92%) | 20, 39 | The cap is 350, not 300 (INV-010) |
| X-001 | B (92%) | 5, 6 | |
| X-004 | B (92%) | 16 | The base already says "met by absence"; only the per-sub-claim form is new |
| X-007 | B (92%) | 11 | |
| X-009 | B (92%) | 11 | |
| X-013 | B (92%) | 15 | |
| X-014 | B (92%) | 8 | |
| A-003 | B (92%) | 6, 7 | |
| A-005 | B (75%) | 12 | |
| A-007 | B (92%) | 13 | |
| C-007 | C (92%) | 26 | |
| C-008 | C (92%) | 27 | |
| C-011 | C (92%) | 28 | |
| C-014 | C (92%) | 29, 3 | Disclose and contain, not block |
| C-025 | C (92%) | 30 | |
| C-030 | C (92%) | 31 | |
| C-032 | C (92%) | 32 | |
| C-033 | C (92%) | 33 | |
| X-005 | C (92%) | 26 | |
| A-009 | C (92%) | 28, 38 | |

Invariant coverage:

| Invariants | Change(s) |
|---|---|
| HIGH: INV-001, INV-002, INV-003, INV-004 | 1, 2, 3, 4 |
| MEDIUM: INV-005 to INV-017 | 34 to 46, all closed by one sentence |
| LOW: INV-018, INV-032, INV-033 | Not required; INV-033 is closed in passing, because Change 12 records odd-form ids as a count |

## Base weaknesses

| # | Base weakness | Better variant | Fix |
|---|---|---|---|
| 1 | The section 2 correction and K-8 say the record text holds no question text; each record line carries the subject (X-001, INV-020) | B (C agrees) | Changes 5, 6 |
| 2 | FR-014 runs `sweep run` with no stdout redirect, so ask text reaches the transcript (INV-003) | None in full; the Round 2.6 wording | Change 3 |
| 3 | FR-014's "`--run` for each Run in the session" includes test Runs, and the sweep population is undefined (INV-001) | None in full; the Round 2.6 wording | Change 1 |
| 4 | The version string cannot tell the checkout from the PATH tool install (INV-002) | None | Change 2 |
| 5 | Internal contradiction: the FR-009 `reply` against the write set "only `run-create` and `send`" | B (a `reply` needs its own mention in the go) | Change 8 |
| 6 | Internal contradiction: the 90 "under-cap control" lands on about 21 rows in the one shared test Run | B (a fresh Run per burst) | Change 11 |
| 7 | Production "lost: 0" when no read was full is an overclaim (X-005) | C | Change 26 |
| 8 | No owner go before Orca writes (C-004) | B | Change 8 |
| 9 | Four references that do not resolve (DC 0.953) | B (all references resolve) | Changes 7, 47 |
| 10 | Scaffolding nobody asked for: a `schemaVersion` JSON and a second runbook file (C-029) | B | Change 7 |
| 11 | The canary grep "over committed files" would hit this spec, the brainstorm folder that the PR carries, and the send commands that NFR-003 quotes verbatim. This was found while writing the plan | None | Changes 9, 21 (grep scope, `<canary body>` in quoted commands) |
| 12 | No probability or likelihood per risk (Risk Coverage 4/5) | None (B and C also lack it) | Not fixed: no variant offers it, and inventing likelihoods is outside a merge |

## Changes NOT Being Made (with rationale)

Points the base won (12). The base text stays, apart from the small edits the table names.

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-002 | B puts its facts at the end (section 11); C uses a reference list S1 to S22 | A, 75%: facts K-1 to K-24 at the top, with file:line and cited by id in each FR, give one place to maintain them. Change 5 adds K-25 to K-30 in the same table |
| S-004 | B and C have no actor tags | A, 92%: the binding text assigns acts to "the owner of this story", and the O, A and O/A tags make X-006 and X-014 checkable. The new FRs keep the tags |
| S-007 | B has no "Never kept" column; C has no table | A, 92%: the "Never kept" column makes deletion an explicit boundary. The table's content is updated in Change 7 |
| C-012 | B: three `--once` reads, with the person's look optional; C: the person's witness only | A, 92%: a fresh-store `--once` R0, R1 and R2 plus the owner's witness are both re-checkable and "shown". Change 35 only sets the screen schedule |
| C-013 | B: manual sweep only; C: scheduled sweep only, otherwise a blocker | A, 75%: "one real sweep" is the decided text, and the hybrid meets both readings. Change 41 adds the freshness and scope conditions |
| C-018 | B: decision by rule, with no owner step | A, 92%: an owner confirmation line on both branches. C's no-loss phrase is adopted in Change 14, as the scoring note asks |
| C-024 | B: one test assertion allowed | A, 92%: an exact path list can be checked mechanically. Change 46 extends the list for INV-017 |
| C-026 | B: `--once --width N` captures, with interactive use optional; C: a person watches throughout | A, 92%: timed interactive use on both Runs with five named checks matches "a person uses the dashboard". Change 42 drops `--questions` on production only |
| X-002 | B marks the `run-create` and `send` route UNVERIFIED (U1, U3) | A, 92%: `t17-sample.md` records the route working on 2026-11-11. Risk R-3 (Change 25) keeps the smoke read |
| X-003 | B: manual only; C: scheduled only | A, 75%: the decided text outranks the context note, and C's reading blocks by design |
| X-008 | C: one observer process kept running | A, 92%: `--once` is the source truth with no retention, and the running screen is the person's view |
| X-011 | B: a test-file edit is allowed in the PR | A, 92%: a PR of documents only, with named paths; test assertions belong to #727 release 1.105 |

Ties (11). There is no superior approach, so the base stays unless another change touches the point.

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001 | B: two header lines; C: no front matter | Tie, 92%: the header format does not change what is built. A's YAML front matter stays |
| S-003 | C: prose D1 to D6 | Tie, 92%: all six questions are answered with reasons either way. A's OQ table stays, and Changes 1, 7, 8, 11 and 19 edit its cells |
| S-010 | C: "Maps to" lines and a gate table | Tie, 92%: either form works. A's table stays, with its content updated in Change 48 |
| X-006 | B: the person's look is optional | Tie, 92%: A already keeps both the witness and the mechanical evidence |
| X-010 | B: no owner step on the no-loss branch | Tie, 92%: A already requires the owner's decision. Change 14 adopts C's wording |
| X-012 | C: block the sweep until a text-free route exists | Tie, 75%: the remedy is disclose and contain, applied by Changes 3 and 29; C's block is not adopted |
| A-001 | No variant settles which end the cap drops, or what happens to leftover test Runs | Tie, 92%: no change. The LOW finding INV-018 (leftover Runs) is outside this plan's scope |
| A-002 | B: two reads; A: ordering guard | Tie, 75%: both are taken (Change 10 and the guard kept in FR-004). There is no other edit |
| A-004 | All three agree on the single read with no paging | Tie, 92%: no change |
| A-006 | No variant gates GitHub writes one by one | Tie, 92%: no change. The LOW finding INV-032 is not addressed |
| A-008 | B: record `command -v` and the version | Tie, 92%: superseded by INV-002 (Change 2), which goes further than either |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | The V-8 population is wrong, and the join looks broken or "not reproduced" is false | Remove the "Sweep scope" paragraph and restore the OQ 4 clause |
| 2 | Low | Preflight lines missing; the build is ambiguous | Restore the base FR-001 |
| 3 | Low | Ask text in the transcript | Remove the "Sweep output" paragraph |
| 4 | Low | The binding #954 line is broken in two outcomes | Restore the base FR-016 |
| 5 | Low | Citations in other changes do not resolve | Remove K-25 to K-30 and restore K-8 |
| 6 | Medium | Every read step keeps or leaks subjects; Changes 10 to 12 lose their capture form | Restore the base section 2 paragraph and section 3 part 1 |
| 7 | Medium | The committed-file set, the section 7 table and the FR-020 to FR-022 acceptance rows disagree | Restore the base FR-020 to FR-022, section 3 part 3, the "Extension points" paragraph and section 7 |
| 8 | Medium | Test writes start without the owner; the FR-009 contradiction comes back | Restore the base FR-002, section 3 part 2, OQ 3 and FR-009 |
| 9 | Low | The leak check fails on the spec itself | Restore the base sentence |
| 10 | Medium | Production load or rate evidence differs from the base plan | Restore the base FR-004 |
| 11 | Medium | Burst evidence and the FR-011 control clause disagree | Restore the base OQ 2 and FR-010 |
| 12 | Medium | FR-014 loses its order, or Changes 1, 3, 29 and 41 have no anchor | Restore the base FR-014 |
| 13 | Low | The three fields get mixed up | Restore the base FR-015 |
| 14 | Low | The fix issue lacks context | Restore the base FR-011 |
| 15 | Low | One comment instead of two | Restore the base FR-012 |
| 16 | Low | The verdict is less specific | Restore the base criterion (a) bullet |
| 17 | Low | The register walk is partial | Restore the base criterion (b) bullet |
| 18 | Low | An extra #1171 comment | Remove the sentence |
| 19 | Low | The 1.105 handoff goes to the wrong place | Restore the base OQ 5 |
| 20 | Low | No load bound | Remove the NFR-008 row |
| 21 | Medium | NFR text lost or duplicated | Restore the base section 6 bullets, then apply the per-change sentences |
| 22 | Medium | Acceptance no longer matches the FRs | Restore the base section 8 table |
| 23 | Low | Additive; no conflicts | Remove the inserted H3 |
| 24 | Low | Additive; section numbers shift | Remove the inserted section 9 |
| 25 | Low | Risk rows out of date | Restore the base risk table |
| 26 | Low | The "lost: 0" overclaim comes back | Restore the base FR-005 |
| 27 | Low | No guarantee of a read between sends | Restore the base FR-006 |
| 28 | Low | Loss is counted by exit code only | Remove the appended bullets |
| 29 | Low | The hazard goes unrecorded | Remove the "Sweep privacy" paragraph |
| 30 | Low | Defect issues are less actionable | Restore the FR-017 sentence; remove the FR-018 sentence |
| 31 | Low | No completeness status | Restore the base NFR-006 text in the table |
| 32 | Low | No write classes | Remove the sentence |
| 33 | Low | Two-state done record | Restore the base FR-023 |
| 34 | Low | The guard's limit is unstated | Remove the sentence |
| 35 | Low | Two observers on one terminal | Restore the base sentence |
| 36 | Low | Fenced reads of earlier Runs | Remove the sentence |
| 37 | Low | Parser skips are blamed on the cap | Remove the sentence |
| 38 | Low | Every send is unresolved if `send` prints no id | Remove the sentence |
| 39 | Medium | The cap conflicts with the phases, or sends are made outside the go | Remove the sentence and restore 300 in NFR-008 (this brings back the INV-010 conflict) |
| 40 | Low | A vacuous V-8 is accepted | None needed; the sentence lives in Change 1 |
| 41 | Low | A stale or off-scope scheduled file counts | Remove the sentence |
| 42 | Medium | The coordinator's terminal is occupied for 15 minutes | Remove the sentence and restore "test Run" |
| 43 | Low | The reading of REQ-1172001 is unconfirmed | Remove the sentence |
| 44 | Low | No decision for an incomplete burst | Remove the sentence |
| 45 | Low | The verdict misses the sweep text producers | Remove the sentence |
| 46 | Low | The path check fails on `.dev/tasks/` | Restore the base NFR-007 text in the table |
| 47 | Low | References do not resolve; "the test Run" is ambiguous | Restore the base wording |
| 48 | Low | Traceability is stale | Restore the base table |

Overall: Medium. The Medium-risk changes are 1, 6, 7, 8, 10, 11, 12, 21, 22, 39 and 42. Each is a full replacement whose final text is quoted in this plan, so a failed merge can be checked line by line against the plan. No change touches product code.

## Review Status

- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-10T13:16:26Z
