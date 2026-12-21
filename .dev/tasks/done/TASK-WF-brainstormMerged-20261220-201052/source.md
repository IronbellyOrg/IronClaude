---
topic: "Sweep Engine: a root that exists in a new workspace, and scanning each new project from the moment it is cloned"
adversarial_status: pass
convergence_note: "base variant 2 (sonnet:analyzer), combined score 0.9167 vs 0.8493; Round 1 only (depth quick)"
created: 2026-12-20T18:46:00Z
---

<!-- Provenance: produced by /sc:adversarial -->
<!-- Base: Variant 2 (sonnet:analyzer) -->
<!-- Merge executor: plan refactor-plan.md, 6 planned changes -->

# SPEC: Sweep Engine workspace root and clone-time scanning
<!-- Source: Base (original, modified) - title no longer carries the "(variant 2, analyzer)" tag, because this is the merged spec -->

## Root cause
<!-- Source: Base (original) -->

The engine sees nothing because the cron gives it a root that is not a project, and the sweep derives everything it reads from the root's `.git`.

- The cron root is `${HOME}/.aidev/engine-root`, an empty folder the template creates (`/usr/local/bin/aidev-startup:182-184, 202, 207`).
- `engine tick --root` only checks that the folder exists (`src/superclaude/cli/engine/cli.py:39-44`).
- `SweepModule.gather` calls `project_scope(root)` (`sweep/module.py:269`). With no `.git` the scope is "unknown" and holds only the root (`sweep/scope.py:35-38, 79-86`).
- `_worktree_paths` then drops every Orca worktree outside that scope "without a trace" (`sweep/probes.py:1884-1886`).

Disk evidence, 2026-12-20: `~/.aidev/engine-root/.dev/sweeps/latest.json` shows "project scope: root only, identity unknown: .git not readable", `worktrees: 1` and zero sessions. The cron log shows `"status": "success", "reason_code": null`.

The wrong assumption is that a root can be a workspace-level constant. The engine's unit is one project checkout: state is keyed by that root (`engine/state.py:124-141`) and the scope comes from it. A project-free path can never satisfy that.

The seed brief needs one correction. "A sweep needs a `.git`" holds only for `sweep run` (`sweep/commands.py:114-125`). The engine path never checks it, so the tick runs, writes reports into the empty folder and reports healthy. That is a silent blind spot, not a crash.

## Design
<!-- Source: Base (original) -->

The loop lives in IronClaude. The template only points the cron at a folder that always exists.

**IronClaude**

- New `src/superclaude/cli/engine/discover.py`: `discover(workspace) -> list[Path]`. It must not import `sweep` or `asks` (`engine/worker.py:450`).
- `cli.py`: add `--workspace DIR`, exclusive with `--root`. `--root` behaves as today.
- A fan-out controller that calls the existing `run_tick(root, ...)` once per root. Each root keeps its own lock, state and worker.
- In `SweepModule.output`, reason `scope_unknown` when `ctx.scope is None or not ctx.scope.known` (`sweep/models.py:154`), so a blind scan is `degraded`, not `success`.

**Coder template (`aidev-startup`, block `aidev02-engine-tick`)**

- Replace `--root ${HOME}/.aidev/engine-root` with `--workspace ${HOME}/workspaces`, guarded by `[ -d ${HOME}/workspaces ]`. Drop the engine-root `mkdir -p`.
- `~/workspaces` is created at every boot (`aidev-startup:108-113`), so it exists before any repo.

## Discovery rule (folder scan required, Orca optional)
<!-- Source: Base (original, modified) - heading said "(folder scan, no Orca)"; Orca is now an optional second source per Change #2 -->

**Folder scan (required source)**
<!-- Source: Base (original, modified) - bullets keep the base text; the readiness test now applies to every candidate, whatever its source, per Change #2 -->

- A folder-scan candidate is a direct child of the workspace, not starting with `.`, whose `.git` is a real directory (`lstat`, not a symlink).
- Any candidate, from any source, is ready when `.git/HEAD` resolves: a 40-hex sha, or a `ref:` whose file is under `.git/refs/` or listed in `.git/packed-refs`.
- Linked worktrees have a `.git` file and are excluded; the sweep reaches them through the main checkout's scope (`scope.py:63-70`).

**Orca (optional second source)**
<!-- Source: Variant 1 (opus:architect), option G and the `discover.py` `SOURCES` shape, merged per Change #2; replaces the base paragraph "Orca is not a source in v1" -->

