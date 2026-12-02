# Launch surface and open research (Task 1)

Searched on 2026-12-02 in this checkout only (no other repository was read or touched), by Grep over the whole repository excluding `.dev/`, `.venv/`, `.git/` and `.claude/`, for `COORD-`, `ORCH-<`, "standing coordinator", "standing-coordinator", "coordinator prompt" and "coordinator launch", plus a read of `docs/designs/issue-watcher-zero-setup-coder-handoff.md` and `docs/designs/orchestrator-mode.md`.

## In-repo coordinator-prompt builders

None exists in this repository. No file under `src/superclaude/commands`, `src/superclaude/skills` or `src/superclaude/cli` renders a coordinator's own initial or standing prompt.

## Standing-coordinator builder outside this repository

Not known yet. `docs/designs/issue-watcher-zero-setup-coder-handoff.md` row R17 and section 5 say the session is named `COORD-<RepoName>` and "starts from the standing prompt of section 5", and section 1 assigns the session and its prompt to the Coder template (Coder issue 516). That code lives outside this repository and was not read, by instruction. Its path, current prompt text and tests are Not known yet. Coordinator launch-prompt coverage was therefore not claimed by this work when it was written. Update after archive (2026-12-02), relayed by the owner and not read here: the Coder coordinator says the standing prompt is the `PROMPT_TEMPLATE` heredoc of `templates/VSCode-AIDev02/image/bin/coordinator-ensure` in the Coder repository (lines 33-38, three paragraphs, owned by Coder) and that its third paragraph points coordinators to `WORKER-CONTRACT.md` section 4, so WC-18 reaches them without a Coder change. That claim is UNVERIFIED here (the Coder repository was not read); the owner decides whether it satisfies acceptance criterion 2 of issue 725.

Correction (2026-12-02, relayed): the Coder coordinator quoted the pointer (`coordinator-ensure` line 37) as naming the subsection "Issue pipeline duties" of section 4, not all of section 4. The first sentence of that subsection in `src/superclaude/core/WORKER-CONTRACT.md` now says WC-18 applies to every duty listed there, and a contract test pins it. What is still missing, and cannot be checked from this repository: a test of the produced coordinator prompt, and a read of the Coder file itself. Owner decision (2026-12-02, via the coordinator): criterion 2 stays with the owner, who asked for more context before accepting it.

Owner decision d6, "accept" (2026-12-02 13:19 UTC, via the coordinator): criterion 2 of issue 725 is accepted as met through the Issue pipeline duties pointer, with the caveat that no real Coder coordinator prompt has been launched to check it. Issue 725 stays open for the real-prompt check and the four research points. This replaces the earlier hold.

## Files that are not coordinator builders

The Constraints name four work-agent files; their test is listed too, so five paths in all:

- `src/superclaude/cli/issue_pipeline/brief.py` and `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` build a work agent's Task brief.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` render the issue work agent's launch prompt; the agent reports back to its coordinator.
- `tests/issue_pipeline/test_brief.py` tests the brief builder.

A bound worker must not contact a peer, so none of these gets the peer-first rule.

## Design documents read

- `docs/designs/orchestrator-mode.md`: no peer rule (Grep for "peer", "other project", "another project", "ListAgents" found nothing).
- `docs/designs/issue-watcher-setup.md` line 686 lists `coordinator` (`COORD-<RepoName>`) as a session kind and nothing more.

## The four open research points (open, not decided here)

| Point | What was verified | What was not |
|---|---|---|
| Reliable peer discovery; `ORCH-<Repo>` today versus target `COORD-<Repo>` | The target name `COORD-<RepoName>` is specified in the Coder handoff design (R17, section 5). The string `ORCH-<Repo>` as a session name appears nowhere in this repository. | Which name a live coordinator has today; any listing command or its output. |
| Whether a reply wakes a waiting coordinator | Nothing in this repository states wake-up behavior for peer messages. | Any live behavior. |
| Held messages between sessions in different permission modes | Nothing in this repository states it. | Any live behavior. |
| Whether a hook can enforce the rule | No peer-first hook was found in this repository. | Whether one is feasible or cheap. |

The rule text written by Tasks 2 and 3 therefore names no discovery command, no fixed wait, no wake-up guarantee and no permission-mode behavior.
