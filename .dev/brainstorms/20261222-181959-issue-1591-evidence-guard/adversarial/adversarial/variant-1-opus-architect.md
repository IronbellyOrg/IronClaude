# Requirements: spool raw evidence, commit summaries, guard `.dev/` (issue 1591)

Variant: architect persona (maintainability and extension scaffolding). Status: proposal for adversarial comparison, not an approved plan. Verification key: **V** = line read in this session; **PS** = taken from `enrichment/producer-search.md`, not re-read; **UNVERIFIED** = not checked.

## 1. Decision summary

Chosen design: **spool and summarize at the producer, through one shared evidence kernel, enforced by one pure guard that runs in three places.**

| Issue point | Decision |
|---|---|
| 1. Where full evidence goes | A new ignored spool folder `.dev/evidence/<scope>/` inside the worktree holds every raw log, prompt and transcript. The existing `/sc:worktrees archive` already saves ignored `.dev/` files to the evidence repo and checks them against GitHub, so it is the backup. The committed summary names the spool path, SHA-256, bytes and line count. |
| 2. Summary contract | A fixed header (argv, exit code, raw pointer, kind) plus a body chosen by kind (pytest, lint, command, diff, prompt). Kept lines are copied word for word under `@@ raw <a>-<b>` markers. At most 300 lines. New citations point into the summary. |
| 3. Producers | 14 rows in section 6. Each one now runs `superclaude evidence run` or `superclaude evidence summarize`. |
| 4. Guard | One pure decision module behind `superclaude evidence check`. It runs as a pre-commit hook (fast, every actor), in the `/sc:implement` commit step and the `/sc:pr-submit` pre-PR check (agents, even where pre-commit is not installed), and as a CI job over every commit in the PR range (the job that settles the result). `check-added-large-files` stays as a backstop for the whole repo. The `.log` re-allow stays. The launch-level pre-push hook is unchanged. |
| 5. pytest `-v` | Removed from `addopts`. CI is unaffected because it passes `-v` itself (`.github/workflows/test.yml:55,104,183`, V). |
| 6. Always-staged rule | Unchanged. Raw files never land in `.dev/tasks/`. Only summaries do, and they are staged as before. |

## 2. Architecture

Three layers, each with one job:

```
producers (skills, scripts)  ──►  evidence kernel (src/superclaude/evidence/, PROPOSED)
   superclaude evidence run|summarize            spool.py     I/O: create-exclusive write, SHA-256, redaction
                                                 summarize.py pure: kind registry → summary text
                                                 policy.py    pure: rule table + decide(path, blob facts) → verdict
guards  ──►  superclaude evidence check --staged | --range A...B   (thin I/O around policy.decide)
backup  ──►  scripts/worktree_cleanup.py archive (existing; saves ignored .dev/ files)
```

- **Pure core, thin I/O.** `policy.py` follows the "only DECIDES, no I/O" pattern of `src/superclaude/pr_submit/merge_guard.py:10` (V). Each hook and CI site shares one decision, so the three guard sites can never disagree.
- **Extension points:** (a) a new run kind is one summarizer function, one registry row and one fixture test, with no change to the CLI or the guard; (b) a new guard rule or a reviewed exception is one row in the rule table. There are no env-var bypasses.
- **Installed primitives reach the kernel only through the `superclaude` CLI.** It is registered like the other groups (`src/superclaude/cli/main.py:570-627`, V), so no skill names a `src/superclaude/` path (CLAUDE.md rule).
- The kernel is new code under `src/superclaude/evidence/` (PROPOSED path; no such package exists today; `.dev/evidence` does not exist either, V).

## 3. Rejected alternatives

