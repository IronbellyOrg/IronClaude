---
name: post-release
description: "Post-release follow-through: synchronize and create a version's entire external surface: user docs, technical docs and install/deploy scripts (validated by real end-to-end runs after the tag). Runs before a version is tagged, anchored on a commit (`/sc:release-prep` starts it itself), or after it is tagged as a repair."
category: documentation
complexity: high
allowed-tools: Read, Glob, Grep, Skill
mcp-servers: []
personas: [scribe, devops, qa, analyzer]
---

# /sc:post-release - Post-Release Follow-Through

## Required Input

- A release `<version>` (e.g. `v1.4.1`) and either an existing tag (the repair run) or `--anchor <commit>` (the before-tag run).

```bash
/sc:post-release <version> [options]
/sc:post-release drift --manifest <path> --head <ref>
```

## Usage

```bash
# Basic: bring the external surface of a tagged release current
/sc:post-release v1.4.1

# Send artifacts to an explicit output directory
/sc:post-release v1.4.1 --output docs/testing/v1.4.1/

# Before-tag run, as release prep starts it: anchored on a commit, some files left alone
/sc:post-release v1.4.1 --anchor <commit> --output docs/testing/v1.4.1/ --protect CHANGELOG.md,pyproject.toml

# Drift: the read-only list of what changed after the docs update
/sc:post-release drift --manifest docs/testing/v1.4.1/post-release-manifest.json --head <sha>
```

## Options

| Flag | Required | Default | Description |
|------|----------|---------|-------------|
| `<version>` | Yes | none | A release version (for example `v1.4.1`): an existing tag, unless `--anchor` is given |
| `--output` | No | `docs/testing/<version>/` | Output directory for report and manifest |
| `--anchor <commit>` | No | none | Run before the tag, anchored on this commit |
| `--since <commit>` | No | none | Start the delta at this commit instead of the stored anchor or the tag |
| `--protect <paths>` | No | none | One comma-separated value; a path ending in `/` is a folder. Every agent of the run treats the listed paths as read-only |
| `drift` | No | none | First word: run only the read-only drift list, with no wave and no write |
| `--manifest <path>` | With `drift` | none | The manifest whose docs commit is the base of the list |
| `--head <ref>` | With `drift` | none | The commit to compare with |

## Behavioral Summary

Drives three workstreams over the release, each following **scan → consolidate → update → create → verify**:

- **A — User documentation**, **B — Technical documentation**, **C — Install & deploy scripts** (proven by a real end-to-end run).

Auto-detects **ground-up vs additive** mode from prior manifests, anchors every scan to the **tagged commit**, or to the `--anchor` commit before the tag (never the working tree), classifies the install surface into one of four classes (`vm-e2e`, `local-deploy`, `package`, `no-install-surface`), and writes a manifest that makes the next release additive. Honesty is the whole point: a documented gap or a genuinely-failing install is a correct outcome, never fabricated coverage.

With `--anchor` it runs no install and commits nothing; install proof is release testing's.

## STOP rules (checked before Activation)

Print the usage block and stop, with no write, for: no `<version>` (a `drift` call takes none); an unknown flag; a repeated flag; a flag with no value (`--output` needs a directory); `drift` without both `--manifest` and `--head`; `--manifest` or `--head` without `drift`; `--anchor`, `--since`, `--protect` or `--output` together with `drift`; an `--anchor` value that is empty.

## Examples

### Ground-up first run

```bash
/sc:post-release v1.0.0
```

### Additive follow-up with explicit output dir

```bash
/sc:post-release v1.4.1 --output docs/testing/v1.4.1/
```

### Before-tag run

```bash
/sc:post-release v1.4.1 --anchor <commit> --protect CHANGELOG.md,pyproject.toml
```

### Drift

```bash
/sc:post-release drift --manifest docs/testing/v1.4.1/post-release-manifest.json --head <sha>
```

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:post-release-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in the protocol skill.

## Boundaries

**Will:**

- Provide the interface only: required input, usage, options, examples, and the Activation handoff to `sc:post-release-protocol`.
- Point new users at `/sc:post-release` as the primary surface.

**Will Not:**

- Contain the three-workstream protocol body, lazy ref-loading instructions, return-contract fields, or the `SC:POST-RELEASE:RUN` / `SC:POST-RELEASE:RESULT` machine-readable headers — those live only in the protocol skill.
- Fabricate coverage, expected results, or an e2e pass; mark a workstream "done" without evidence.
- Write source/docs/scripts before the consolidated-plan gate (the two stub output files are the one named exception), or let a read-only scanner mutate the repo.
- Commit, push, open a PR, provision a VM, or run installs against a shared/real target without confirmation (or standing authorization).
- Stage a host repo's machine-generated / sync-output directories, retarget a PR at anything other than the repo's own `origin`, or write secrets into any artifact.
- Run as a worker. This command is never a worker command: it is on the never-as-worker list and runs only in a person's own session.
- Print a command for a person to run it: its callers start it themselves.

## Related Commands

| Command | Integration | Usage |
|---------|-------------|-------|
| `/sc:release` | Has no docs step. Run this only as a repair after the tag | `/sc:release <X.Y.Z>` tags the version and merges it back |
| `/sc:release-prep` | Runs this command itself, with `--anchor`, before its pull request opens | `/sc:release-prep <X.Y.Z>` |
| `/sc:release-testing` | Runs the read-only `drift` route at the go decision | `/sc:release-testing` on the prep commit |
| `Skill sc:post-release-protocol` | Activation target | Full Wave 0–5 post-release protocol |
