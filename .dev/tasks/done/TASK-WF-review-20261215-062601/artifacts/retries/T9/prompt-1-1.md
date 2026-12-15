cc28471d77b782987c320c5eebbb727954504c92
Review one task for spec compliance.

Task brief: ## Task 9: Restructure the skill-wide parts, complete the error table and add the PR repository clause

Depends on: Task 8

Edit `src/superclaude/skills/sc-post-release-protocol/SKILL.md`. Add a `## Files of this skill` table after Purpose (every ref, the script and both templates, with when each is loaded; the golden-rule ref loads in Wave 0, the fan-out ref before the first scan, the playbook per workstream, `additive-diff.md` in additive mode only). Move the output rules, the audit.log lifecycle, the machine-readable headers, the return contract and the error table out of Wave 5 into their own skill-wide sections placed after the waves, leaving Wave 5 with validation, the report, the manifest and `finish`. Complete the error table: a partial-name match, tag exists only locally, origin could not be reached, tag differs between local and origin, the tag not local after the fetch, a fetch failure reported as unverified, an unwritable audit.log, an unclear output directory, an interrupted run leaving a stub (the stub is `incomplete` and never a baseline). Define `mcps_available` as the pipe-joined names of the MCP servers whose tools are in the session's tool list (`none` if empty), with no fixed set, and update the RUN header example. Add to Boundaries "Will Not": run as a worker, and say the never-as-worker list cannot guard a governed work agent's brief or a command called by another command, and that the supported caller is a person's own session, directly or through a command that person ran (F-02). In the PR guardrail (the `**PR target**` bullet) add the clause: "name the target repository explicitly on every pull request command, set from the `origin` remote, because in a fork the default can be the parent; if the host repo names a PR command, use it", and name no specific PR tool. Delete the installer sentence at the end of the guardrails (line 350); its rationale moves to the test in Task 11.

Acceptance criteria:
- The file has a `## Files of this skill` section, skill-wide sections named `Outputs`, `audit.log lifecycle`, `Machine-readable headers`, `Return contract` and `Error handling`, and Wave 5 no longer holds them; the PRC2 grep strings (`Skill sc:post-release-protocol` in the command and both header block openers in the skill) still match.
- The error table has a row for each path listed above, each with a behaviour and a fallback column.
- `tests/skills/test_post_release_contract.py` (created in Task 3; extend it here, F-01) fails against the old SKILL.md on the table rows, the files table, the `mcps_available` definition, the PR clause and the Boundaries sentence, and passes after this task.

AC ids: T9.AC1, T9.AC2, T9.AC3
T9.AC1 = The file has a `## Files of this skill` section, skill-wide sections named `Outputs`, `audit.log lifecycle`, `Machine-readable headers`, `Return contract` and `Error handling`, and Wave 5 no longer holds them; the PRC2 grep strings (`Skill sc:post-release-protocol` in the command and both header block openers in the skill) still match.
T9.AC2 = The error table has a row for each path listed above, each with a behaviour and a fallback column.
T9.AC3 = `tests/skills/test_post_release_contract.py` (created in Task 3; extend it here, F-01) fails against the old SKILL.md on the table rows, the files table, the `mcps_available` definition, the PR clause and the Boundaries sentence, and passes after this task.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: cc28471d77b782987c320c5eebbb727954504c92
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 5d79eb7a2..902d99f40 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -60,6 +60,22 @@ Three design choices make this reliable rather than theatrical:
 
 ---
 
+## Files of this skill
+
+Paths are relative to `<skill base>` (the folder that holds this `SKILL.md`; Wave 0 says where it is). Load a ref only when its row says so: keep only the ref for the current phase in context.
+
+| File | What it is | Loaded or used when |
+|---|---|---|
+| `scripts/resolve.py` | The helper: tag identity, lineage, the baseline manifest, and the stub and finish of the two output files. It is run, never read into context. | Called from Wave 0 on, as `uv run --no-project python "<skill base>/scripts/resolve.py" <subcommand>` |
+| `templates/post-release-report.md` | Report template; its first line is the run status | Copied by `stub` at the end of Wave 2, filled in Wave 5 |
+| `templates/post-release-manifest.json` | Manifest template (schema 2: `status`, `lineage`) | Copied by `stub` at the end of Wave 2, filled in Wave 5 |
+| `refs/golden-rule-evidence.md` | The honesty discipline that governs every workstream | Wave 0, once, up front |
+| `refs/fan-out-pattern.md` | The scanner, consolidator and writer team, and the read-only scanner rules | Wave 3, before the first scan |
+| `refs/workstream-playbook.md` | Per-workstream scan partitions, gap criteria and acceptance; `#workstream-c` for install classification | Waves 3 and 4, for each workstream you run |
+| `refs/additive-diff.md` | The additive procedure, and which manifest is a baseline | In additive mode only (the Wave 1 `baseline` call said `FOUND`) |
+
+---
+
 ## Wave 0: Prerequisites & Inputs
 
 **Entry criteria:** the `/sc:post-release` command has invoked this skill with a `<version>` argument (and optional `--output <dir>`).
