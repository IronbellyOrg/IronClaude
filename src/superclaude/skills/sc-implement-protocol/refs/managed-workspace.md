# Managed workspace (workflow task packages)

Loaded **only** when Wave 0 detects a managed plan (except the bullet "Stage evidence last, then check it" below, which every run applies). Everything here is additive: legacy sources (specs, notes, prompts, `workflow-plan/1.1` plans) keep the path-hashed ledger and every rule in SKILL.md unchanged. The closed per-task verdict grammar and `refs/qa.md` apply as-is.

## Detection (before Wave 0 step 3 slug resolution)

A source file `P` is **managed** iff `P` has front matter `schema: workflow-plan/1.2`. Then **all** must hold, else STOP `E-MANAGED-INVALID` (no ledger, no writes):

1. `slug` matches `^TASK-WF-[a-z][A-Za-z0-9]{0,15}-[0-9]{8}-[0-9]{6}(-[2-9])?$` (subject: lower camelCase, max 16, no hyphens), equals the name of `P`'s parent directory, **and `P`'s basename is exactly `<slug>.md`** (a managed plan named `plan.md` or any other name → `E-MANAGED-INVALID`; never fall back to `plan.md`). Below, `<plan>` means `<slug>.md`.
2. Sibling `return-contract.yaml` has `contract_version: "1.1"`, the same `slug`, and `status: success` or `partial` (a `failed` contract is never executable). A contract that carries `review_verdict: FAIL` is refused before any write and before the ledger step with STOP `E-MANAGED-REVIEW-FAIL`, which prints the `open_blockers` ids from that contract (the plan still has blocking review findings; repair it with `/sc:workflow`, do not run it).
3. `P` resolves (realpath, no symlinked component below the checkout) to `<checkout>/.dev/tasks/to-do/<slug>/<slug>.md` or `<checkout>/.dev/tasks/done/<slug>/<slug>.md`, where `<checkout>` is the current git top-level. A copied plan or a plan from another checkout fails here.
4. Sibling `source.md` exists as a regular file.

Any other schema → legacy path. Do not "upgrade" or rewrite a plan.

## Location resolution (first, before ledger dispatch)

`<pkg>` = `.dev/tasks/to-do/<slug>`, `<done>` = `.dev/tasks/done/<slug>`. Use `test -e || test -L` so dangling symlinks count.

This runs **before** the missing-file check on the invoked path (SKILL.md "Managed path-shape pre-check"): an invocation naming `to-do/<slug>/<slug>.md` after the package was archived has no file at that path, yet resolves here by its immutable slug. Neither location exists → `E-SOURCE-MISSING`.

| State | Action |
|-------|--------|
| both exist | STOP `E-MANAGED-CONFLICT`. Never merge, move, or delete |
| only `<done>` exists (invoked by either path) | run the helper (below) in archive mode: it validates the archived identity and answers `already-archived` with the actual path → print `already archived: <actual done path>`; run no tasks. Helper error → STOP with its code |
| `<pkg>/.archiving` exists | STOP `E-ARCHIVE-MARKER`: never reclaim, never infer the owner is dead (see Recovery) |
| only `<pkg>` exists | continue |

## Ledger, artifacts, pins