| Alternative | Why rejected |
|---|---|
| A1. Producer pushes each raw log to the evidence repo at write time | Every gate run would need network access and `GH_TOKEN`. A dispatched worker never runs the archive (`src/superclaude/commands/worktrees.md:19`, V), and a failed push in the middle of a run would stop or lose evidence. The spool plus the existing end-of-worktree archive gives the same backup with no new run-time dependency. |
| A2. Ignore package logs (drop the `.gitignore:90-92` re-allow, or ignore `.dev/tasks/**/artifacts/*.log`) | Breaks the owner rule "Never gitignore it" (`CLAUDE.md:37`, V), hides the summaries that must be committed, and is refused for governed sessions: the pre-push hook refuses any removed `.gitignore` line (`launch-level-pre-push.sh:448`, V). |
| A3. Size-only guard (tighten `check-added-large-files`) | One per-file number for the whole repo would hit test fixtures. It runs only at commit, never across a PR range, and does nothing about producers or citations. A 400 KB prompt copy passes any cap that a fixture can live with. |
| A4. Git LFS for logs | The research finds that logs belong in an artifact store, not LFS. LFS also adds quota and a clone-time dependency (`enrichment/research-deep.md:14`, V). |
| A5. Add size rules to the launch-level pre-push hook | It is governed-only (`launch-level-pre-push.sh:7-10`, V), so a person's commit would get through. It is a 789-line bash security script that should not grow. It runs after the commit already exists. |

## 4. Point 1: where full evidence goes, backup, pointer

- **Location:** `.dev/evidence/<scope>/<name>.<UTC yyyymmddThhmmssZ>.<ext>`. `<scope>` is the package slug for `/sc:implement` and `/sc:workflow`, and `<command>-<run-slug>` for other producers. Writes are create-exclusive, so no raw file is ever overwritten. One new `.gitignore` line, `.dev/evidence/`, ignores the folder. It is a plain added line, not a negation, so the governed pre-push hook accepts it: that hook refuses only removed lines and added `!` lines (`launch-level-pre-push.sh:448-449`, V).
- **Who writes it:** the producer, at the moment the output exists, through the kernel. No post-step is needed, so no window exists in which the raw file sits in `.dev/tasks/`.
- **Backup:** `scripts/worktree_cleanup.py` already saves "Untracked and ignored files under `.dev/`" to the evidence repo, checks them against GitHub and fails closed (lines 13-15, V). The default repo is `IronbellyOrg/run-evidence` (line 69, V). Ignored files go into `ignored.tar.gz`, and their original paths are listed in `saved-paths.txt` (lines 2609-2610, 4570, V). The worktree retire path archives before it removes anything. **Required change:** today the save limit may drop any `.dev` file and keeps small summaries first (`_DROPPABLE_TOPS`, lines 2894-2895; ranking lines 2952-2963, V), so large spool files would be dropped first and later cleared. `.dev/evidence/` must be classed as never-droppable. Then an over-limit save fails closed through the existing overflow refusal (lines 4321-4325, V) instead of losing the only copy.
- **Pointer:** summary header line `raw: .dev/evidence/<scope>/<file> sha256=<64 hex> bytes=<n> lines=<n> redactions=<n>`. A reader finds the file by its path in `saved-paths.txt` of the PR's archive folder and confirms it by SHA-256. Whether `saved-paths.txt` lists each member of `ignored.tar.gz` is UNVERIFIED; slice S6 confirms it in a test.
- **During the run** the spool is on local disk, so the FINAL reviewer, the retry adviser and any later task can read it with no network access.

## 5. Point 2: summary contract per run type

**Header, every kind.** The kernel writes the header lines in this order, after any lines the caller asks to keep first. The workflow LC evidence shape (`00_mdtm_template_simple_task.md:20`, V) keeps its own first lines: line 1 `LC-<n> result: ...`, line 2 `argv: ...`, then `exit code: <n>`. The summary block takes the place of "the output". The `argv:` and `exit code:` names are taken from that shape on purpose.

```
argv: <exact command>
exit code: <n>
summary: evidence-summary v1 kind=<kind> kept=<lines> of=<raw lines> truncated=<yes|no>
raw: .dev/evidence/<scope>/<file> sha256=<hex> bytes=<n> lines=<n> redactions=<n>
```

**Body by kind.** Each kept block opens with `@@ raw <a>-<b>`, its range of lines in the raw file. The lines that follow are copied byte for byte (after redaction).

