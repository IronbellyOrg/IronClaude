# Additive-Diff Procedure

How the **additive** run mode works — the incremental path taken when a prior `post-release-manifest.json` exists. The goal is simple and worth protecting: **touch only what changed since the last release.** Rewriting unchanged docs and re-running unchanged installs wastes effort, churns diffs, and invites regressions. The manifest is what makes "only the delta" possible.

## When this path runs

Mode detection (in SKILL.md) found a prior manifest. Read it. It tells you the last release's `version`/`tag`, the `install_surface_class`, and — per workstream — the files touched/created, the feature inventory, and the coverage checklist. That prior state is your baseline.

## Which manifest is a baseline

Only a manifest whose `status` is `complete`, or one that has no `status` key and `schema_version` 1 (a schema 1 manifest was written once, at the end of its run), can be the baseline. A complete manifest that records a red install, a `failed` or `unverified` lineage or open gaps stays usable: honest results are the point of the manifest. An `incomplete` manifest, the stub of an interrupted run, is never a baseline. The return contract's `partial` means the run finished and recorded everything it could, so its manifest is `complete`. `scripts/resolve.py baseline` applies these rules: it picks the highest tag strictly below `<version>` (a prerelease tag such as `v6.2.0-rc.1` sorts below its release and above the release before it) and breaks a tie between two manifests of one tag by the later `generated_at`, compared as a point in time (a zone is honored, a time with no zone counts as UTC, and text that is not an ISO 8601 time sorts last), then by path.

## Diff base

The base of the diff is, in order: the `--since` commit when the run was given one; else the baseline manifest's stored `anchor_commit` when `baseline` says `anchor_check=OBJECT_OK`; else the baseline tag when its `tag_check=` word says it can be used; else there is no base and the workstream runs ground-up. A stored anchor whose object is missing (`anchor_check=OBJECT_MISSING`) makes the workstream ground-up, never a diff from the tag: the tag's tree already holds every release-testing fix, so a diff from it would skip what merged between the old anchor and the tag.

The previous sync's own edits are not new delta every release, and they are left out by content, not by path. A path that the baseline manifest's `updated` or `created` list names, or that sits in its output folder, contributes only the changes made after the commit that added the baseline manifest (diff that path from that commit, not from the base). A path the baseline did not write is diffed from the base as usual, so a later real change to a file the previous sync also wrote is never hidden.

## Step 1 — Establish the delta

Compute what changed between the previous release and this one from two sources:

1. **Code diff:** `git diff <prev_base>..<this_ref> -- ':(top,exclude).dev'` (name-only first to scope, then per-file where a workstream needs detail; `.dev/` holds working records, so every path under it is left out), where `<prev_base>` is the diff base of the "Diff base" section below and `<this_ref>` is this release's tag or, before the tag, its anchor commit. Call the range `<prev_base>..<this_ref>`. When the base is `<prev_tag>`, it is the published tag (`tag_check=TAG_OK`, or fetched by `lineage <prev_tag>` as Wave 1 of the skill says). This is the ground truth for "what actually changed."
2. **Release intent:** the new version's PRD/TDD/spec under the release directory, plus every `CHANGELOG.md` section above the baseline up to `<version>`, read from the file at the scanned ref (`git show <this_ref>:CHANGELOG.md`; the headings may omit the leading `v`). This tells you *why* it changed and which changes are user- vs. sysop- vs. internally-facing.

Cross the two: the code diff catches changes the PRD forgot to mention; the PRD catches intent the diff can't express. Build a **delta feature list** — new capabilities, changed capabilities, removed capabilities — each tagged with the audience(s) it touches (user / sysop / implementer / installer).

## Step 2 — Map the delta onto workstreams

For each delta item, decide which workstreams it touches, using the manifest's coverage checklist to find the *existing* artifacts that now need attention:

