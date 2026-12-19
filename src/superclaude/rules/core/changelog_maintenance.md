---
title: Changelog Maintenance Rules
description: "Required process for maintaining framework changelogs following Keep a Changelog and Semantic Versioning standards. Defines mandatory changelog update process, decision matrix for detailed release files, semantic versioning rules, and GitHub release integration."
id: "changelog-maintenance-rules"
sidebar_position: 6
created_date: "2025-10-11"
last_updated: "2025-10-11"
version: 1.0.0
draft: false
content_status: Published
tags:
- changelog
- documentation
- rules
- versioning
- "semantic-versioning"
- "release-process"
content_type: Rule
target_audience:
- Developer
- SystemArchitect
- AI
- Machine
owner: "framework-team"
autogen: false
autogen_method: ""
autogen_source: []
autogen_version: ""
ai_model: ""
model_settings: ""
related_links:
- text: Master CHANGELOG.md
  link: CHANGELOG.md
- text: Changelog Template
  link: ~/.claude/templates/workflow/changelog_template.md
- text: File Conventions
  link: ~/.claude/rules/core/file_conventions.md
related_task_id:
- "TASK-CHANGELOG-20251011-155000-SystemSetup"
review_info:
  last_reviewed_by: "framework-team"
  last_review_date: "2025-10-11"
  next_review_date: "2026-04-11"
---

<!-- markdownlint-disable-next-line MD025 -->
# Changelog Maintenance Rules

## Purpose

All framework changes MUST be documented following Keep a Changelog format and Semantic Versioning standards. This ensures transparency, traceability, and proper version management.

---

## Mandatory Process

### During Development

**ALWAYS** add changes to "Unreleased" section in `CHANGELOG.md`:

```markdown
## [Unreleased]

### New: the feature in a few words
- New feature description

### Fixed: the bug in a few words
- Bug fix description
```

**Labels**: every `###` heading under `## [Unreleased]` starts with one of five labels: `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`. The release script names a heading that has none and picks no version while one exists.

---

### Before Release

#### Step 1: Determine if Detailed File Needed

Use this decision matrix:

| Size | Criteria | Create Detailed File? |
|------|----------|----------------------|
| **Tiny** | 1-2 trivial changes | ❌ No - CHANGELOG.md only |
| **Small** | 3-10 changes, single area, no breaking changes | ❌ No - CHANGELOG.md with bullets |
| **Medium** | 10-30 changes, multiple areas, OR migration needed | ✅ Yes |
| **Large** | 30+ changes, breaking changes, major features | ✅ Yes |

**ALWAYS create detailed file if:**

- New major/minor version (X.0.0 or X.Y.0)
- Breaking changes or deprecations
- New features requiring documentation
- Architectural changes
- Migration guides needed
- Performance impact > 10%
- 10+ files changed

**DON'T create detailed file if:**

- Patch fixes (X.Y.Z) with <10 changes, no breaking changes
- Single-file documentation updates, typo fixes
- Internal refactoring with no user impact, test-only changes

#### Step 2: Create Detailed File (if needed)

1. Copy template: `~/.claude/templates/workflow/changelog_template.md` (the installed copy; in an IronClaude dev checkout it is also at `.claude/templates/workflow/changelog_template.md` after `make sync-dev`)
2. Name: `vX.Y.Z.md`
3. Save to `docs/releases/vX.Y.Z.md` (tracked; `.claude/` is git-ignored, so release notes saved there are never committed)
4. Fill ALL required sections (see template)

#### Step 3: Update CHANGELOG.md

1. Move "Unreleased" items to new `[X.Y.Z] - YYYY-MM-DD` section
2. Add link to detailed file (if created):

   ```markdown
   **Detailed Release Notes**: [docs/releases/vX.Y.Z.md](docs/releases/vX.Y.Z.md)
   ```

3. Update comparison links at bottom

---

### After Release

#### Step 4: Git Tagging

```bash
git tag -a vX.Y.Z -m "Release vX.Y.Z - Brief Description"
git push origin vX.Y.Z
```

In the IronClaude repository, run `/sc:release X.Y.Z` (or Steps 4 and 5 of `docs/developer-guide/release-procedure.md`) instead of tagging from this rule.

#### Step 5: GitHub Release (if using GitHub)

**Option A - CLI** (recommended):

```bash
gh release create vX.Y.Z \
  --repo <owner>/<repo> \
  --title "vX.Y.Z - Brief Description" \
  --notes-file docs/releases/vX.Y.Z.md
```

Always pass `--repo`: in a fork, gh defaults to the parent repository. For IronClaude: `--repo IronbellyOrg/IronClaude`.

In the IronClaude repository, run `/sc:release X.Y.Z` (or Steps 4 and 5 of `docs/developer-guide/release-procedure.md`) instead of tagging from this rule.

**Option B - Web UI**: Create the release on the repository's Releases page and attach `docs/releases/vX.Y.Z.md` as the release body.

#### Step 6: Start New Unreleased Section

Add to top of `CHANGELOG.md`:

```markdown
## [Unreleased]

### New: (items will be added as development continues)
```

---

## Semantic Versioning

**X.Y.Z**: `release_prep.py propose` (run by `/sc:release-prep` with no version) picks the version and prints why. It reads the commands, skills and agents shipped at the newest release tag and at the development tip, and the `###` headings under `## [Unreleased]`.

| Part | Given when |
|---|---|
| X | Something users type or set up stops working: a removed or renamed slash command, a removed skill users type (a skill folder whose name does not end in `-protocol`), a removed or renamed command-line group or flag, a removed MCP server, or a `Breaking:` heading. Or the release is large: 20 or more headings under `[Unreleased]` that do not start with `Fixed`. |
| Y | Anything added (command, skill, agent, command-line group, flag, hook); any `New:` or `Changed:` heading; any removal users do not type (an agent, a protocol skill), under `Removed:`. |
| Z | Only `Fixed:` headings and no added or removed command, skill or agent. |

The script reads names of commands, skills and agents, so a removed command-line group, flag or MCP server reaches X through its `Breaking:` heading. Numbers do not roll over: 6.9.0 is followed by 6.10.0. A version typed after `/sc:release-prep` still works and must be above the newest release tag.

---

## Files and Locations

- **Master Changelog**: `CHANGELOG.md` (repository root)
- **Detailed Files**: `docs/releases/vX.Y.Z.md`
- **Template**: `~/.claude/templates/workflow/changelog_template.md` (in an IronClaude dev checkout also `.claude/templates/workflow/changelog_template.md` after `make sync-dev`)

---

## Enforcement

- ✅ **MUST** update CHANGELOG.md for every significant change
- ✅ **MUST** follow decision matrix for detailed files
- ✅ **MUST** use semantic versioning correctly
- ✅ **MUST** create git tags for all releases
- ❌ **NEVER** skip changelog updates
- ❌ **NEVER** use vague descriptions ("various fixes")
- ❌ **NEVER** forget migration notes for breaking changes