| Kind | Body keeps | Why the citations still resolve |
|---|---|---|
| `pytest` (test run) | session header (up to `collected N items`), the FAILURES and ERRORS sections (`--tb=short` already, `pyproject.toml:110`, V), the `short test summary info` section, the final `=== ... ===` result line | The qa.md "copied log value" rule needs the quoted text to be a substring of an anchor line (`qa.md:75`, V). The result line is kept word for word. The FINAL "outcome line" check (`qa.md:311`, V) reads the same line. |
| `lint` (ruff, `make lint`) | every diagnostic line `path:line:col code msg` up to 200, the count line, the result line | Diagnostics are the evidence. |
| `command` (generic: `make verify-sync`, scripts) | the first 20 lines, every line matching an error or fail pattern (up to 100, with 2 lines of context), the last 40 lines | Bounded and always holds the end state. |
| `diff` (retry `attempt-<k>.diff`) | the whole diff when it is 400 lines or fewer; otherwise the `git diff --stat` block and each hunk header | Adviser citations `attempt-<k>.diff:<line>` (`retry.md:73`, V) point into the committed file the adviser actually read. |
| `prompt` (saved reviewer prompt) | the whole template text; a slot whose value is over 40 lines (in practice `{diff}`, `{delta_diff}`) is replaced by one line `<<slot elided: name=<slot> sha256=<hex> lines=<n> raw=<spool path>>>` | FINAL compares only the lines outside the slots with the template (`qa.md:297`, V), so the committed copy still passes that comparison. |
| review, approach, notes, ledger | unchanged: they are small and carry decisions | n/a |

**Cap.** A summary holds at most 300 lines and 48 KiB. When a section is cut, a line `@@ cut <n> lines; see raw` takes its place, and `truncated=yes` is set. **Citation rule:** new `evidence=` tokens cite summary lines (`./artifacts/t6-make-test.log:<summary line>`). The file name keeps its `.log` form, so the ledger grammar (`ledger.md:51,259`, V) and the pinned examples do not change. Citations made before this change into old full logs stay valid, because those files are never rewritten.

## 6. Point 3: producers to change

Found by the producer search (44 rows) and re-read here where marked V. Every protocol edit lands in `src/superclaude/`, then `make sync-dev`. The `plugins/superclaude/` mirror stays byte-identical (`tests/skills/test_implement_saved_prompt_rule.py:85-92`, PS).

| # | Producer (file:line) | Today | Change |
|---|---|---|---|
| P1 | `sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20,29` (V) | Plans prescribe `./artifacts/t2-test.log` holding "the output" | Keep the names. Say the evidence file is the summary that `superclaude evidence run --kind <k> --out ./artifacts/<name>` writes, and that raw output never goes under `./artifacts/`. |
| P2 | `sc-implement-protocol/refs/managed-workspace.md:33-34` (V) | Task evidence and delegate output trees live in `<pkg>/artifacts/` | Evidence files in `artifacts/` are summaries. Delegate raw output goes to `.dev/evidence/<slug>/<name>/`, and only each delegate's report or return contract stays in `artifacts/<name>/`. |
| P3 | `refs/retry.md:23,26,58-61` (V) | `extras-<k>.log` = "the raw Q6 output"; `attempt-<k>.diff` kept whole; line 26 says "`.dev/` is not git-ignored" | `extras-<k>.log` is written by `evidence run`. `attempt-<k>.diff` is written by `evidence summarize --kind diff`. Line 26 gains "except `.dev/evidence/`", and the revert domain must leave the spool alone. |
| P4 | `refs/qa.md:367` (V) | The exact prompt is saved as `prompt-<k>-<j>.md` | The committed copy uses the `prompt` kind (slots elided). The full prompt goes to the spool. |
| P5 | `refs/qa.md:297` (V), FINAL derived test | Compares the text outside the slots | Add one sentence: an elision line is slot content. The pinned phrases of `test_implement_saved_prompt_rule.py:32-56` (PS) stay unchanged. |
| P6 | `refs/qa.md:374` + `managed-workspace.md:37` (V) | Superseded prompts moved whole | They are already elided copies, so moving them as they are stays small. No wording change. |
| P7 | `refs/retry.md:441` (V) | Revert moves cited `./artifacts/*` into `artifacts-<k>/` | No change. The moved files are now summaries, so the bulk that piled up is gone. |
| P8 | `refs/commit-step.md:151` (V) | Saves 40 lines of a refusal to `commit-refused-<n>.log` | No change (under every cap). Add the guard pre-check (FR-016). |
| P9 | `sc-reflect-protocol/SKILL.md:581-583` (V) | Up to 50 KB of stdout/stderr per call under `<output>/verify-logs/` | `stdout_path` and `stderr_path` point to `.dev/evidence/reflect-<run>/`. `invocations.yaml` stays in the output folder. |
| P10 | `sc-troubleshoot-protocol/SKILL.md:210` (V); hypothesis cards (`refs/hypothesis-card-template.md:24,124`, PS) | Job log goes to `<output-dir>/job-<id>.log` (already ignored by `*.log`); cards embed the raw output of reproducers | The job log goes to the spool through `evidence summarize --kind command`. A card embeds the summary and the `raw:` pointer. |
| P11 | `sc-auggie-review-protocol/SKILL.md:180` (V) | `auggie-raw-<chunk>.json` and `auggie-stderr.log` in a tracked output folder | The raw JSON and stderr go to `.dev/evidence/auggie-review-<run>/`. |
| P12 | `sc-post-release-protocol/SKILL.md:253` (V), `templates/post-release-report.md:56` (PS) | "capture the transcript"; the report holds the full e2e transcript | The transcript goes to the spool. The report holds a `command` summary and its pointer. |
| P13 | `sc-workflow-protocol/scripts/remediate.py:61-64` (V) | `old-plan.md` and `plan.diff` per revision | `prior-findings.md` and `revision-log.md` stay (read by later gates, remediate.py:1471,2100, PS). `plan.diff` is kept whole when 400 lines or fewer, else uses the `diff` kind. `old-plan.md` stays (it is under the caps; a plan already in git history). |
| P14 | `scripts/worktree_cleanup.py:2894-2895` (V) | Spool files could be dropped under the save limit | `.dev/evidence/` becomes never-droppable (section 4). |

