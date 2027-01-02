---
title: "IronClaude Installed Layout"
description: "Where the installer puts commands, skills, agents, rules and templates."
id: "directory-structure-reference"
sidebar_position: 1
created_date: "2025-10-29"
last_updated: "2026-12-27"
version: "6.0"
draft: false
content_status: "Published"
tags:
- directory-structure
- reference
content_type: "Overview"
target_audience:
- Developer
- AI
owner: "framework-team"
autogen: false
autogen_method: ""
autogen_source: []
autogen_version: ""
ai_model: ""
model_settings: ""
source_references: []
related_links:
- text: "IB Agent Core"
  link: "~/.claude/rules/core/ib_agent_core.md"
- text: "File Conventions"
  link: "~/.claude/rules/core/file_conventions.md"
related_task_id: []
review_info:
  last_reviewed_by: ""
  last_review_date: ""
  next_review_date: ""
---

# IronClaude Installed Layout

This file is read on demand. Nothing loads it automatically.

## Installed files

```
~/.claude/
├── commands/sc/        # /sc: commands
├── skills/<name>/      # protocol skills (SKILL.md and refs/)
├── agents/             # agent definitions
├── rules/
│   ├── core/           # core rules, this file included
│   ├── contextual/     # context rules
│   └── prompts/        # worker and reviewer prompts
├── templates/          # task and document templates
├── hooks/              # hook scripts
└── *.md                # core documents, for example HOW-WE-WORK.md
```

## In a project

```
.dev/tasks/to-do/<id>/   # planned work, written by /sc:workflow
.dev/tasks/done/<id>/    # finished work, moved by /sc:implement
```
