## Problem or use case

The model tiers that every Coder workspace starts with are set in `templates/VSCode-AIDev02/image/aienv.d/defaults.sh` as `T<N>Model0<M>` slots (for example `T2Model01=gpt-6.1-sol`, `T2Model02=glm-5.3`, `T2Model04=Qwen3.8-max`). When a newer flagship replaces an older one (GPT 6.2 while GPT 6.1 is listed, GLM 5.4 for GLM 5.3, Qwen4 Max for Qwen3.8 Max), someone has to notice it and then edit the slots, the checksum, the version and the changelog by hand. Nothing watches for it today.

This is the Coder half of sub-issue 4 of IronbellyOrg/IronClaude#924 (https://github.com/IronbellyOrg/IronClaude/issues/924). The IronClaude half changes `ccsession-models.json` and `MODEL-TIERS.md` there. `MODEL-TIERS.md` says a tier change must update the Coder file, the ccsession file and the page together.

## Proposed solution

1. **A daily scheduled workflow in this repository** reads the models the LiteLLM proxy offers and compares them with the model ids in the `defaults.sh` slots. A candidate is a model whose name is identical to a listed model except for a higher model number. It files one prepared issue per such model, and reuses the open one instead of filing twice (the pattern of `.github/workflows/orca-upstream-monitor.yml`, which keeps one open issue per label). It does not run the watcher and does not involve an agent.
2. **The filed issue is prepared in advance** with the `issue-watch:trigger` label, the assignee, the Project Status, and the Pipeline value `Full Submit`. `Approved` is left empty, so the only human step is the approval. The body names the old and new model, the slots affected and the placement rules; it does not apply a replace rule.
3. **After a human approves**, the issue watcher passes it to a coordinator, which claims it in the `full` plus `--submit` pipeline. The result is one pull request that changes the slot lines and their `_WINDOW` lines in `defaults.sh`, `defaults.sha256`, `VERSION` and `CHANGELOG.md`. The `central-defaults-allowlist` check must pass. An admin merges it, and `central-defaults-distribution.yml` then installs it in running workspaces within the hour, so a human must review it.
4. **Order of the changes** (owner decision): the IronClaude change reaches the IronClaude `master` branch through a release that a person triggers; then the workflow "IronClaude upstream master monitor" (`ironclaude-upstream-monitor.yml`) is dispatched by hand and opens the pin-update pull request, which is merged; then the model-update pull request of this issue is merged.

Decisions the owner gave on 2026-11-27, recorded on IronClaude#924: the watcher does not file the issue; a workflow does, and the coordinator is involved only at claim time; this repository has the same kind of workflow; this repository already has all the Project fields and the approver setup; GitHub-hosted runners can reach the LiteLLM proxy; the existing token can write; the owner decides the replace rule when reviewing the pull request; detection is by identical name with a higher model number.

## Alternatives or additional context

- Filing through `/sc:issue --create` by a coordinator was rejected: that command sets only the issue type, Complexity and the mode label, and cannot set the watcher fields (IronbellyOrg/IronClaude#773 is the open request to change that).
- Filing by the watcher was rejected by the owner.
- Open points: a flagship whose name changes in more than the number is probably not detected (assumption); this repository's existing monitors use self-hosted runners while the owner says GitHub-hosted runners can reach the proxy, so the runner is to be chosen when building; [#419](https://github.com/IronbellyOrg/Coder/issues/419) plans one central upstream monitor, so check whether this workflow stands alone or becomes part of it.
- The file path in IronClaude's `MODEL-TIERS.md` omits `/image/`; that fix is tracked on IronClaude#924.

## Relevant files and links

- Parent and sibling: https://github.com/IronbellyOrg/IronClaude/issues/924 (sub-issue 4), https://github.com/IronbellyOrg/IronClaude/issues/773.
- This repository: `templates/VSCode-AIDev02/image/aienv.d/defaults.sh`, `defaults.sha256`, `VERSION`, `CHANGELOG.md`; `.github/workflows/central-defaults-allowlist.yml`, `central-defaults-distribution.yml`, `ironclaude-upstream-monitor.yml`, `orca-upstream-monitor.yml`; `.github/contract-tests/` (the existing monitors are tested there with a stubbed `gh`).
- IronClaude: `src/superclaude/skills/ccsession-tag/ccsession-models.json`, `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, `docs/designs/issue-watcher-status-pipelines.md`.

## Done when

- The workflow files exactly one prepared issue per newer same-name model, with every watcher field set except `Approved`, and reuses an open one.
- An approved issue is claimed in `full` plus `--submit` and produces one pull request that changes `defaults.sh`, `defaults.sha256`, `VERSION` and `CHANGELOG.md`, with the allowlist check passing.
- This is shown with a controlled fake model list; no real model release is needed to test it.
- The order of the changes above is written in the filed issue and in the workflow's documentation.

## Who it is for

The coordinator that claims it through the issue watcher after the owner (Ryan, `ironbelly`) approves it. Nothing is built before that approval.

## Priority

Medium: a planned feature (no data loss, no broken gate, no workaround needed).

## Fix approach

Repo: IronbellyOrg/Coder. Base branch: `main`.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: read `ironclaude-upstream-monitor.yml`, `orca-upstream-monitor.yml` and their contract tests, and decide whether this stands alone or joins #419.
- Step 2: add the detection and issue-filing workflow under `.github/workflows/`, with the decision logic in a script that a contract test can run against a stubbed `gh` and a fake model list.
- Step 3: write the issue body template with the old and new model, the affected slots and the placement rules, and set the watcher fields on filing.
- Step 4: document the order of the changes and the manual dispatch of the monitor in the operations docs.

## Test plan

- Tests to add: contract tests under `.github/contract-tests/` for detection (higher number detected, unrelated model ignored), for filing once and reusing an open issue, and for the fields set on the issue.
- Regression gate: the existing contract tests, `central-defaults-allowlist`, shellcheck and markdownlint must pass.
- How a reviewer verifies: run the contract tests with the fake model list and read the issue the stubbed run would file.