Checked and left out: `sc-pr-submit-protocol` writes to `.dev/pr-monitor/`, which is already ignored (`.gitignore:257`, V), and nothing tells the agent to paste logs into a PR body (PS). `.dev/eval-runs/`, `.dev/sweeps/` and `.dev/run-contracts/` are ignored (`.gitignore:246,263,265`, V). `sc-issue-protocol/refs/chains.md:65` saves a small file (PS). Brainstorm debate transcripts (`sc-brainstorm-protocol/SKILL.md:59`, PS) carry decisions and stay, with guard E3 as their ceiling. `Makefile:547-571` eval-workspaces and `.dev/swarm-state/` (`cli/swarm/config.py:47`, PS; ignore status UNVERIFIED) are deferred to open question Q5. The hand-made `.tgz` and `.jsonl` files have no producer (PS); only guard E3 stops new ones.

## 7. Point 4: the mechanical guard

**Rule table** (`policy.py`, one row each; the limits are starting values that slice S0 calibrates):

| Rule | Matches (paths under `.dev/` only) | Refuses when |
|---|---|---|
| E1 RAW-LOG | `*.log`, `*.txt` | more than 400 lines or more than 64 KiB |
| E2 PROMPT-COPY | `**/retries/**/prompt-*.md`, `**/superseded-prompts/**` | more than 600 lines or more than 64 KiB |
| E3 BULK | any file | more than 512 KiB |
| E4 SPOOL | `.dev/evidence/**` | always (only a force-add can stage it) |
| X1 exception | `.dev/releases/**/artifacts/**/fixture-*.log` (mirrors `.gitignore:89`, V) | E1 does not apply |

**What counts as a candidate:** every blob a commit adds or modifies. Two cases are exempt: a blob whose object id already exists in the base tree (a pure move, such as a package moving from `to-do/` to `done/`), and a path the commit deletes. Without the move exemption, archiving an in-flight package would flag every old log in it. Range mode reads every commit, not the final tree. The repo merges with merge commits (`git log`: "Merge pull request #1619", V), so a log added and then deleted inside a PR still lands in `integration` history.

**Where it runs:**

