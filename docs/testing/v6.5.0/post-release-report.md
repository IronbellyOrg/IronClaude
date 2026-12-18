Status: complete

<!-- SC:POST-RELEASE:RESULT
status: partial
run_mode: additive
install_surface_class: package
report_path: /home/coder/workspaces/worktrees/IronClaude/release-6-5-0/docs/testing/v6.5.0/post-release-report.md
manifest_path: /home/coder/workspaces/worktrees/IronClaude/release-6-5-0/docs/testing/v6.5.0/post-release-manifest.json
workstream_results: {"A":{"updated":8,"created":2,"gaps":2,"verified":true},"B":{"updated":0,"created":0,"gaps":2,"verified":false},"C":{"updated":0,"created":0,"gaps":1,"verified":false}}
c_e2e_result: not-applicable
gap_list: [{"workstream":"A","gap":"6.5.0 install counts and the upgrade section come from source, not an install or upgrade run","evidence":"no v6.5.0 build was installed","remedy":"release testing install rows U1 to U3 and A1 to A4 on the release commit"},{"workstream":"B","gap":"agent-dispositions.md still names issue-judge-t1 and issue-judge-t3","evidence":"grep of docs/developer-guide/agent-dispositions.md","remedy":"read it against the removal and edit if it describes them as shipped"},{"workstream":"B","gap":"no code-contradicted sweep of the developer-guide pages changed in the range","evidence":"scan was a grep for stale tag and version claims","remedy":"a later run with scanners, or the pull request reviewers"},{"workstream":"C","gap":"every install asset is under a protected path; nothing edited, nothing run","evidence":"protect list names src/ and scripts/","remedy":"release testing install rows"}]
duration_sec: 159
-->

# Post-Release Report — `v6.5.0`

