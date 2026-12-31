#!/usr/bin/env bash
# Hands the hook's standard input to the preflight. Never blocks the command.
command -v superclaude >/dev/null 2>&1 || exit 0
superclaude preflight troubleshoot --hook 2>/dev/null
exit 0