| Site | Mode | Catches | Notes |
|---|---|---|---|
| G1 pre-commit local hook `dev-evidence-guard` | `--staged` | anyone who commits with pre-commit installed | Same shape as `block-claude-generated-mirrors` (`.pre-commit-config.yaml:140-147`, V): `language: script`, `pass_filenames: false`, `files: '^\.dev/'`. Whether worker worktrees install pre-commit is UNVERIFIED (PS), hence G2. |
| G2 `/sc:implement` commit step and `/sc:pr-submit` pre-PR check | `--staged` / `--range origin/integration...HEAD` | governed and ungoverned agents, with or without pre-commit | A refusal STOPs with a new code `E-EVIDENCE-GUARD` and the refusal lines. |
| G3 CI job `evidence-guard` in `.github/workflows/test.yml` | `--range <base>...<head>`, `fetch-depth: 0` | every PR into master, integration or staging (`test.yml:6-7`, V), whoever wrote it, including `--no-verify` commits | This is the job whose result counts. It needs the owner to make it a required check (see Q2). Without that it only advises, as `boundary-guard.yml:19-20` (V) says of itself. |

**Relationship to existing guards:**

- `check-added-large-files --maxkb=1000` (`.pre-commit-config.yaml:30-31`, V) stays as the backstop for the whole repo, unchanged. The new rules are stricter for `.dev/` only.
- The `.gitignore:90-92` re-allow (V) stays. E1 replaces the protection that the ignore rules gave up there, by content instead of by ignore. That leaves the owner rule and its comment untouched, and the governed pre-push hook accepts the change.
- The launch-level pre-push hook is unchanged. Bonus: `.dev/evidence/` is ignored, so the hook's P5/P6 stages (`launch-level-pre-push.sh:623-625,642,661`, V) already refuse a governed push that force-added a spool file.
- **Scope: every actor.** Unlike the governed-only #1610 hook, G1 and G3 apply to a person's commits too, because the hand-made 18-46 MB files had no agent producer (PS).

**Refusal output:** one line per hit, `EVIDENCE-<RULE>: <path> <measure> > <limit>; write raw output with 'superclaude evidence run' and commit the summary`. Exit codes: 0 allow, 1 refuse, 2 cannot decide (a git error or an unreadable blob). Exit 2 fails closed at every site.

## 8. Point 5: pytest `-v`

**Decision: remove `"-v"` from `addopts` (`pyproject.toml:108`, V).** Keep `--strict-markers` and `--tb=short`.