@@ -90,7 +106,7 @@ Three design choices make this reliable rather than theatrical:
 
 **Golden-rule honesty discipline:** acknowledge up front (load `refs/golden-rule-evidence.md` once) that this protocol never fabricates coverage, expected results, or an e2e pass; a documented gap is a correct outcome.
 
-**Output:** a validated input set (version, tag, previous-tag-or-none, release-artifact locations, output directory); `<output-dir>/audit.log` opened in append mode (see the "audit.log lifecycle" subsection under Wave 5 — the file is created here in Wave 0 so the RUN header can write to it in Wave 2).
+**Output:** a validated input set (version, tag, previous-tag-or-none, release-artifact locations, output directory); `<output-dir>/audit.log` opened in append mode (see "audit.log lifecycle" — the file is created here in Wave 0 so the RUN header can write to it in Wave 2).
 
 **Exit criteria:** `<version>`/tag validated, previous tag detected or marked `none`, release artifacts located, output directory resolved, `<output-dir>/audit.log` opened, golden-rule discipline acknowledged.
 
@@ -219,22 +235,29 @@ Run the install path to green on the classified target (from Wave 2); capture th
 
 ---
 
-## Wave 5: Validation / Report / Manifest / Return-Contract
+## Wave 5: Validation / Report / Manifest / Finish
 
 **Entry criteria:** draft artifacts from Wave 4.
 
-### Reference files (load on demand — do not pre-load)
+### Validate
 
-Keep only the ref(s) for the current phase in context (progressive disclosure / lazy-loading):
+Before the report is written, run the golden-rule honesty check (`refs/golden-rule-evidence.md`): every coverage claim has evidence, no e2e pass is claimed without a transcript, and every gap is on the gap list. Re-read each created or edited file against the coverage plan and the code.
 
-| Ref | Load when |
-|---|---|
-| `refs/golden-rule-evidence.md` | once, up front — the honesty discipline governs every workstream |
-| `refs/fan-out-pattern.md` | before spawning any workstream's scanner → consolidator → writer team |
-| `refs/workstream-playbook.md` | when executing a specific workstream (scan partitions, gap criteria, acceptance; `#workstream-c` for install classification) |
-| `refs/additive-diff.md` | only in additive mode (a prior manifest was found) |
+### Fill the report and the manifest
+
+Fill `post-release-report.md` and `post-release-manifest.json` in place (the stub pair, or the `.new` pair when the stub said `mode=beside`). What each holds is listed under "Outputs"; the headers, the return contract and the error table are skill-wide sections after the waves. The RESULT header is the first HTML-comment block of the report, below its status line.
+
+### Finish the run
+
+When both files are filled, run `uv run --no-project python "<skill base>/scripts/resolve.py" finish <version> --dir <output-dir> --lineage <passed|failed|unverified>`, with the lineage result of Wave 1 (a run whose tag word was `TAG_LOCAL_UNVERIFIED` is `unverified`). It is the last write of the run: it checks that the manifest is valid JSON for this version, sets `status` to `complete` and `lineage` to the given value, replaces the report's first line with `Status: complete`, and moves a `.new` pair over the final names (no file is deleted). The manifest is `complete` also when the return contract says `partial`, because the run finished and recorded every result it could, red ones included. A `REFUSED` word (`manifest-missing`, `manifest-invalid`, `manifest-other-version` or `report-missing`) leaves the pair `incomplete`: fix what its `reason` names and run `finish` again; until it succeeds, report the run as `failed`, never `success`.
 