The folder scan stays the required source and works with no Orca. Orca cannot be the only source: it starts after the cron section (`aidev-startup:261`), and a plain `git clone` is not registered in it.

- Inside `discover.py` the sources are one tuple, `SOURCES = (orca_repos, folder_checkouts)`, the same registry shape as `MODULES` in `engine/registry.py`. A new source is one more function.
- `orca_repos` calls `engine/orca.py:orca_runner(["repo", "list", "--json"])` and keeps the entries whose `kind` is `git`.
- When that call answers within its timeout, its repo paths are added to the candidate list, and duplicates collapse by resolved path.
- When Orca fails or is slow, the folder scan alone is used, and one log line is written when this state changes.
- Discovery runs on every cron minute, so Orca's late start at boot is not an obstacle.
- The readiness test above applies to every candidate, whatever its source: a second source may list a path that is not ready.
- Why this source: it covers projects outside `~/workspaces` and nested clones (for example `~/workspaces/org/repo`) that the folder scan misses. All five Orca repos today are under `~/workspaces`, so today the folder scan alone finds them.

## Clone detection and speed
<!-- Source: Base (original) -->

The folder is read every cron minute. A new root has no state, so `is_due` returns `absent` at once (`engine/schedule.py:68-69`). Worst case is about 160 s (60 s plus the 100 s sweep timeout, `sweep/module.py:387`). Without the readiness test, a scan of a half-finished clone would postpone the real one by about 270 s (`schedule.py:75`).

## Zero projects
<!-- Source: Base (original, modified) - last paragraph appended from Variant 1 per Change #4 -->

The command prints `{"status":"no_project","workspace":"<path>","candidates":0}` and exits 0. It creates no state folder, no lock and no report. A missing or symlinked `~/workspaces` prints `no_workspace` and exits 0, matching `aidev-startup:109`, which does not use a symlink.

<!-- Source: Variant 1 (opus:architect), "Zero projects", merged per Change #4 -->
Quiet log: the command logs a line only when the discovered set changes, when a scan starts, or once an hour, so a workspace with no project does not write a line per minute. Where the last-seen set is remembered is an implementation choice; it is not a per-project state folder, lock or report, so the rule above holds.

## Sharing the 240 s budget
<!-- Source: Base (original, modified) - first paragraph replaced per Change #1; the bullets below are the base text -->

<!-- Source: Variant 1 (opus:architect), "Facts this rests on" bullet 1, merged per Change #1 -->
The 240 s kill and the tick lock belong to one `run_tick` per project root (`engine/schedule.py:30-41`, `engine/registry.py:19`); the lock file is `engine/<root-key>/tick.lock`. They are not shared between projects. The invocation's own bound (about 200 s) is a design choice of this spec, not a limit of the engine. A second cron invocation that starts while the first still runs is safe, because the per-root lock skips any project already running. Inside one invocation, projects run one after another:

- Order by `last_complete_scan_at` ascending, absent first (`state.py:183`): new clones go first, nobody starves.
- Per project `term_after_s = min(100, remaining - 35)` (sweep timeout plus the 5 s kill grace, `worker.py:57, 538`). Start no project when that is under 20.
- At most two 100 s scans fit in the 210 s usable (`registry.py:19-20`); the rest wait a minute.
- A busy root returns `skipped_overlap` at once (`schedule.py:47-50`). There is no outer lock, so a slow project cannot delay a new clone.

## State and report scoping
<!-- Source: Base (original) -->

Paths do not change: state in `~/.local/state/superclaude/engine/<sha256(resolved root)>/`, reports in `<root>/.dev/sweeps` (`sweep/commands.py:140-153`). Discovery passes the resolved `~/workspaces/<name>`, the same key as a manual `--root` run. Old engine-root state and reports stay untouched.

## Failure modes
<!-- Source: Base (original, modified) - failure modes 2 and 4 changed per Changes #3 and #5 -->

