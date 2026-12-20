---
name: release-pipeline
description: "Start or resume a release through the merge of the Coder pin pull request"
category: workflow
complexity: standard
mcp-servers: []
---

# /sc:release-pipeline

## Usage

`/sc:release-pipeline` takes no arguments. Run it once in your own IronClaude session. After an interruption, the same command finds unfinished work from git and GitHub.

It prepares a temporary checkout and runs prep, testing and release. These stages can commit, push, open and merge pull requests, file and close issues, build the test template, tag and publish. The pipeline starts the Coder pin workflow if needed. It waits in the background for the prep merge and for a person to approve held Coder checks and merge the pin request. It never approves or merges that request itself.

## Stop before activation

Reject any argument, worker invocation or request other than a person's explicit invocation. State the reason and do nothing else.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:release-pipeline-protocol

Do not run the stages from this command file. Use `~/.claude/skills/sc-release-pipeline-protocol/SKILL.md` first, then `.claude/skills/sc-release-pipeline-protocol/SKILL.md` in a development checkout. Return the pipeline result, including any work left for a person.