-### Outputs & artifacts
+**Output:** `post-release-report.md` + `post-release-manifest.json` written; golden-rule honesty check passed; RUN/RESULT headers emitted at the right wave boundaries; 8 return-contract fields emitted (plus the convention-only `duration_sec` in the RESULT header).
+
+**Exit criteria:** report + manifest written, golden-rule honesty check passed (no fabricated coverage/results/e2e pass), RESULT header emitted as the final chat message + final audit.log line + first block of the report, and all 8 return-contract fields populated (the RESULT header additionally carries `duration_sec` as a convention-only field; see "Machine-readable headers").
+
+---
+
+## Outputs
 
 - Updated + newly-created **user docs (A)**, **technical docs (B)**, **install/deploy scripts (C)**.
 - **`post-release-report.md`** — the per-run summary. For each workstream: what was scanned, what was updated, what gaps were found, what was created, and — for C — the full e2e validation transcript (or an honest account of why it couldn't run to green). Use `templates/post-release-report.md`.
@@ -243,11 +266,7 @@ Keep only the ref(s) for the current phase in context (progressive disclosure /
 
 Confirm the exact output directory with the user if the repo's convention is ambiguous; otherwise use the default and state where things went.
 
-### Finish the run
-
-Fill the report and the manifest in place (the stub pair, or the `.new` pair when the stub said `mode=beside`); the RESULT header is the first HTML-comment block of the report, below its status line. Then run `uv run --no-project python "<skill base>/scripts/resolve.py" finish <version> --dir <output-dir> --lineage <passed|failed|unverified>`, with the lineage result of Wave 1 (a run whose tag word was `TAG_LOCAL_UNVERIFIED` is `unverified`). It is the last write of the run: it checks that the manifest is valid JSON for this version, sets `status` to `complete` and `lineage` to the given value, replaces the report's first line with `Status: complete`, and moves a `.new` pair over the final names (no file is deleted). The manifest is `complete` also when the return contract says `partial`, because the run finished and recorded every result it could, red ones included. A `REFUSED` word (`manifest-missing`, `manifest-invalid`, `manifest-other-version` or `report-missing`) leaves the pair `incomplete`: fix what its `reason` names and run `finish` again; until it succeeds, report the run as `failed`, never `success`.
-
-### audit.log lifecycle
+## audit.log lifecycle
 
 `<output-dir>/audit.log` is the durable, machine-readable record of every `SC:POST-RELEASE:RUN` / `SC:POST-RELEASE:RESULT` emission across runs of this protocol against the same output directory.
 
@@ -257,14 +276,14 @@ Fill the report and the manifest in place (the stub pair, or the `.new` pair whe
 - **Aborted runs** — on a non-zero exit / abort before RESULT, append a final `{wave: exit, status: aborted, reason}` line so the audit log records why the run did not reach RESULT. A stop before this file is open (every stop of Wave 0) writes nothing to it and is stated in chat only.
 - **Chat-side mirroring** — the chat-side RUN/RESULT messages mirror the first and last matching audit.log lines for this run (the chat is the authoritative channel; the file is durable evidence).
 
-### Machine-readable headers
+## Machine-readable headers
 
 This protocol emits two HTML-comment header blocks (style follows `sc-auggie-review-protocol/SKILL.md` and the dev-guide "Machine-Readable Headers" spec). The RUN header opens the run; the RESULT header closes it.
 
 **Field sources.**
 
 - `caller` — the slash command that invoked this skill: `/sc:post-release` if invoked directly; the parent skill name if invoked from another skill; `none` if invoked interactively without a slash command.
-- `mcps_available` — the pipe-joined subset of `{auggie, context7, tavily}` whose tools are present in the runtime tool list this session; `none` if empty. Presence in the tool list is the only signal — do NOT probe network endpoints, and note the tool list may be a superset of the frontmatter `mcp-servers`.
+- `mcps_available` — the pipe-joined names of the MCP servers whose tools appear in this session's tool list (for example `codegraph|litellm`), `none` if there are none. There is no fixed set of names: report the servers the session has, whatever they are called. Presence in the tool list is the only signal — do NOT probe network endpoints, and note the tool list may be a superset of the frontmatter `mcp-servers`.
 - `duration_sec` — integer wall-clock seconds between the moment the RUN header is emitted and the moment the RESULT header is emitted. It appears ONLY in a RESULT header (it is meaningless without one). If the run aborts before emitting RESULT, do NOT synthesize a RESULT block just to carry `duration_sec`; instead append a final `{wave: exit, status: aborted, reason, elapsed_sec}` line to `audit.log` (see "audit.log lifecycle" → Aborted runs) and surface the abort reason in chat — the RESULT block (and therefore `duration_sec`) is emitted only on runs that reach RESULT.
 
 **RUN block — the RUN header is the FIRST chat message whose body is an HTML-comment `SC:POST-RELEASE:RUN` block, emitted immediately after Wave 2 completes (the install-surface class is chosen and the consolidated input set is locked). Waves 0–2 may emit progress messages before it. It is also the first `<output-dir>/audit.log` line (see the audit.log lifecycle below):
@@ -279,7 +298,7 @@ output_dir: {{abs-output-dir}}
 report_path: pending
 manifest_path: pending
 caller: {{caller|none}}
-mcps_available: {{auggie|context7|tavily|none}}
+mcps_available: {{server-name|server-name|none}}
 -->
 ```
 
@@ -303,7 +322,7 @@ The RESULT block carries the 8 return-contract fields tabulated below PLUS the c
 
 **Emission failure (dual-channel semantics).** The chat emission of RUN and RESULT is mandatory: the run must not be considered to have started until the RUN block appears in the chat, and must not be considered finished until the RESULT block appears in the chat. The file emissions are tiered: (1) the **`audit.log` line for RUN/RESULT** is a hard dependency — the audit sink's writability is established once in Wave 0 (see "audit.log lifecycle" Creation bullet), so by emission time the file is already open and a write failure there is an unexpected runtime error, recorded as a `release_integrity_findings`-style note and retried; (2) the **top-of-report HTML comment for RESULT** is best-effort — if `post-release-report.md` cannot be opened at RESULT time, record the failure as a `release_integrity_findings`-style note in the report body (or in the chat if the report itself is the thing that can't be written) and continue, since the chat emission is the authoritative channel. A missing file emission is never silent. (The Wave 0 hard-stop covers only the initial audit-sink open; later best-effort handling covers transient/runtime write failures and the report file, not a re-litigation of the Wave 0 writability gate.)
 
-### Return contract
+## Return contract
 
 On completion, report these fields (and emit the RESULT header above) for a calling command/skill or the user:
 
@@ -318,23 +337,30 @@ On completion, report these fields (and emit the RESULT header above) for a call
 | `c_e2e_result` | string | `green`, `red`, `carried-forward`, or `not-applicable` (+ transcript path) |
 | `gap_list` | list | honest gaps across all workstreams (each: workstream, gap, evidence, remedy) |
 
-### Error handling
+## Error handling
 
 | Scenario | Behavior | Fallback |
 |---|---|---|
 | No `<version>` argument | STOP with a clear message | none |
-| `<version>` not tagged | STOP (no tag locally or on origin); run it after the release step | none |
-| Tag not an ancestor of mainline / tree version disagrees | WARN, record as a release-integrity finding, continue anchored to the tag | report the defect |
+| The helper cannot run (`uv` is not installed, or `scripts/resolve.py` is missing, or it prints no `RESOLVE` line) | STOP and say which; tag identity, lineage, the baseline and the stub are never decided by hand | install `uv` or reinstall the skill, then run the command again |
+| `<version>` not tagged (`TAG_MISSING`) | STOP (no tag locally or on origin); run it after the release step | none |
+| Only longer names start with `<version>` (a partial match) | STOP, list the `similar` names, never pick one | run again with the exact tag |
+| Tag exists only locally (`TAG_LOCAL_ONLY`) | STOP with "tag exists only locally" | publish the tag, then run again |
+| Origin could not be reached and the tag is not local (`TAG_UNREACHABLE`) | STOP with "tag not found locally and origin could not be reached" | run again when origin answers |
+| The tag differs between local and origin (`TAG_DIFFERS`) | STOP before any scan or write, with a release-integrity finding that gives both commits; never retarget, move or delete the tag | the owner decides which commit is right |
+| The tag is still not local after the fetch (`UNVERIFIED` with `reason=tag-not-local`) | STOP | run again |
+| A fetch fails, or the default branch came from the offline fallback (`UNVERIFIED`) | record the lineage as `unverified` with its `reason=`; never report it as passed; go on | run again later for a verified result |
+| Tag not an ancestor of the default branch (`FAILED`), or the tree's version metadata disagrees with the tag | WARN, record as a release-integrity finding, continue anchored to the tag | report the defect |
+| `audit.log` cannot be opened for append (the output directory is not writable) | STOP in Wave 0; nothing is written and the reason is stated in chat only | choose another output directory |
+| The output directory is unclear | WARN and ask the user to confirm; otherwise use the default and say where the artifacts landed | the default `docs/testing/<version>/` |
+| An interrupted run leaves a stub | the stub is `incomplete` and never a baseline; `baseline` counts it in `skipped_incomplete`, and the next run of the same version replaces it | run the command again |
+| `finish` is refused | the pair stays `incomplete`; fix what the `reason` names, run `finish` again, and report the run as `failed` until it succeeds | none |
 | A discovery surface is absent (no deploy assets) | Record as a finding; propose the artifact where useful | honest "none", never fabricate |
 | Workstream C e2e cannot reach green | Report RED with the failure point + transcript; do NOT mark C done | valid honest outcome |
 | A fan-out scanner/subagent fails | Retry once, then proceed with the remaining scanners; note reduced coverage | narrow the partition |
 | No task-decomposition / reflection tooling in this repo | Fall back to a direct scan→consolidate→write with an inline verification pass | note the reduced rigor |
 | Secret appears in an e2e transcript | Scrub before saving; never commit | redacted transcript |
 
-**Output:** `post-release-report.md` + `post-release-manifest.json` written; golden-rule honesty check passed; RUN/RESULT headers emitted at the right wave boundaries; 8 return-contract fields emitted (plus the convention-only `duration_sec` in the RESULT header).
-
-**Exit criteria:** report + manifest written, golden-rule honesty check passed (no fabricated coverage/results/e2e pass), RESULT header emitted as the final chat message + final audit.log line + first block of the report, and all 8 return-contract fields populated (the RESULT header additionally carries `duration_sec` as a convention-only field; see the header-block prose above).
-
 ---
 
 ## Execution overview
@@ -344,7 +370,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 3. **Wave 2 — Discover surfaces** — generic globs for A/B/C targets; classify the install surface (C).
 4. **Wave 3 — Per workstream A to C** — decide one-shot vs decompose; fan out scanners; consolidate to coverage matrix + gap list.
 5. **Wave 4 — Update/create + Workstream C e2e** — update existing; create gaps (via the project's tasklist tooling when heavy); run Workstream C e2e to green; run the reflection/verification gate.
-6. **Wave 5 — Assemble + present** — write `post-release-report.md` and `post-release-manifest.json`; emit RUN/RESULT headers; summarize per-workstream results, the coverage matrix, the honest gap list, and where every artifact landed. Offer the commit/PR as a next step (see guardrails).
+6. **Wave 5 — Assemble + present** — validate, fill `post-release-report.md` and `post-release-manifest.json`, emit the RESULT header, run `finish` last; summarize per-workstream results, the coverage matrix, the honest gap list, and where every artifact landed. Offer the commit/PR as a next step (see guardrails).
 
 ---
 
@@ -362,16 +388,16 @@ On completion, report these fields (and emit the RESULT header above) for a call
 - Write source/docs/scripts before the consolidated-plan gate (the two stub output files of Wave 2 are the one named exception), or let a read-only scanner mutate the repo.
 - Commit, push, open a PR, provision a VM, or run installs against a shared/real target without confirmation (or standing authorization).
 - Stage a host repo's machine-generated / sync-output directories, retarget a PR at anything other than the repo's own `origin`, or write secrets into any artifact.
+- Run as a worker. `/sc:post-release` is a person-run command that writes docs and may open a pull request, so it is on the never-as-worker list (`~/.claude/WORKER-CONTRACT.md`) and has no `--unattended` mode. That list cannot guard a governed work agent's brief or a command that another command calls; the supported caller is a person's own session, directly or through a command that person ran.
 
 ---
 
 ## Guardrails
 
 - **Branch discipline** — work on a feature branch off the default branch resolved in Wave 1; never commit directly to that branch. Commit/push only when the user asks.
-- **PR target** — open PRs against the repo's own `origin`, with `--base <default-branch>` (the Wave 1 value; a value that came from the offline fallback is never used as a PR base: ask the user) and its contribution conventions. **Never retarget a PR at anything other than `origin`** (a fork's upstream, or any other repo) without explicit user authorization in the same session. A wrong PR target is a high-cost mistake — especially when a plausible sibling repo exists in the same org, which is exactly when a hardcoded owner/name would misfire. Resolve the target from `git remote -v` at runtime, never from memory.
+- **PR target** — open PRs against the repo's own `origin`, with `--base <default-branch>` (the Wave 1 value; a value that came from the offline fallback is never used as a PR base: ask the user) and its contribution conventions. Also name the target repository explicitly on every pull request command, set from the `origin` remote, because in a fork the default can be the parent; if the host repo names a PR command, use it. **Never retarget a PR at anything other than `origin`** (a fork's upstream, or any other repo) without explicit user authorization in the same session. A wrong PR target is a high-cost mistake — especially when a plausible sibling repo exists in the same org, which is exactly when a hardcoded owner/name would misfire. Resolve the target from `git remote -v` at runtime, never from memory.
 - **Never stage machine-generated / sync-output dirs** — respect whatever the host repo marks as generated or vendored (check its `.gitignore` and docs) and don't `git add` those paths. Note the convention varies: some repos gitignore such dirs, others commit them — follow the host repo's actual practice, don't assume.
 - **No secrets, ever** — deploy creds/tokens live only on the target host. Never write them into docs, scripts, transcripts, or the manifest. Scrub any that appear in an e2e transcript before saving it.
 - **Confirm outward-facing / hard-to-reverse actions** — provisioning a VM, running install scripts against a real target, committing, and opening a PR all get confirmed first unless the user pre-authorized them this session.
 - **Additive path is first-class** — even on a ground-up run, write the manifest cleanly and completely so the next release's additive diff is trivial. A good manifest now is what makes future runs incremental instead of another full pass.
 - **Respect the host repo's own conventions** — a project may have its own contribution rules (PR targets, protected paths, generated dirs that must not be staged). Read them from the repo (`CONTRIBUTING`, its agent/AI guidance file, `.gitignore`) at runtime and follow them; never carry one project's rules into another's output.
-- **Skill directory MUST be named `sc-post-release-protocol`** — not the bare `sc-post-release`. The installer's `_has_corresponding_command` helper in `src/superclaude/cli/install_skills.py` strips only the `sc-` prefix when deciding whether a skill is "served by a command"; a bare `sc-post-release` would be treated as served-by-command (`post-release`) and silently skipped during a standalone `superclaude install`. The `-protocol` suffix defeats that match and ensures the skill is installed on its own.
diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
index c23760da0..38e9543de 100644
--- a/tests/skills/test_post_release_contract.py
+++ b/tests/skills/test_post_release_contract.py
@@ -239,3 +239,157 @@ def test_mode_detection_calls_baseline_and_says_how_far_behind_the_checkout_is()
     for required in ("`behind`", "`--also`", "`skipped_incomplete`", "genuine doubt"):
         assert required in wave, required
     assert ".dev/releases/**" in wave and "docs/testing/**" in wave
+
+
+# --- SKILL.md: files table, skill-wide sections, error table, boundaries (findings N1, N4, M5) ----
+
+_COMMAND = _SKILL_DIR.parents[1] / "commands" / "post-release.md"
+
+
+def _section(title: str) -> str:
+    """The text of the level-two heading `## <title>` up to the next level-two heading."""
+    text = _skill()
+    start = text.index(f"\n## {title}")
+    end = text.find("\n## ", start + 1)
+    return text[start : end if end != -1 else len(text)]
+
+
+def test_files_table_lists_every_file_of_the_skill_and_when_it_loads():
+    table = _section("Files of this skill")
+    shipped = sorted(
+        p.relative_to(_SKILL_DIR).as_posix()
+        for p in _SKILL_DIR.rglob("*")
+        if p.is_file()
+        and p.name != "SKILL.md"
+        and "__pycache__" not in p.parts
+        and p.suffix != ".pyc"
+    )
+    assert shipped, "the skill ships refs, templates and the script"
+    for name in shipped:
+        assert f"`{name}`" in table, name
+    rows = {ln.split("`")[1]: ln for ln in table.splitlines() if ln.startswith("| `")}
+    assert "Wave 0" in rows["refs/golden-rule-evidence.md"]
+    assert "before the first scan" in rows["refs/fan-out-pattern.md"]
+    assert "each workstream" in rows["refs/workstream-playbook.md"]
+    assert "additive mode only" in rows["refs/additive-diff.md"]
+
+
+@pytest.mark.parametrize(
+    "title",
+    [
+        "Outputs",
+        "audit.log lifecycle",
+        "Machine-readable headers",
+        "Return contract",
+        "Error handling",
+    ],
+)
+def test_skill_wide_parts_are_their_own_sections_after_the_waves(title):
+    text = _skill()
+    assert f"\n## {title}\n" in text
+    assert text.index(f"\n## {title}\n") > text.index("\n## Wave 5:")
+    assert f"### {title}" not in _wave(5)
+    assert f"## {title}" not in _wave(5)
+
+
+def test_wave_five_keeps_validation_report_manifest_and_finish():
+    wave = _wave(5)
+    for part in (
+        "### Validate",
+        "### Fill the report and the manifest",
+        "### Finish the run",
+    ):
+        assert part in wave, part
+    assert "Outputs & artifacts" not in _skill()
+    assert "### Reference files" not in _skill()
+
+
+def test_the_command_and_header_openers_still_match_the_install_checks():
+    assert "Skill sc:post-release-protocol" in _COMMAND.read_text(encoding="utf-8")
+    text = _skill()
+    assert "<!-- SC:POST-RELEASE:RUN" in text
+    assert "<!-- SC:POST-RELEASE:RESULT" in text
+    assert "subsection under Wave 5" not in text
+
+
+@pytest.mark.parametrize(
+    "scenario",
+    [
+        "`uv` is not installed",
+        "a partial match",
+        "Tag exists only locally",
+        "Origin could not be reached",
+        "`TAG_DIFFERS`",
+        "`reason=tag-not-local`",
+        "offline fallback",
+        "`audit.log` cannot be opened",
+        "The output directory is unclear",
+        "An interrupted run leaves a stub",
+        "`finish` is refused",
+        "Workstream C e2e cannot reach green",
+        "Secret appears in an e2e transcript",
+    ],
+)
+def test_error_table_has_a_row_for_each_path(scenario):
+    rows = [ln for ln in _section("Error handling").splitlines() if ln.startswith("| ")]
+    (row,) = [ln for ln in rows if scenario in ln.split("|")[1]]
+    behavior, fallback = row.split("|")[2:4]
+    assert behavior.strip() and fallback.strip()
+
+
+def test_error_table_rows_all_have_the_three_columns():
+    rows = [ln for ln in _section("Error handling").splitlines() if ln.startswith("|")]
+    assert len(rows) > 10
+    assert all(ln.count("|") == 4 for ln in rows)
+
+
+def test_an_interrupted_run_leaves_a_stub_that_is_never_a_baseline():
+    (row,) = [
+        ln for ln in _section("Error handling").splitlines() if "interrupted run" in ln
+    ]
+    assert "`incomplete`" in row and "never a baseline" in row
+
+
+def test_mcps_available_is_the_pipe_joined_names_in_the_tool_list_with_no_fixed_set():
+    text = _skill()
+    (field,) = [ln for ln in text.splitlines() if ln.startswith("- `mcps_available`")]
+    assert (
+        "pipe-joined names" in field
+        and "tool list" in field
+        and "no fixed set" in field
+    )
+    assert "{auggie, context7, tavily}" not in text
+    assert "mcps_available: {{auggie|context7|tavily|none}}" not in text
+    assert "mcps_available: {{server-name|server-name|none}}" in text
+
+
+def test_boundaries_say_it_never_runs_as_a_worker_and_what_the_list_cannot_guard():
+    text = _section("Boundaries")
+    will_not = text[text.index("**Will Not:**") :]
+    assert "Run as a worker" in will_not
+    assert "never-as-worker list" in will_not and "no `--unattended`" in will_not
+    assert "cannot guard a governed work agent's brief" in will_not
+    assert "a command that another command calls" in will_not
+    assert "a person's own session" in will_not
+
+
+def test_pr_guardrail_names_the_target_repository_on_every_pull_request_command():
+    (bullet,) = [
+        ln
+        for ln in _section("Guardrails").splitlines()
+        if ln.startswith("- **PR target**")
+    ]
+    assert (
+        "name the target repository explicitly on every pull request command" in bullet
+    )
+    assert "set from the `origin` remote" in bullet
+    assert "in a fork the default can be the parent" in bullet
+    assert "if the host repo names a PR command, use it" in bullet
+    # No specific PR tool is named in a distributable skill.
+    assert "gh " not in bullet and "hub " not in bullet
+
+
+def test_installer_sentence_is_not_part_of_the_distributed_skill_text():
+    text = _skill()
+    assert "_has_corresponding_command" not in text
+    assert "Skill directory MUST be named" not in text

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
