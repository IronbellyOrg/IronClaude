---
name: post-release
description: "Post-release follow-through: synchronize and create a shipped version's entire external surface — user docs, technical docs and install/deploy scripts (validated by real end-to-end runs). Runs AFTER the release step tags a version."
category: documentation
complexity: high
allowed-tools: Read, Glob, Grep, Skill
mcp-servers: []
personas: [scribe, devops, qa, analyzer]
---

# /sc:post-release - Post-Release Follow-Through

## Required Input

- A release `<version>` that has an existing tag (e.g. `v1.4.1`). This command runs **after** the release step tags the version.

```bash
/sc:post-release <version> [options]
```

## Usage

```bash
# Basic: bring the external surface of a tagged release current
/sc:post-release v1.4.1

# Send artifacts to an explicit output directory
/sc:post-release v1.4.1 --output docs/testing/v1.4.1/
```

## Options

| Flag | Required | Default | Description |
|------|----------|---------|-------------|
| `<version>` | Yes | — | An existing release tag (e.g. `v1.4.1`) |
| `--output` | No | `docs/testing/<version>/` | Output directory for report and manifest |

## Behavioral Summary

Drives three workstreams over the tagged release, each following **scan → consolidate → update → create → verify**:

- **A — User documentation**, **B — Technical documentation**, **C — Install & deploy scripts** (proven by a real end-to-end run).

Auto-detects **ground-up vs additive** mode from prior manifests, anchors every scan to the **tagged commit** (not the working tree), classifies the install surface into one of four classes (`vm-e2e`, `local-deploy`, `package`, `no-install-surface`), and writes a manifest that makes the next release additive. Honesty is the whole point: a documented gap or a genuinely-failing install is a correct outcome, never fabricated coverage.

## STOP rules (checked before Activation)

Print the usage block and stop, with no write, for: no `<version>`; an unknown flag; a repeated flag; a flag with no value (`--output` needs a directory).

## Examples

### Ground-up first run

```bash
/sc:post-release v1.0.0
```

### Additive follow-up with explicit output dir

```bash
/sc:post-release v1.4.1 --output docs/testing/v1.4.1/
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

## Related Commands

| Command | Integration | Usage |
|---------|-------------|-------|
| `/sc:release` | The step before this one | `/sc:release <X.Y.Z>` tags the version and merges it back; run `/sc:post-release` after it |
| `Skill sc:post-release-protocol` | Activation target | Full Wave 0–5 post-release protocol |