- Ledger is always `<pkg>/progress.md`. Any `--ledger` naming another path → STOP `E-LEDGER-PATH`. Header source token is `./<slug>.md`.
- Q0 git pins use the stable id: `refs/superclaude/implement/<slug>/T<id>`. No lookup hashes a plan path (the package moves).
- Task-owned evidence and delegate reports live under `<pkg>/artifacts/` and are cited as `./artifacts/<file>:<line>` in `evidence=`. Evidence files there are Markdown summaries (`superclaude evidence capture`, `refs/evidence.md`), never raw output; the retry ladder's own files follow `refs/retry.md`. Delivery paths in `files=` and `evidence=` are repo-relative and canonical. The retry ladder (`refs/retry.md`) keeps its files under `<pkg>/artifacts/retries/`: briefs flat as `T<id>_brief-<n>.md` and every other retry file in a per-task `T<id>/` folder. A failed attempt's cited artifacts are moved, never deleted, to `<pkg>/artifacts/retries/T<id>/artifacts-<k>/`.
- Optional delegates (e.g. `sc:adversarial`, `sc:reflect`) get an explicit root below `<pkg>/artifacts/<name>/`; consume only returned paths whose realpath is inside `<pkg>/artifacts/`, else treat them as missing. `sc:adversarial` writes its own `<root>/adversarial/` child (use its returned `artifacts_dir`). Invoke `sc:reflect` only with `--no-promote`: `/sc:implement` is the sole mover. Give `sc:reflect` a fresh dedicated per-run `--output` directory, e.g. `<pkg>/artifacts/reflect/<mode>-<runid>/`: never `<pkg>`, `<pkg>/artifacts`, or a directory holding a report you pass as input (a prior run's folder). Reflect's own input-snapshot exclusion and overlap guard (sc-reflect-protocol `SKILL.md` §4.0 Step 0.4 `REFLECT_OUTPUT_ROOT`) govern; do not restate or reimplement them here. No mandatory heavy review. A delegate's raw output (logs, transcripts, saved prompts, raw captures) goes to `.dev/evidence/<slug>/`: after the delegate returns, handle each raw file it left under `artifacts/` by the Repair rule in `refs/evidence.md`: moved when that rule proves it is new, otherwise copied as that rule says and left in place. Only the delegate's report or contract, and the summaries, are kept as the delegate's output in `<pkg>/artifacts/<name>/`.
- Run task checks so they leave no stray byproducts (e.g. `PYTHONDONTWRITEBYTECODE=1`); remove caches/temp files a check created before Q2, because Q0 snapshots sweep all non-ignored untracked files.
- `.dev/tasks/` is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`): the package, its `progress.md` ledger and `artifacts/` included. Never gitignore it, never leave it untracked, and never write "do not stage" about it in a ledger note or report. Staging is not committing. After the helper moves a package to `done/`, the new path needs the same staging again.
- **Stage evidence last, then check it** (every run, legacy included). Staging and checking apply only where the run may stage `.dev/tasks/` now; the copy step in the Ignored file sub-bullet applies to every run except one where git ignores the task folder itself. A run may not stage under `--unattended`, as a worker without a grant that covers staging inside this run, or when `.dev` is outside a git repository or git ignores the task folder itself (`git -C .dev check-ignore -q --no-index tasks` exits 0): such a run stages nothing for this rule, runs no check and prints `not staged, not checked` with the reason. That line is neither a pass nor a failure, it clears no blocker, and nobody assumes a later staging.
  - **Order.** Finish and close every evidence file and join its writers, then stage with the command in the bullet above, then check. Never stage inside a block whose output is still being written to an evidence file. In a managed run the list of staged files is `artifacts/staged-files.md` in the package folder: before each staging the run rewrites it with the current list and closes it. A legacy run writes no list.
  - **Files.** Rebuild the list from disk at each check: the managed ledger; every file under `.dev/tasks/` that any ledger line cites, lines of earlier sessions included; and every other file under `.dev/tasks/` that this run wrote for review or hand-off. Resolve each citation before filtering by folder: drop a leading `T<i>.AC<k>@` or `notes@` and a trailing `:<line>` or `:<start>-<end>`, read `./x` and `artifacts/x` as files in the package folder, and read this package's old `to-do/` path as its current folder. Check a moved file where it is now: after a retry-ladder move, every copy under `artifacts/retries/T<id>/artifacts-<k>[.dup-<seq>]/`; a superseded prompt under `artifacts/superseded-prompts/`. Text that names no file (a bare AC id, a command) is not a citation, and a `files=` path that its task deleted is not listed. Delivery files outside `.dev/tasks/` are not covered.
  - **Check.** For each listed file `<f>`, written as a path from `.dev` (`tasks/...`), this must exit 0: `f='<f>'; s=$(git -C .dev rev-parse -q --verify ":./$f") && d=$(git -C .dev hash-object -- "$f") && [ -n "$s" ] && [ "$s" = "$d" ]`. A name that holds a single quote fails the check and is never put in the command. `-C .dev` reads the index that holds `.dev/tasks/`, whether `.dev` is a submodule or a plain folder. An untracked file, or a missing file with no recorded move, fails.
  - **Ignored file.** Before writing a verdict or `FINAL:` line that would cite a file under `.dev/tasks/` that git ignores, keep that file, save its Markdown summary, without secrets, as a stageable copy named `<file name>.md`, and cite the copy instead; saving a copy is not staging. Where an earlier line of a task already cites the file, cite the copy in that task's next verdict line. Neither instruction changes what `refs/ledger.md` makes a later line repeat from an earlier one. Where the run checks, the original leaves the list only when a line names its copy, the copy passes and run output reports the omission; otherwise the check fails. Never force-add, and never rename the original or edit old lines.
  - **When.** Stage and check before each review, hand-off, commit and done report, before and after the managed archive move, and before `already complete` or `already archived`, however the run ends. Any later package write or move (a ledger line, a saved prompt, the archive move) voids the result.
  - **Mismatch.** Stage again and check again. If it persists, name the files in run output, do not say they are staged, and give no report that the run or package is done or complete. A verification that needs the staged copy stays unmet, so existing blocker handling applies. Before the managed archive move, do not run the helper: report `archive-blocked: evidence not staged`. Reviews and commits go ahead under their own rules; this rule adds no stop and changes no existing blocker, retry, approval or staging rule. A passing check accepts no task and clears no blocker. Results go to run output, never into a package file. Nothing enforces this mechanically.
- A defective saved prompt moved by the saved-prompt recovery (`refs/qa.md`, "Defective saved prompt (recovery)") lives at `<pkg>/artifacts/superseded-prompts/` with its `README.md`. It is moved with a file move that never replaces an existing file (the helper rule below covers packages only) and is never deleted. Like `artifacts/retries/`, the folder must be a real directory: the helper refuses a symlink there (`E-ARCHIVE-PACKAGE`).
- At ledger creation append, right after the header:

```
PLAN: sha256=<planhash> source_sha256=<sourcehash>
```

  hashes are lowercase hex SHA-256 of the bytes of `<slug>.md` and `source.md`. Every invocation recomputes them. **Before the first `T<id>: start` line** a differing hash is re-pinned by appending a new `PLAN:` line (append-only; never edit). The first `T<id>: start` line is the immutability boundary: afterwards any plan/source hash differing from the latest `PLAN:` line → STOP `E-PLAN-CHANGED`; no repair, no new pin.

## Completion: fresh FINAL, then archive

Dispatch (replaces the legacy "already complete" stop for managed packages): when every task is `complete` and the package is still in `to-do/`, you are **active all-complete** → run the archive gate below. Report `archive-blocked: <reason>` if it cannot finish. Never print `already complete` for an unarchived package.

Archive gate, **every attempt** (N=1, resume, retry; an earlier FINAL never counts):

1. Join every delegated writer / background task. Nothing may still be writing the package or delivery files. Then, only when `<pkg>/artifacts/commits.md` exists (a Read of that path; without the file no boundary can be eligible, so a run without `--commit-tasks` adds no Bash call), run `vcs reconcile --ledger <pkg>/progress.md --sidecar <pkg>/artifacts/commits.md --run-dir <pkg> --package <pkg> --flag on|off` (`refs/commit-step.md`; `on` only when this invocation carries `--commit-tasks`) and read the boundaries from its JSON; a due boundary is found from the ledger anchors, and the gate never prepares a commit. While a due, pending, refused or uncertain boundary exists (an out-of-protocol one counts too: `refs/commit-step.md`, "Settle before advance"), STOP `E-ARCHIVE-BLOCKED reason=unsettled-boundary` before any move: nothing is moved, no FINAL line is written, no record is added to the task ledger, and the owner choices in `refs/commit-step.md` settle it. A `refused` reconcile stops with the code `refs/commit-step.md` names for it, also before any move.
2. `--skip-final-review` → no FINAL and no archive: STOP `E-ARCHIVE-BLOCKED` (`--skip-final-review` prevents archiving a managed package).
3. State: `uv run --no-project python "<skill base>/scripts/archive_workspace.py" --root "<checkout>" --package "<checkout>/.dev/tasks/to-do/<slug>" --print-state` → JSON `{"status": "state", "state": "<sha256>", "files": [...]}` (the plan/source/delivery-file digest; `files` = every repo-relative path named in a ledger `files=` field, so list every delivery file there). Failure → STOP `E-ARCHIVE-BLOCKED` with the helper's code.
4. One independent reviewer (always a Task subagent, even N=1; `refs/qa.md` isolation rules) gets the current full plan, the full ledger, and the current contents of each listed delivery file. Pass absolute paths (include the package root so `./artifacts/` tokens resolve) or inline contents; the reviewer must read the real current files. It verifies every task's AC against the real files and returns `pass` or `issues` with `path:line` evidence. It skips a `## After merge` section of the plan: its bullets are checks that cannot run before merge and are not task acceptance criteria. Missing or unverifiable evidence → `issues`, as `refs/qa.md` (Managed FINAL review) defines it. For a user-accepted gap, verify the current outcome still matches the recorded scoped acceptance and cite the unmet AC honestly; any new or changed unaccepted gap → `issues`. Do not mark unmet AC as met or change the non-compliant task verdict. The reviewer applies the FINAL derived test of `refs/qa.md`: a notes entry whose answers are all `no` is never `issues`, and a notes entry with a confirmed `yes` is `issues`.
5. Re-run step 3. If `state` changed during the review, discard the result and repeat from step 1. Otherwise append (after all task lines and the latest `PLAN:` pin):

```
FINAL: <pass|issues> evidence=<ev-list> state=<sha256>
```

**Follow-up print (record and print only).** When the final review appended `FINAL: pass`, the executor prints the follow-up lines and runs the safety scan before the helper moves the package, with this call:

```
superclaude review safety-scan <notes file>
```

On `FINAL: issues` it does neither. What is printed, and the "no notes file for T<id>" line, are the ones the Done section of the skill describes.

6. `pass` → run the helper in archive mode (no extra flag). It appends its own `ARCHIVE: start id=<id> token=<hex>` line after FINAL and moves the package; there is no later "complete" record (location is the archive state). `issues` → STOP `E-ARCHIVE-BLOCKED`; the package stays in `to-do/`; do not reopen completed tasks unless the operator says, except the recovery's own re-review of a saved-prompt task. Before that stop, when every `issues` item of the FINAL concerns a saved prompt (a template difference, a superseded prompt with no later passing saved prompt, or a missing README), the executor runs "Defective saved prompt (recovery)" from `refs/qa.md` in the same invocation and then repeats the archive gate from step 1; the recovery is idempotent (it finishes a half-done move, writes a missing README and runs a missing re-review), and the stop applies only if the recovery cannot finish or the new FINAL still returns `issues`.

`<skill base>` is the base directory the loaded skill announces (the directory holding this skill's `SKILL.md`); never hardcode a repository `src/` path. A FINAL pass is not a commit, PR, merge, release or human approval.

### Reuse scoped task acceptance

Do not ask the user for duplicate archive approval or make them hand-write records. Acceptance never waives FINAL or evidence of current outcomes, nor authorizes commit, PR, merge or release. User acceptance (Ruling): `refs/qa.md` Halt table.

The helper checks ledger ordering and unchanged verdict fields, not conversation truth or whether a user accepted changed file contents: those checks belong to the executor and fresh reviewer. Every acceptance record must precede the fresh FINAL; any later task or archive record makes FINAL stale.

### Helper, sole movement path

The helper is the **only** way a package moves. Never `mv`, `cp`, `rename`, or `mkdir` a destination. It uses Linux `renameat2(RENAME_NOREPLACE)`; unsupported platform/libc/filesystem, EINVAL, ENOSYS, EXDEV and any existing destination fail closed with the package untouched. It prints `{"status":"archived","path":"<actual done path>"}` — report that path. Non-zero exit: print stderr, the package stays in `to-do/`, no retry loops; the next attempt starts again at step 1.

### Recovery (explicit, never automatic)

An existing `.archiving` marker always stops. If a run was killed mid-archive the marker (and the evidence in `progress.md`) stays. Only after the operator confirms the original run has stopped: read the token in `<package>/.archiving/owner`, then run the helper with `--root <checkout root> --package <that package path> --clear-marker <token>` (`--root` defaults to the current directory). The helper never moves anything in that mode, and an empty token is rejected (never treated as archive mode). Owner-less marker: if `<package>/.archiving` is an empty directory with no `owner` file (a crash between creating the marker and writing its token), the helper cannot clear it. Only after the operator confirms the original run has stopped, remove exactly that directory with the non-recursive `rmdir <package>/.archiving` (it fails if anything is inside; never `rm -r`), then retry. Never do this to a marker that has an `owner` file or content. Ledger `ARCHIVE:` lines are never proof the owner is dead.

## Enforcement map

| Rule | Enforced by |
|------|-------------|
| detection, location resolution, ledger path, pin/re-pin, delegate roots, joins, `--no-promote`, fresh reviewer, "active all-complete" dispatch, genuine informed user confirmation and unchanged accepted outcomes | **protocol** (this Markdown; static tests only prove the wording) |
| real direct package under to-do/done, no symlink escape, schema/slug/contract, pins vs disk, every task complete (matching task Ruling for unchanged non-compliant verdict fields), FINAL pass last and bound to the current state digest, no existing marker, no-replace move, recovery token | **executable** (`scripts/archive_workspace.py`, tested in `tests/skills/test_workflow_archive.py`) |
| concurrent writers on one package, non-cooperating checkout writers | unsupported; not claimed. The retry ladder reverts a non-cooperating writer's edits to files in the task's revert domain; they are kept only in the sweep refs (`refs/retry.md`) |
| delivery files missing from every ledger `files=` field, and `./artifacts/*` content | not covered by the state digest; only the FINAL reviewer (protocol) can notice stale evidence |
| saved reviewer prompt (`<retries>/T<id>/prompt-<k>-<j>.md`) matches the reviewer template outside the slots | **protocol** (the FINAL reviewer compares them; blank-line and trailing-whitespace differences are a note; `superseded-prompts/` holds history that the FINAL checks for a `README.md` and a later passing saved prompt; no executable check can prove what a prompt contained) |
