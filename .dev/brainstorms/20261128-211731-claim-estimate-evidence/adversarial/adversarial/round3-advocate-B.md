# Round 3: Variant B advocate, review of A's resolutions of the invariant probe

Checked read-only at 44e877319: `refs/claim.md:61,64,70-72,82`, `refs/chains.md:11-16`, `refs/tiers.md:14-15,58`, `refs/create.md:36`, `SKILL.md:22`, `agents/issue-worker-t1.md:5,21,28`, `issue-worker-t2.md:5`, `install_skill.py:46-52`, `install_skills.py:102-104`, `test_issue_protocol.py:895-983`, `.gitignore:239-250`, `.dev/issues/721/accuracy-check.md:11`. New data from read-only `gh --repo IronbellyOrg/IronClaude` is in §4; each verdict below cites it as [D1]-[D6].

## 1. HIGH findings

**INV-001: AMEND.** Steelman: a hash mismatch fails closed to the breakdown Total, which is the pre-adoption baseline. But "a registry change and the table rebuild land in the same PR" is a promise, and the installed table changes only on `--force` (`install_skills.py:102-104`).
**ADOPT:** A pytest hashes the IronClaude registry and fails when the hash differs from the shipped table's `registry_sha256`, so no registry change merges without its rebuilt and re-accepted table (INV-003). At claim time a mismatch gives the breakdown Total, and the basis names the table date.

**INV-006: ACCEPT.** [D3]: with no registry and no ignore list, all 46 linked completed claims count 2 or more top folders. With `.dev/` and `.claude/` excluded, 41 of 46 still do. Any count without a registry rates nearly every claim complex, so "behave exactly as today" is the only safe fallback.

**INV-014: AMEND.** Steelman of (a): it keeps three words, takes the worker's hours out of the class key and changes no consumer. A's "low stakes" is wrong, though. Simple against medium picks `chains.md:11` (quick workflow, tier2 line) or `chains.md:12` (brainstorm, design, standard workflow, tier1b line), and `tiers.md:58`. [D2]: across all 87 claims, simple runs 0.1-4 h and medium 6-16 h, so a 4-hour band reproduces past labels exactly. It does so only because the rubric wrote them (`claim.md:70-71`), which proves nothing. At the switch the active-time basis lowers estimates (INV-026, A-006), which moves medium work to the quick chain.
**ADOPT:** take (a). The switch's before-and-after table (INV-026) lists, for each claim, the complexity word, the chain row and the `/model` line beside the Level. **OWNER-DECISION:** whether the band stays at 4 hours on the active-time basis. Clay decides it in the same approval as the 16-hour line.

**INV-018: AMEND.** [D4]: 41 of 46 linked claims' merged PRs carry `.dev/` paths, which make up 6826 of 7603 paths, so the ignore list is mandatory. But A's confusion table needs predicted paths for past records, and under A's own INV-039 (a) those exist only in prospective records.
**ADOPT:** The confusion table and its cap are computed on prospective shadow records (paths predicted at claim, actual paths at merge), and each such record counts toward B-R2 D8's evaluable minimum. A replay table is a sensitivity row. A test fails when any path of a dataset PR is neither mapped nor ignored nor listed as unmapped.

**INV-026: ACCEPT.** Shadow-until-switch makes FR-20/FR-21 literal, and `test_issue_protocol.py:895-927` stays untouched until the one switch commit. The route table also carries the INV-014 columns.

**INV-028: AMEND.** Steelman: with no Bash, the job cannot use `gh` or `git log` (`t1.md:5,28`). Two gaps remain:
- The Write tool refuses to overwrite a file it has not Read. On a re-claim the job's earlier output sits in `<D>` (`claim.md:43`), so the job either reads its own earlier breakdown (an anchor) or fails.
- `estimate-input.md` lives in `<D>` under `.dev/`, which A bans wholesale.

**ADOPT:** Before the spawn, the orchestrator deletes the job's output file in `<D>`, together with INV-004's delete of `estimate-input.md`. The job's allowlist names exactly `.dev/issues/*/estimate-input.md`, `<skill base>/refs/estimate.md` and the code directories.

**INV-036: AMEND (owner decision becomes ADOPT).** New evidence: the Claude Code subagent docs (code.claude.com/docs/en/sub-agents, section "Hooks in subagent frontmatter", read 2026-11-28) say that hooks defined in a subagent's file "only run while that specific subagent is active". The page also shows a `PreToolUse` validator example. A's UNVERIFIED is therefore resolved, and option (b) costs one hook script. A deny list also fails. Grep and Glob default to the working directory, and `.dev/` is not ignored by git (`.gitignore:239-250` ignores only three subfolders). So a Grep with no path reaches 1932 tracked `.dev/issues` files, 24 of them `issue-summary.md`, and 79 iteration files, including `stories/721.md:12` ("complexity: Complex").
**ADOPT:** The estimate agent's frontmatter carries a `PreToolUse` hook (script under `~/.claude/hooks/`). It refuses any Read, Grep or Glob whose path, or default working directory, falls outside the INV-028 allowlist. Unit tests feed it sample tool inputs.
Channel (5): it is not issue-specific, but its text is not "the same on every spawn" either: this spawn received session-mode text that a user switches per session. **ACCEPTED-RISK:** each shadow record stores the mode names, and the back-test splits by mode when more than one appears.

