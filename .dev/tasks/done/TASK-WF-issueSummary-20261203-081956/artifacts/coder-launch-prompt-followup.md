Suggested title: Coordinator launch prompt: call the `sc-coordinator-protocol` skill first so the Orca orchestration guide is loaded at startup (linked to IronClaude issue 785)

## What was tried

IronClaude issue 785 adds a coordinator startup skill, `sc-coordinator-protocol`. Its Wave 0 runs a small loader that reads the orchestration guide of the Orca version that is actually running, and it stops without starting any worker when that guide cannot be read. The skill, its loader and its tests are done in IronClaude. The skill only helps if the coordinator's launch prompt calls it first. The worker that built it could not check the Coder repository and does not write to GitHub, so this follow-up is drafted here and not filed. The IronClaude coordinator files it.

## Relevant files and links

- Coder: `templates/VSCode-AIDev02/image/bin/coordinator-ensure`, the place the launch prompt is built. This path comes from the issue comment of 2026-12-02 on IronClaude issue 785 and was not checked from the IronClaude repository, so confirm it before editing.
- IronClaude issue 785: https://github.com/IronbellyOrg/IronClaude/issues/785
- The skill, once IronClaude installs it: `~/.claude/skills/sc-coordinator-protocol/SKILL.md`, with its Wave 0 rules in `refs/wave-0-load-guide.md` and the loader in `scripts/load-guide.sh`. The loader exits 0 with the guide text, 3 when the Orca command is missing, fails or times out, and 4 when the text is empty. On 3 or 4 the coordinator starts no worker and reports the refusal code to the person.
- A launch prompt that skips the skill leaves the guide unloaded, and the coordinator would then start workers without it. That is the gap this change closes.

## Done when

- The coordinator's launch prompt names the `sc-coordinator-protocol` skill as its first step, so Wave 0 runs before any `worker-start`, `task-create` or `dispatch`.
- A coordinator started on an Orca that cannot print its guide stops at Wave 0 and reports the refusal instead of dispatching work.
- The change links to IronClaude issue 785, and the IronClaude coordinator has recorded the Coder issue or pull request number on issue 785.

## Who it is for

The person or agent who maintains the Coder `coordinator-ensure` launch prompt. The IronClaude coordinator files this issue in the Coder repository and links it from IronClaude issue 785.