- A quiet run still names every failed and errored test, because the default `-r` is `fE`. `-v` adds one line per test plus fuller assertion diffs (`research-deep.md:8-10`, V).
- CI is unaffected: every pytest call in `test.yml` passes `-v` itself (lines 55, 104, 183, V).
- A developer who wants per-test lines passes `-v`.
- Rejected: keep `-v` and override it only in the gate command. That leaves every run outside the helper (a person's `make test > x.log`, a delegate) at about 43,000 lines, and the spool and archive grow by the same amount.
- Risk: tests that run pytest inside pytest and match `PASSED` text. Nine test files contain `PASSED` (grep, V); whether any depends on the repo's `addopts` is UNVERIFIED. Slice S3 runs the full suite to settle it.

## 9. Point 6: the always-staged rule

The rule (`CLAUDE.md:35-37`, V; `managed-workspace.md:36`, V) is unchanged in wording and in effect. `.dev/tasks/` is never ignored, and `git add .dev/tasks` still stages every package, ledger and `artifacts/` file. What changes is what producers put there: only summaries, reports and decision files. The raw files go to `.dev/evidence/`, which is outside `.dev/tasks/` and is ignored. Staging is not committing. The guard runs on the commit (G1, G2) and on the PR range (G3), never on staging, so it cannot conflict with the rule. If an agent breaks the producer rule, the staged raw file is refused at commit with a fix line; it is never hidden by an ignore rule.

## 10. Functional requirements

Kernel:

- **FR-001** `.gitignore` gains one added line `.dev/evidence/` with a comment line above it. Lines 85-92 are not edited.
- **FR-002** The spool writer creates `.dev/evidence/<scope>/<name>.<ts>.<ext>` create-exclusive and never overwrites. It refuses a `<scope>` or `<name>` that holds `..`, `/` (in name), a NUL or a newline.
- **FR-003** `superclaude evidence run --kind <k> --out <summary> --scope <s> [--keep-first <n>] -- <argv...>` runs argv, streams stdout and stderr together to the spool, writes the summary to `--out`, and exits with argv's exit code. `--keep-first` copies the existing first lines of `--out` (the LC shape) before the header.
- **FR-004** `superclaude evidence summarize --kind <k> --raw <file> --out <summary> --scope <s>` does the same for output that already exists. It copies the raw file into the spool and never deletes the input.
- **FR-005** Before writing, the spool and the summary both pass through one secret-pattern set. It uses the same token patterns as `scripts/worktree_cleanup.py:2617-2635` (V). That script runs with `uv run --no-project` (line 38, V), so it cannot import the package. The kernel therefore keeps its own copy, and a parity test asserts the two tables are equal. Each match is replaced by `[redacted:<pattern-id>]`, and `redactions=<n>` is recorded. SHA-256 is computed over the redacted bytes.
- **FR-006** Every summary carries the header of section 5, in that order.
- **FR-007** Summarizers exist for the kinds `pytest`, `lint`, `command`, `diff` and `prompt`, with the bodies of section 5. An unknown kind exits 2.
- **FR-008** A summary is at most 300 lines and 48 KiB. Cut sections show `@@ cut <n> lines; see raw` and set `truncated=yes`.
- **FR-009** Every kept block opens with `@@ raw <a>-<b>`, and its lines are byte copies of raw lines `a` to `b` after redaction.
- **FR-010** Kinds sit in one registry (name → summarizer). Adding a kind changes no other module.
- **FR-011** If the spool write fails, the command exits nonzero and writes no summary. It never writes a summary without raw evidence, and never writes raw output into `--out`.

Guard:

- **FR-012** `policy.decide(path, size, lines, base_has_blob, deleted) -> Allow | Refuse(rule, measure, limit)` is pure and is driven by the rule table of section 7.
- **FR-013** `superclaude evidence check --staged` checks the index against `HEAD`. `--range <a>...<b>` checks every commit's added or modified blobs, without rename detection, and exempts blobs already present in `<a>`'s tree. Exit codes are 0, 1 and 2 as in section 7.
- **FR-014** `.pre-commit-config.yaml` gains the local hook `dev-evidence-guard` (G1).
- **FR-015** `test.yml` gains the job `evidence-guard` on `pull_request` (G3).
- **FR-016** `/sc:implement`'s commit step runs `check --staged` before each commit. A refusal STOPs `E-EVIDENCE-GUARD`.
- **FR-017** `/sc:pr-submit`'s pre-PR checks run `check --range origin/integration...HEAD` before the first push.

Producers and backup:

- **FR-018** Producers P1-P13 of section 6 are changed as stated. Pinning tests change in the same commit.
- **FR-019** `split_for_limit` treats `.dev/evidence/` units as never-droppable (P14). The overflow message names spool files as well as files outside `.dev`.
- **FR-020** `pyproject.toml` `addopts` loses `"-v"`.

## 11. Non-functional requirements

- **NFR-001 Speed:** `check --staged` finishes in under 2 s on a 200-file index, and `--range` in under 15 s on 50 commits. Pre-commit hooks slower than that tend to be bypassed (research, V).
- **NFR-002 Memory:** summarizers stream the input, using at most 64 MiB on a 50 MB raw log.
- **NFR-003 Determinism:** the same raw bytes and kind always give the same summary bytes, so a re-run is idempotent.
- **NFR-004 No network:** the kernel and the guard make no network call. Backup stays in the existing archive.
- **NFR-005 Fail closed:** every "cannot decide" path refuses, and no path drops the only copy of raw evidence.
- **NFR-006 Portability:** installed primitives name only `superclaude evidence ...` and `~/.claude/...` paths.
- **NFR-007 Maintainability:** `policy.py` and `summarize.py` have no I/O and full unit coverage. A new rule or kind is one row plus one test.
- **NFR-008 Privacy:** no secret value appears in a summary, in the spool or in any refusal line.

## 12. Acceptance criteria

- **AC-01** A full `make test` gate run through `evidence run --kind pytest` commits a summary of 300 lines or fewer, holding the session header, every failure id, the short summary and the result line. The raw file is in `.dev/evidence/` and its SHA-256 matches the header.
- **AC-02** On a repo with the change, `check --staged` refuses a staged 45,000-line `.dev/tasks/to-do/<p>/artifacts/t6-make-test.log` (E1) and a 3,000-line `retries/T1/prompt-1-1.md` (E2). It allows a 40-line summary. The same test fails on the base commit.
- **AC-03** `check --range` refuses a log added in commit 1 and deleted in commit 2, and allows moving an existing large log from `to-do/` to `done/`.
- **AC-04** A `progress.md` `evidence=./artifacts/<summary>:<n>` citation resolves to a line equal to the raw line in its `@@ raw` range. The qa.md:75 substring test passes for the result line.
- **AC-05** A saved prompt with an elided `{diff}` passes the FINAL template comparison.
- **AC-06** `git check-ignore` matches `.dev/evidence/x/y.log` and does not match `.dev/tasks/to-do/p/artifacts/t1.log`.
- **AC-07** `split_for_limit` never puts a `.dev/evidence/` unit in `dropped`.
- **AC-08** `make test`, `make lint` and `make verify-sync` pass, and the plugin mirrors are byte-identical.

## 13. Rollout slices (dependency order)

Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own.

1. **S0 Calibrate (read-only).** Measure the line and byte distribution of tracked `.dev/` `.log`, `.txt`, `prompt-*` and other files over the last 60 commits. Set the E1-E3 limits above the 99th percentile of non-raw files, and record the numbers in the plan.
2. **S1 Kernel and guard core.** Add `src/superclaude/evidence/` (policy, summarize, spool), the `superclaude evidence` CLI group, FR-001 to FR-013, and their unit tests. The guard test is written first and is red against the base commit.
3. **S2 Backup safety (FR-019).** Make spool files never-droppable in the archive. This must land before any producer writes to the spool, or the archive limit could drop spool files.
4. **S3 pytest `-v` (FR-020).** Remove it and run the full suite. Fix any test that needs `-v` by passing it in that test.
5. **S4 `/sc:implement` and `/sc:workflow` producers (P1-P8, P13, FR-016)** together with their pinning tests (section 14). This is the bulk of the measured lines.
6. **S5 Guard wiring (FR-014, FR-015, FR-017).** Add the pre-commit hook and the pre-PR check. The CI job is advisory for one week, after which the owner makes it required (Q2). It comes after S4 so that in-flight runs get the helper before they get the refusal.
7. **S6 Other producers (P9-P12)** with their tests, plus a test confirming that `saved-paths.txt` lists spool members.

## 14. Test plan

New tests (PROPOSED names under `tests/evidence/`). Every git fixture is created in a pytest temporary directory.

- `test_guard_refuses_bulky_evidence.py` (**red first**): builds a temporary repo and stages a 45,000-line package log, a 3,000-line retry prompt and a 40-line summary. It asserts exit 1 with `EVIDENCE-RAW-LOG` and `EVIDENCE-PROMPT-COPY` lines, then exit 0 for the summary alone. Before S1 it fails because `superclaude evidence` does not exist.
- `test_guard_range.py`: add-then-delete in a range is refused, a move from `to-do/` to `done/` is allowed, a deletion is allowed, and a force-added `.dev/evidence/` file is refused (E4). A git failure gives exit 2.
- `test_policy_table.py`: a table-driven check of every rule and of the X1 exception. The rule ids are unique.
- `test_summarize_pytest.py`, `test_summarize_lint.py`, `test_summarize_command.py`, `test_summarize_diff.py`, `test_summarize_prompt.py`: each fixture is generated at test time (for example a 10,000-line `-v`-style log with 2 failures). The tests assert the cap, the verbatim `@@ raw` ranges, the result line, header SHA-256 equal to the spool bytes, and determinism.
- `test_redaction.py`: builds a token-shaped string from parts at run time, so no literal secret sits in the repo, and asserts it is absent from both the spool and the summary. A parity test checks the kernel and `worktree_cleanup.py` pattern tables.
- `test_run_exit_code.py`: `evidence run -- false` exits 1 and still writes the summary and the spool. A spool write failure means no summary is written (FR-011).
- `test_gitignore_evidence.py`: AC-06. It is also the first test to pin `.gitignore:90-92`, so a later removal of the re-allow is caught.
- Extend `tests/worktree_cleanup/test_save_limit.py`: spool units are never dropped, and an overflow fails closed.

Pinning tests changed in the same commit as their protocol text (PS): `test_implement_saved_prompt_rule.py`, `test_task_workspace_lifecycle.py:205,234,565`, `test_implement_commit_rules.py:356`, `test_workflow_command.py:193`, `test_workflow_launch_context.py:58-100`, `test_workflow_remediation.py:1961`, `test_workflow_archive.py`, `test_implement_retry_revert.py`. Regression gate: `make test`, `make lint`, `make verify-sync`.

## 15. Risks and rollback

| Risk | Mitigation |
|---|---|
| A worktree is removed by hand before it is archived, and the spool is lost | The retire path archives first and fails closed (`worktree_cleanup.py:13-15`, V). The committed summary still holds every cited line, so no citation breaks. Only the excess raw lines are lost. |
| The save limit drops spool files | S2 lands before any producer writes to the spool. |
| The limits block a legitimate file | S0 calibration, plus reviewed exception rows. The refusal line names the rule and the fix. |
| The CI job stays advisory | Q2: the owner makes it required. Until then G1 and G2 still apply. |
| `-v` removal breaks a test that runs pytest inside pytest | S3 runs the full suite. That test passes `-v` itself. |
| Redaction hides a real value an agent needed | The count is recorded and the pattern set is the one already used by the archive. |
| An agent bypasses the helper (`> ./artifacts/x.log`) | G1 and G2 refuse it at commit, and G3 refuses it in the PR. |
| The retry revert or the Q0 snapshot deletes or sweeps spool files. Q0 sweeps only non-ignored untracked files (`managed-workspace.md:35`, V); whether the revert touches ignored files is UNVERIFIED | S4 adds a revert test: a spool file created before the revert survives it unchanged. |
| An elided prompt changes FINAL's behaviour | AC-05, plus a wording test on the new qa.md sentence. |

**Rollback.** Revert by slice in reverse order. Spool files stay on disk and in the evidence repo, so no evidence is lost. The `.gitignore` line is reverted last and only after the spool is archived; otherwise `.dev/evidence/` would show up as untracked. Committed summaries stay valid files with resolving citations, so no history change is needed.

## 16. Non-goals

- No rewrite of git history and no trimming of old logs (PR 1586's clean-up is separate).
- No new storage service, LFS or per-run network push. The existing evidence repo and archive are reused.
- No change to the always-staged rule (`CLAUDE.md:35-37`), to the `.gitignore:85-92` lines, to `check-added-large-files`, or to the launch-level pre-push hook.
- No packing or search of older `.dev` data (#1442), and no wider tracked-vs-ignored policy for decision artifacts (#1224).
- No `evidence locate` lookup tool. A reader greps `saved-paths.txt` in the evidence repo, and the tool can be added later as one CLI command.

## 17. Open questions (with recommended answers)

- **Q1 Final limits for E1-E3?** Recommended: 400 lines or 64 KiB for logs, 600 lines or 64 KiB for prompts, 512 KiB for any file, then adjusted by the S0 measurement.
- **Q2 Should the CI job be a required check, and should a GitHub push ruleset be added?** Recommended: yes to the required check (the owner changes the setting after one advisory week). Defer the push ruleset, because whether it is available to this repo is UNVERIFIED (`research-deep.md:16`, V).
- **Q3 Should the coordinator also archive at PR open, not only at closeout?** Recommended: no. The closeout archive plus committed summaries cover the citations, and archive folders are never overwritten, so an extra run would only duplicate.
- **Q4 Should `.dev/brainstorms`, `.dev/reflect` and `.dev/eval-workspaces` transcripts move to the spool?** Recommended: only raw command output moves (P9-P12). Debate transcripts carry decisions and stay, capped by E3.
- **Q5 Is `.dev/swarm-state/` ignored, and should the eval-workspaces grader output (`Makefile:547-571`) use the spool?** Recommended: check in S0. If it is tracked and bulky, route it in S6.
- **Q6 Who makes `.dev/tasks/done-archive/*.tgz`?** Recommended: ask the owner. E3 blocks new ones either way.
- **Q7 Is pre-commit installed in worker worktrees?** It is UNVERIFIED. Recommended: do not depend on it. That is why G2 exists.