1. **Reports dirty foreign repos.** The sweep's own `git status --untracked-files=all` (`probes.py:105`) sees `.dev/sweeps/` as untracked, and only IronClaude ignores it (`.gitignore:263`). Fix: append `.dev/sweeps/` once to `<root>/.git/info/exclude`. This is a new write inside a project's `.git`, so it needs the owner's decision (see Unresolved decisions).
2. **Non-project repos get scanned.** `~/workspaces` holds three Git folders that are not Orca projects: `orchestrator-sandbox`, `rehearsal-release-testing-20261216`, `run-evidence`. <!-- Source: Variant 1 (opus:architect), `~/.aidev/engine-exclude`, merged per Change #3; replaces the base sentence "v1 scans them; no opt-out is built." --> v1 scans them unless they are listed in the exclude file `~/.aidev/engine-exclude`: one absolute path per line, matched by resolved path against the candidate list after the sources are merged. An absent file means no exclusions. Examples, the three folders found today: `/home/coder/workspaces/orchestrator-sandbox`, `/home/coder/workspaces/rehearsal-release-testing-20261216`, `/home/coder/workspaces/run-evidence`.
3. **Deleted project.** Its state folder is orphaned; no cleanup.
4. **New template, old binary.** `--workspace` is a usage error every minute. <!-- Source: Base (original, modified) - cross-reference added so this item agrees with Change #5 --> The boot-time check in Rollout order step 2 prevents this for an image whose IronClaude is older than the template.

## Rollout order
<!-- Source: Base (original, modified) - the base sentence is split into numbered steps so that step 2 can be named; step 2 extended per Change #5 -->

1. IronClaude first (`--root` unchanged, so the old cron line keeps working).
2. Then the template, whose test asserts `superclaude engine tick --help` lists `--workspace`.
   <!-- Source: Variant 1 (opus:architect), "Coder template side", merged per Change #5 -->
   At boot, the template block also runs `superclaude engine tick --help` and writes the new `--workspace` line only when the help lists `--workspace`; otherwise it writes today's line unchanged. This covers an image whose IronClaude is older than the template, in addition to the template test above.

## Acceptance tests
<!-- Source: Base (original, modified) - A7 to A9 appended per Change #6 -->

- **A1.** Empty `HOME`, empty `~/workspaces`: exit 0, `no_project`, empty stderr, engine state folder unchanged.
- **A2.** After `git clone` of a repo with 1000 or more commits, the next tick scans it: `scope.root` is the clone, "Project folders" is not "only", elapsed 160 s or less.
- **A3.** During the clone, before HEAD resolves, no state folder exists for it.
- **A4.** One project forced to sleep 100 s: a second is still scanned in the same tick; a third waits for the next.
- **A5.** `--root` on an empty folder gives `degraded` with `scope_unknown`.

<!-- Note: the base has no A6; the plan names A7 to A9, so the numbering is kept as planned -->
<!-- Source: Variant 1 (opus:architect), "Acceptance tests", merged per Change #6 -->
- **A7.** Exclude list: with `~/.aidev/engine-exclude` naming one absolute path of a ready checkout under the workspace, `discover` does not return it and the tick never scans it; with the file absent, every ready checkout is returned.
- **A8.** Orca source: an Orca repo path outside the workspace is added to the candidates; a path found by both sources appears once; when the Orca call fails, `discover` still returns the folder-scan results.
- **A9.** Template: with a stub `superclaude` whose `engine tick --help` lacks `--workspace`, the `aidev02-engine-tick` block writes today's `--root ${HOME}/.aidev/engine-root` line; with a stub that lists it, the block writes the `--workspace ${HOME}/workspaces` line.

## Not verified
<!-- Source: Base (original) -->

- Real scan time for IronClaude with 25 or more worktrees (only the 90 s budget, `probes.py:186`, and the empty root's 5 s are known).
- That git writes the branch ref only after objects arrive (A3 checks it).
- Orca load from up to four overlapping invocations.

## Unresolved decisions
<!-- Source: Plan "Unresolved" section (refactor-plan.md), recorded and not decided; Variant 1 (opus:architect) "Where I am not sure" and Base failure mode 1 are the origins -->

1. **Concurrency.** The base runs projects in sequence, with at most two 100 s scans per invocation. Variant 1 starts up to three child ticks in parallel. The default stays sequential. Measure the real scan time of a large project (see Not verified) before changing it.
2. **`.git/info/exclude` write for `.dev/sweeps/` in foreign repos** (failure mode 1). It is a new write into a project's `.git`, so it needs the owner's decision.

## Revision 1

- Replaces package: TASK-WF-brainstormMerged-20261220-185808 (archived under .dev/tasks/archive/TASK-WF-brainstormMerged-20261220-185808/)
- Review report: .dev/reflect/pre-brainstormMerged-20261220190430/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-brainstormMerged-20261220-200620 (archived under .dev/tasks/archive/TASK-WF-brainstormMerged-20261220-200620/)
- Review report: .dev/reflect/pre-brainstormMerged-20261220190430/rereview-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