**INV-037: ACCEPT.** Under shadow, E-A is no launch input before the switch.

**INV-038: AMEND.** Steelman: `restates` closes point (4). Two gaps remain:
- The fixture names no case. The issue body says only "a small change confined to one template folder", and the accuracy check marks the case "not re-checkable" (`.dev/issues/721/accuracy-check.md:11`).
- [D5]: the count depends on how finely the registry is cut more than on the work. Under a strict proxy, 13 of 24 non-complex claims count 2 or more. Under a lenient proxy, 6 of 24 non-complex claims count 2 or more and 6 of 22 complex claims count 1 or less. Holding today's hours fixed, the lenient proxy moves the features #290 and #848 from full to worktree and #390 from worktree to full.

**ADOPT:** A PR that adds or changes the registry prints, for every completed claim in the dataset, its entry count, its word, and the Level and chain row it would get. Clay approves the registry with that table. The fixture lists the completed complex claims whose paths map to one entry; the lenient proxy gives #315, #361, #390, #450, #606 and #838. Clay names the original case if he knows it.

**INV-039: AMEND.** I back A's (a): prospective records are the primary evaluation (**OWNER-DECISION**). Two of A's UNVERIFIED points are resolved. GraphQL accepts `RENAMED_TITLE_EVENT` with `previousTitle` and `currentTitle` (queried on #721: 0 renames). `includesCreatedEdit` exists: it is true on #721's edited comment, and false on its body, which has never been edited (`lastEditedAt` null). A replay job's tools act on the parent session's folder, so a `git archive` export isolates nothing unless the hook allowlist is rooted at it.
**ADOPT:** A replay roots the INV-036 allowlist at the export. An item is reconstructible when `lastEditedAt` is null, or when `includesCreatedEdit` is true and every `userContentEdits` page was read. Any other item is unreconstructible.

## 2. MEDIUM and LOW dispositions I disagree with

| INV | A's disposition | Mine |
|---|---|---|
| 004 | delete `estimate-input.md` | **AMEND:** also delete the job's output file (INV-028) |
| 007 | retry, then STOP `E-WORKER-NO-OUTPUT` | **AMEND:** in shadow an invalid breakdown never STOPs a claim that is already assigned (Wave 3). The basis reads `estimate job: invalid breakdown`. The STOP applies only after the switch, because otherwise a shadow-only job changes claim outcomes, against INV-026 |
| 012 | "oldest `editedAt` differs from `createdAt`" means unreconstructible | **AMEND:** an item with no edits has no oldest edit; use the INV-039 rule. Pagination also covers PR files: 17 of 58 linked PRs return 100 or more files, and `gh pr view --json files` stops at 100 [D6] |

I accept all other MEDIUM and LOW dispositions.

## 3. A's amended D1-D8

- **D1** ACCEPT, plus the INV-001 test.
- **D2** AMEND: delete the output file before the spawn; under shadow, no STOP on an invalid breakdown.
- **D3** ACCEPT.
- **D4** ACCEPT.
- **D5** AMEND: the registry approval table and the named fixture (INV-038), and the INV-014 columns.
- **D6** AMEND: the hash test.
- **D7** AMEND: the frontmatter hook with an allowlist is ADOPT, not an owner decision.
- **D8** AMEND: prospective records are primary, the confusion table is computed on them, and the edit and title rules of INV-039 apply.

## 4. New evidence (read-only `gh`, 2026-11-28)

- **[D1]** There are 51 completed claimed issues: 24 complex, 19 medium and 8 simple, counted from each issue's first claim comment. Variant B's count of 18 medium and 9 simple matches reading the later text for #517, which was re-claimed from medium to simple. 46 of the 51 link a merged PR; #365, #407, #452, #571 and #647 do not.
- **[D2]** Hours by word across all 87 claims: simple 26 claims (0.1-4), medium 24 (6-16), complex 35 (3-56).
- **[D3]** No registry: every one of the 46 counts 2 or more top folders. Without `.dev/` and `.claude/`, 41 of 46 still do.
- **[D4]** `.dev/` paths appear in 41 of 46 claims, and make up 6826 of 7603 merged paths.
- **[D5]** Two proxies, not the registry, with tests ignored and `docs/` and `core/` treated as `restates`. The strict proxy has one entry per skill or command, agent, module and root file. The lenient proxy also folds the issue workers and the workflow reviser into their skills, treats root `.md` files as `restates` and counts `scripts/` as one entry.

  | Proxy | Simple (n=5) entries 1/2 | Medium (n=19) entries 0/1/2/3/4+ | Complex (n=22) entries 1/2/3/4+ |
  |---|---|---|---|
  | Strict | 3/2 | 3/5/5/0/6 | 3/5/2/12 |
  | Lenient | 3/2 | 3/12/1/1/2 | 6/6/2/8 |
- **[D6]** Full file lists needed REST pagination (`pulls/<n>/files`; the largest PR has 2831 files). My first pass through `gh pr view` hid every source path of 17 PRs behind `.dev/` paths.

What this changes: INV-006 must behave as today. INV-018 needs the ignore list and file pagination. The registry's granularity is itself a routing decision (INV-038). The 4-hour band only restates how past claims were labelled (INV-014).
