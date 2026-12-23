Status: incomplete

<!--
Template: post-release-report.md
Fill every section from real evidence. Gaps and red results are correct outcomes — report them, don't hide them (see refs/golden-rule-evidence.md).
Replace <bracketed> placeholders. Delete these comment blocks in the final file.
The first line is the run status. The run writes this file as a stub when the RUN header is emitted, and `scripts/resolve.py finish` replaces the line with `Status: complete` at the end of Wave 5. The SC:POST-RELEASE:RESULT header stays the first HTML-comment block of the finished report.
-->

# Post-Release Report — `<version>`

- **Version / anchor:** `<version>` at `<anchor_commit>` (tag: `<tag>`)
- **Baseline (diff base: the stored anchor, `--since`, or the tag):** `<prev_tag>` (or `none, ground-up run`)
- **Run mode:** `<ground-up | additive>` — evidence: `<manifest path found, or "no prior manifest → ground-up">`
- **Needs the tag:** `<what this run could not prove before a tag exists, or none>`
- **Install-surface class:** `<vm-e2e | local-deploy | package | no-install-surface>`
- **Date:** `<YYYY-MM-DD>`
- **Branch:** `<feature-branch>`

## Summary

<2–4 sentences: what shipped in this version's surface work, the headline coverage number, and the honest bottom line (e.g. "all user docs current; 1 install issue found and reported").>

## Coverage matrix (headline)

| Capability | User doc (A) | Tech doc (B) | Install (C) |
|---|---|---|---|
| `<capability>` | ✅/⚠️/❌ | ✅/⚠️/❌ | ✅/⚠️/❌/n-a |

<✅ present-and-current · ⚠️ present-but-stale (updated this run) · ❌ missing (created / gap) · n-a not applicable>

---

## Workstream A — User documentation

- **Scanned:** `<files/dirs>`
- **Updated:** `<files + one-line reason each>`
- **Gaps found:** `<capability → missing doc, with evidence>`
- **Created:** `<new files>`
- **Verification:** `<reflection/verification gate result / acceptance check>`

## Workstream B — Technical documentation

- **Scanned:** `<files/dirs>`
- **Stale claims reconciled:** `<[CODE-CONTRADICTED] → fix>`
- **Updated:** `<files>`
- **Gaps found:** `<missing ADR/runbook/reference, with evidence>`
- **Created:** `<new files>`
- **Verification:** `<result>`

## Workstream C — Install & deploy (e2e-validated)

- **Surface class:** `<class>` — evidence: `<what was found>`
- **E2E target:** `<VM coordinates (no secrets) / clean container / fresh venv / n-a>`
- **Result:** `<GREEN | RED | carried-forward | n-a | n-a: proof owned by release testing (anchor route)>`
- **Transcript:** `<path to the transcript summary; its raw: line names the full copy>`
- **Updated/created scripts:** `<files + re-validation note>`

<!-- If RED: state exactly where it failed, the error, and the suspected cause. Do NOT mark C complete. -->
<!-- If carried-forward (additive): "install surface unchanged since <prev_tag>; prior green carried forward, not re-run." -->

### E2E transcript

```text
<the transcript summary that `superclaude evidence capture` wrote, its `raw:` line (the pointer to the full copy) included. Never the full transcript. Secrets scrubbed.>
```

---

## Honest gap list (all workstreams)

| # | Workstream | Gap | Evidence | Proposed remedy |
|---|---|---|---|---|
| 1 | `<A-C>` | `<what's missing/broken>` | `<file:line / transcript>` | `<what to do>` |

## Artifacts

- Report: `<path>`
- Manifest: `<path>`
- E2E transcript summary(ies): `<path(s)>`

## Suggested next step

On the anchor route: Nothing to run: the caller commits these edits.

<Paste-ready commit/PR command, or "review the gap list before committing." Follow the skill's guardrails for THIS repo: feature branch off the auto-detected default branch; PR to the repo's own origin (resolve from `git remote -v`, never assume an owner/name); respect the host repo's own staging conventions for generated/vendored dirs; commit only when asked.>
