# Wave 1: Wake and adopt

Scaffolding: this file is a placeholder. The wave body was moved out of issue 716: its first version is owned by issue 1158 and its full design by issue 1159.

Purpose: read each wake, save the per-issue state, then answer it, and adopt the claim files of the issue.
Commands: `superclaude coordinator wake-check`, `superclaude coordinator state`, `superclaude coordinator wake-ack` (verbs of SPEC FR-26; not built yet).
Template: none
Ends when: the state of the issue is saved and the ack is written after it, never before.
