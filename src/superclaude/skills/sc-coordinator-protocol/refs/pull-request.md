# Wave 6: Pull request

Scaffolding: this file is a placeholder. The wave body was moved out of issue 716: its first version is owned by issue 1158 and its full design by issue 1159.

Purpose: tell a worker that finished /sc:implement to run /sc:pr-submit --monitor 3 after the scope check (WC-23 of the worker contract, standing order O2) and watch the reviews; when the owner approved the pull request and the worker's launch guard blocks it, the coordinator commits the staged files, pushes normally and opens the pull request itself (standing order O3).
Commands: `/sc:pr-submit --monitor 3` (run in the worker's own top-level session after O2, or by the coordinator under O3), `superclaude coordinator state` (SPEC lines 154 to 156; the coordinator verb is not built yet).
Template: none
Ends when: the pull request is open on the fork and its review watch is armed; merging follows standing order O5 (the owner's own pull requests only; every other one stays the owner's).