- **Version / anchor:** `v6.5.0` at `52558486afbb39c5121f05ac8253f997058fe8a2` (tag: `untagged`)
- **Baseline (diff base: the stored anchor, `--since`, or the tag):** `v6.4.1` (the baseline manifest stores no anchor commit, so the tag is the base; `tag_check=TAG_OK`)
- **Run mode:** `additive` — evidence: `docs/testing/v6.4.1/post-release-manifest.json` found by `resolve.py baseline` (`skipped_incomplete=0 skipped_no_tag=1 skipped_bad_json=0 skipped_unordered=0 behind=unknown`)
- **Needs the tag:** the install by tag name from GitHub (`pipx install ...@v6.5.0`), the tag's place on the release branch, and the GitHub release page. Lineage of the anchor commit on the default branch: `passed`.
- **Install-surface class:** `package` — `pyproject.toml` ships the `superclaude` console script and there are no deploy scripts or VM runbook
- **Date:** `2026-12-18`
- **Branch:** `clayphi/release-6-5-0` (the caller's branch; this run made no branch, commit or checkout)

## Summary

Release 6.5.0 adds `/sc:iteration-plan` and `/sc:iteration-clickup`, removes two agents (`issue-judge-t1`, `issue-judge-t3`), and changes the release commands. This run moved ten user-facing files to the 6.5.0 facts (version pins, the three "not in a tag yet" statements, the command and agent counts, an upgrade section) and added documentation for two hooks and the `asks check` subcommand that had none. Install proof is owned by release testing and the install counts for 6.5.0 are from source, so the run is `partial`. Two release-integrity findings concern the release notes and the changelog, which this run may not edit (see the gap list).

## Coverage matrix (headline)

| Capability | User doc (A) | Tech doc (B) | Install (C) |
|---|---|---|---|
| `/sc:iteration-plan` | ✅ | ✅ | n-a |
| `/sc:iteration-clickup` | ✅ | ✅ | n-a |
| `iterplan-worker` and its guard | ✅ (hook bullet created) | ✅ | n-a |
| `issue-judge-t1`/`t3` removal | ✅ (updated) | ⚠️ not re-read | n-a |
| `/sc:release-prep` docs update | ✅ | ✅ | n-a |
| `/sc:post-release` anchor route | ✅ | ✅ | n-a |
| `/sc:release-testing` Coder build | ✅ | n-a | n-a |
| `superclaude asks` decision ledger | ✅ | ✅ | n-a |
| `superclaude asks check` | ❌ → created | n-a | n-a |
| `ask-format-check.sh` hook | ❌ → created | n-a | n-a |
| Ponytail off by default | ✅ | n-a | n-a |

✅ present-and-current · ⚠️ present-but-stale or not re-checked · ❌ missing (created this run) · n-a not applicable

---

## Workstream A — User documentation

- **Scanned:** `README.md`, `docs/user-guide/**`, `docs/getting-started/**`, `docs/reference/troubleshooting.md`, `docs/reference/common-issues.md`. Evidence: grep for the new surface names and for `6.4.1` pins, counts from `git ls-tree v6.4.1` against the files at the anchor.
- **Updated:**
  - `README.md`: upgrade pin to `@v6.5.0`, the 6.5.0 additions and removals, link to the 6.5.0 release notes.
  - `docs/user-guide/agents.md`: `iterplan-worker` and the two removals now say 6.5.0; 44 agent files (45 at `v6.4.1`, +1, -2).
  - `docs/user-guide/commands.md`: last-updated line, 44 commands, two rows and two status lines changed from "not in a tag" to "new in 6.5.0", one stale "added after v6.1.0" label on `/sc:release-testing` corrected to 6.4.0.
  - `docs/user-guide/cli-groups.md`: group count line (21, `cli/main.py` unchanged since 6.4.1).
  - `docs/getting-started/installation.md`, `quick-start.md`, `upgrading.md`, `docs/reference/troubleshooting.md`, `docs/reference/common-issues.md`: version pins to 6.5.0; `upgrading.md` also gained the "From 6.4.1 to 6.5.0" section and see-also entry.
- **Gaps found:** `superclaude asks check` and the `ask-format-check.sh` hook had no user documentation.
- **Created:** the `check` row of the `superclaude asks` table in `cli-groups.md`; the bullets for `ask-format-check.sh` and `iterplan-worker-guard.sh` in `freshness-hooks.md`, derived from the script headers and `commands.py:270`.
- **Verification:** inline: every edited claim was re-read against its source (agent files at the anchor, `hooks.json`, the hook script header, `install_retired_data.py:34-35`). Counts: commands 45 files less `README.md` = 44, agents 44, skills 35, all counted from files, not from an install run.

## Workstream B — Technical documentation

- **Scanned:** `docs/developer-guide/**` and `docs/reference/**` by grep for stale tag and version claims; `docs/designs/**` read as history and not edited.
- **Stale claims reconciled:** none found by that grep.
- **Updated:** none.
- **Gaps found:** `docs/developer-guide/agent-dispositions.md` still names `issue-judge-t1` and `issue-judge-t3`; it was not read against the removal. No code-contradicted sweep of the developer-guide pages that feature pull requests changed.
- **Created:** none.
- **Verification:** none beyond the grep: workstream B is not verified.

## Workstream C — Install & deploy (e2e-validated)

- **Surface class:** `package` — evidence: `pyproject.toml` with the `superclaude` console script, `update.sh`, no `deploy/` or VM runbook.
- **E2E target:** none (anchor route).
- **Result:** n-a: install proof owned by release testing, rows U1 to U3 and A1 to A4, on the commit that holds these edits.
- **Transcript:** none.
- **Updated/created scripts:** none. Every install asset in the delta (`install_hooks.py`, `hooks.json`, `user_settings_defaults.json`, `install_retired_data.py`) is under a protected path, so a change they need would be a gap, and none was found.

### E2E transcript

```text
No install was run on this route. Install proof is owned by release testing, rows U1 to U3 and A1 to A4.
```

---

## Honest gap list (all workstreams)

| # | Workstream | Gap | Evidence | Proposed remedy |
|---|---|---|---|---|
| 1 | A | The 6.5.0 install counts (`installation.md`, `upgrading.md`) are counted from source files, not an install run | `ls src/superclaude/commands`, `ls src/superclaude/agents`, skill folders at the anchor | Release testing install rows on the release commit; correct the counts if they differ |
| 2 | A | The "From 6.4.1 to 6.5.0" section of `upgrading.md` was not checked by an upgrade run (what the installer retires, keeps and saves) | no install was run | Same rows; the section says UNVERIFIED |
| 3 | B | `agent-dispositions.md` still names `issue-judge-t1` and `issue-judge-t3` | grep in `docs/developer-guide/agent-dispositions.md` | Read it; edit if it describes them as shipped |
| 4 | B | No code-contradicted sweep of developer-guide pages changed in the range | the scan was a grep for stale pins | A later run with scanners, or the pull request reviewers |
| 5 | C | All install assets sit under protected paths; nothing edited or run | protect list: `src/`, `scripts/` | Release testing install rows |
| 6 | Release integrity | `docs/releases/v6.5.0.md` says "Nothing is removed" and "Fully backward compatible", but two agents are removed | `git ls-tree v6.4.1 src/superclaude/agents/` against `ls src/superclaude/agents`; the 6.4.0 changelog says a removed agent counts as a breaking change | The owner decides the wording and whether the version number is still right; change the notes and changelog in the prep pull request (protected here) |
| 7 | Release integrity | The 6.5.0 section of `CHANGELOG.md` has no entry for the related-issue check change (issue 963), the decision ledger commands (issue 989) or the ask format hook (issue 1298) | `git log v6.4.1..52558486a`, `src/superclaude/cli/asks/decision_commands.py`, `hooks/scripts/ask-format-check.sh` | Add entries in the prep pull request (protected here) |

## Artifacts

- Report: `docs/testing/v6.5.0/post-release-report.md`
- Manifest: `docs/testing/v6.5.0/post-release-manifest.json`
- Audit log: `docs/testing/v6.5.0/audit.log`
- E2E transcript(s): none

## Suggested next step

Nothing to run: the caller commits these edits.