| Delta item type | Workstreams to touch |
|---|---|
| New user-facing capability | A (document it), maybe C (if install/config changed) |
| Changed user-facing behavior/flag | A (update) |
| Removed capability | A (remove or mark deprecated — don't leave dangling docs/guides) |
| New/changed sysop capability | B |
| Implementation/architecture change | B (update the affected ADR/runbook/reference) |
| Install/deploy/packaging change | C (update scripts + **re-run e2e** for the changed path) |
| No external-surface effect | none — record as "internal only" so the next run knows it was considered |

Anything in the code diff that maps to **no** workstream should be explicitly logged as "internal-only, no surface impact" — that record is what stops a future run from re-investigating the same change.

## Step 3 — Incremental update (not rewrite)

For each touched artifact, make the **surgical** change the delta requires. Do not regenerate a whole doc because one flag changed. The prior manifest's per-workstream file lists tell you exactly which files the last release wrote, so you can target edits instead of re-scanning the entire surface. Still verify every edited claim against current code — surgical does not mean unverified.

For **created** artifacts (a new capability with no existing doc/guide), follow the ground-up create path for just that item.

## Step 4 — Workstream C in additive mode

Only re-run the e2e install if the install/deploy/packaging surface actually changed in the diff (or if the prior manifest recorded C as red/incomplete). If nothing install-related changed, you may carry forward the prior green result **but must say so explicitly** in the report ("install surface unchanged since `<prev_tag>`; prior green transcript carried forward, not re-run"). Never imply a fresh run happened when it didn't: that is the same honesty rule as everywhere else. On the anchor route there is no run at all; the proof belongs to release testing (see SKILL.md Wave 4). If the version number changed, at minimum re-verify the entry point reports `<version>`.

## Step 5 — Reconcile the manifest

Produce the new `post-release-manifest.json` for `<version>` by evolving the prior one:

- Carry forward unchanged entries (so the manifest stays a complete picture of the surface, not just this release's delta).
- Update entries for artifacts you touched.
- Add entries for artifacts you created.
- Mark removed capabilities so their now-deleted docs/guides aren't flagged as gaps next time.
- A manifest of `schema_version` 1 (written before the guide workstreams were removed) may carry `D_user_e2e_guides`, `E_sysop_e2e_guides` and the guide fields of its coverage checklist (any field whose name contains `guide`). Drop them when carrying entries forward; leave earlier guide folders in place as history.
- Re-open every gap of workstreams A and B that the baseline still lists as open: each becomes an item of this run's worklist, and it stays in `gaps` until a run closes it. Earlier gaps are not carried forward silently.
- Set `schema_version` to 2, `status` to `incomplete` while the run works (`scripts/resolve.py finish` makes it `complete`), and `lineage` to the result of the lineage check.
- Set `previous_version`/`previous_tag` to the baseline you diffed against, `run_mode: "additive"`, and refresh `generated_at`.
- Set `anchor_kind`, `anchor_commit` and `since`: the anchor route stores the commit it scanned as `anchor_commit` (`anchor_kind: commit`) and the `--since` commit as `since`, and that stored anchor is the next run's diff base; the tag route sets `anchor_kind: tag` and carries a stored `anchor_commit` forward unchanged.

The report still summarizes all three workstreams, but each section leads with the delta ("since `<prev_tag>`: 2 new user features, 1 changed flag, install unchanged") so a reader sees at a glance what this release moved.

## Guard against silent drift

Two failure modes to watch:

- **Missed delta** — a code change that had surface impact but wasn't mapped to a workstream. Mitigation: every diff entry that is left once `.dev/` is out must be explicitly categorized (touched-a-workstream **or** internal-only). An uncategorized diff entry is a bug in the run.
- **Stale carry-forward** — an unchanged-looking doc that's actually wrong because a *dependency* changed. Mitigation: when a delta item changes a shared surface (a flag, a default, a path), grep the carried-forward artifacts for references to it before trusting them.
