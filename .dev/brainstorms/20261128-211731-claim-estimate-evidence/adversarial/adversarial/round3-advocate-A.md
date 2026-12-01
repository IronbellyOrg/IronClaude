# Round 3: Variant A advocate, resolutions of the Round 2.5 invariant probe

Checked read-only at 44e877319: `refs/claim.md`, `SKILL.md`, `refs/tiers.md`, `refs/chains.md`, `refs/create.md:36`, `templates/` (scout-report, issue-summary, claim-comment, next-steps), `agents/issue-worker-t1.md` and `-t2.md`, `cli/install_skill.py:35-55`, `cli/install_skills.py:40-104`, `test_issue_protocol.py:895-983`, `stories/721.md`. One added fact: `git ls-files .dev` lists 16750 tracked files under `.dev/tasks/`, 1932 under `.dev/issues/` and 2803 under `.dev/brainstorms/`. So `.dev/` paths appear in merged work, and past claim summaries, Complexity lines included, can be found with Grep in every checkout.

## 1. HIGH findings

### INV-001: registry version against table keys. CONFIRMED
The A-R2 D6 header has no registry field. The registry changes through its own PR, but the table changes only on a rebuild followed by a `--force` reinstall (`install_skills.py:102-104`).
**ADOPT:** The table header records the `registry_sha256` of the registry its records were keyed with. The lookup hashes the registry it reads. On a mismatch it uses no class, and the basis reads `registry changed since table <date>`. In IronClaude, a registry change and the table rebuild land in the same PR; in other covered repositories, the basis line shows the mismatch until the table is rebuilt.
*Amends D6 and D1.*

### INV-006: a repository with no registry. CONFIRMED
D5 counts unmatched paths, so `src/x.py` plus `tests/test_x.py` count 2 and the change is rated complex (`claim.md:72`). The skill is installed globally (`install_skills.py:76`).
**ADOPT:** When the repository has no registry at the fixed path, no structural count is computed. The claim behaves exactly as today (worker rubric, today's Complexity and Effort lines), and the basis reads `no subsystem registry for <repo>`. Unmapped paths are counted only inside a registered repository, where a coverage test requires every path changed by the dataset's merged PRs to be mapped, ignored (INV-018) or listed.
*Amends D5.*

### INV-014: three complexity words from a structural count. CONFIRMED
`claim.md:70-71` separates simple from medium by hours alone. A subsystem count plus the two flags gives only complex or not complex. The consumers need three words: `chains.md:11-16`, `tiers.md:58`, the spec-route line (`claim.md:61`), `create.md:36` and the Complexity field. My FR-16 ("hours never change the word") cannot hold for three words.
**OWNER-DECISION.** The options:
- (a) Complex is structural: two or more entries, or the security or data-migration flag. Otherwise the word is simple when the breakdown Total is 4 hours or less, and medium above that. The class key for the lookup is type plus `complex|not-complex` only, so the p50 never depends on the worker's hours.
- (b) A structural size fact, the predicted file count, split at a cut that the back-test fits.
- (c) Two words, with every consumer remapped.

I recommend (a). Simple and medium never pick different launch levels (`claim.md:82` treats them alike); they pick only the next-step tier and chain. So the hours band there carries low stakes, and no consumer changes. FR-16 narrows to "hours never change complex versus not complex".
*Amends D5 and the D1 class key.*

### INV-018: predicted and actual paths come from different sets. CONFIRMED
Merged work carries `.dev/` paths (the counts above), and the estimator rarely predicts them.
**ADOPT:** The registry carries an `ignore` list (at least `.dev/` and generated mirrors). One normalising function applies it to predicted paths and merged paths alike. The back-test reports a predicted-versus-actual confusion table on the `complex|not-complex` key. The pre-registration names a maximum disagreement share, set by Clay; above it, the class arm fails.
*Amends D5 and D8.*

### INV-026: new definitions and the active-time basis change routes before the edit-last step. CONFIRMED
Variant A §6 step 2 changes the definitions with "cutoff still 16", although variant A §6 itself says that changing the basis changes the rule. That was my error.
**ADOPT (shadow until the switch):** Until the switch commit, `claim.md:82` and the pinned sentences (`test_issue_protocol.py:895-927`) read Type, Complexity and Effort estimate written exactly as today, by the accuracy worker under today's rubric, with today's inputs. The estimate job's breakdown, the structural class and the lookup result are written only under `## Effort breakdown (worker estimate, not measured, not used for routing)` and in an `Estimate basis:` line, which no rule reads. The switch is one commit, made after #772 (`stories/721.md:23`). It changes the definitions, the launch inputs, the removal of the guess from the accuracy worker, the cutoff, every restated copy and the tests together. Clay approves a before-and-after route table computed over the shadow records.
*Amends D1, D3 (scope) and variant A FR-20/FR-21, which now hold literally.*

### INV-028: an estimate job limited to two files cannot predict paths. CONFIRMED
**ADOPT:** The estimate job gets a new agent file, pinned to the same tier as `issue-worker-t2`, with the tools Read, Grep, Glob and Write and no Bash, so it can run no `gh` and no `git log`. Its inputs are `estimate-input.md` and `refs/estimate.md`, both passed as absolute `<skill base>` paths, plus the code tree outside `.dev/` and `.claude/`. It writes the predicted paths for each piece. The lookup script, not the worker, assigns subsystem ids from the registry, so B-R2 D2's per-piece id is kept but computed rather than judged.
*Amends D7 and D2.*

### INV-036: the job and the filter remove anchoring. PARTLY
Channels (1) Bash and `gh` (`t1.md:5`, `:28`), (2) the files in `<D>`, (3) story files and (4) report depth are CONFIRMED. INV-028's rule closes them: no Bash, no `.dev/` (which also holds 1932 tracked issue files with other claims' Complexity lines), and no analysis report on the input list. Channel (5), the SubagentStart hook, is REFUTED as an anchor. Its text is the same on every spawn (on this spawn it injected generic policy text), so it can shift all claims alike but cannot carry one issue's guess.
**OWNER-DECISION (enforcement):** The ban on `.dev/` and `.claude/` paths for Read, Grep and Glob is only an instruction unless a PreToolUse hook scoped to this one agent refuses those paths. Whether Claude Code supports such a scoped hook is UNVERIFIED. The options:
- (a) The instruction plus detection: an audit of the job's tool calls in the session transcript (whether transcripts are kept long enough is UNVERIFIED, variant A §2). The rest is an accepted risk.
- (b) Build the hook.

I recommend (a) while the new lines are shadow-only, and (b) before the switch commit if the audit finds a `.dev/` read.
*Amends D7.*

### INV-037: E-A as the interim headline changes no launch route. CONFIRMED
My A-R2 response 5 compared E-A only with `unavailable`. I withdraw "no route changes".
**ADOPT:** INV-026's shadow rule resolves it. The E-A Total is not a launch input before the switch. At the switch, E-A becomes the headline until an arm passes, and that change is part of the one reviewed route change.
*Amends D1.*

### INV-038: dropping the hour bands and counting structure prevents the one-folder failure. PARTLY
Point (1) is closed by INV-006 and point (3) by INV-018. Point (2) is REFUTED as a defect: a split folder counting 2 is a reviewed registry decision, not a claim-time guess. Point (4) is CONFIRMED: a doc that restates many sources (`core/HOW-WE-WORK.md`) cannot be mapped to one entry by longest prefix. Point (5): the flags are today's rule (`claim.md:72`) and are kept by design.
**ADOPT:** A registry entry may be marked `restates`. A `restates` path adds 0 to the count when the change matches any other entry, and counts 1 when it does not. A regression fixture checks that the one-folder change that opened #721 counts 1 under the shipped registry. The flags are an ACCEPTED-RISK: the back-test reports the flag rate for each class.
*Amends D5.*

### INV-039: rolling-origin replay with edit history avoids leakage. CONFIRMED
**ADOPT for any replay:**
- (1) Run each replay with its working folder in a `git archive <claim commit>` export in a temporary directory. An export is not a worktree; Clay confirms that the CLAUDE.md worktree rule does not cover it. The `.dev/` ban still applies inside the export.
- (2) The replay scout adds `--until=<claim time>` to `git log`.
- (4) The title as of the claim comes from the timeline's rename events. If GraphQL does not expose them (UNVERIFIED), the item is unreconstructible.
- (5) The PR search is bounded `merged:<createdAt>..<claim time>`.
- (3) The registry and `refs/estimate.md` are written today, which is an ACCEPTED-RISK. It is detected by reporting separately the issues whose matched registry entries were added after their claim.

**OWNER-DECISION (primary evaluation):** (a) prospective shadow records, which cannot leak because each is written at claim time, but which accumulate slowly; or (b) the rolling-origin replay of D8. I recommend (a) as the primary evaluation and (b) as a sensitivity row. B-R2 D8's guard on the number of evaluable issues applies to (a).
*Amends D8.*

## 2. MEDIUM and LOW findings

| INV | Sev | Disposition | Rule |
|---|---|---|---|
| 002 | M | ADOPT | The orchestrator passes absolute `<skill base>` paths to the estimate job (no "installed copy first", `t1.md:21`). The table header carries the hash of the definitions file, and a mismatch means no class is used. |
| 003 | M | ADOPT | Adoption is a header field (`adopted_arm`, date, back-test hash). A rebuilt table starts unadopted and is adopted again only after it passes again. |
| 004 | M | ADOPT | The filter deletes `<D>/estimate-input.md` first and stamps the run's start time in it. The orchestrator checks the stamp before it spawns the job. |
| 005 | L | ADOPT | The `launch` entry in `worktree.json` stores the estimate and basis behind its level. The back-test pairs those two, not the re-claim's values. |
| 007 | M | ADOPT | The lookup script parses the pieces. A missing, empty or non-numeric piece counts as no output: retry once, then STOP `E-WORKER-NO-OUTPUT` (`claim.md:64`). |
| 008 | M | ADOPT | The breakdown has at least one piece, and every piece is above 0 (same validator). |
| 009 | L | ADOPT | With the floor unset, every class is thin. `thin` is never stored in the table; the lookup computes it from the floor in `refs/estimate.md`. |
| 010 | M | ADOPT + ACCEPTED-RISK | Mask only a closed list of patterns, pinned by fixtures: the requirement lines of #721's body survive, and `Complexity / size: Complex / L` is masked. Free prose such as "about two days" is an accepted residual, measured by the invariance fixture. |
| 011 | L | ADOPT | Compare `repositories_covered` case-insensitively, as `origin_repo.py:135` already does. A renamed repository is refused, and the basis says so. |
| 012 | M | ADOPT | Paginate every connection. An edit history whose oldest `editedAt` differs from the item's `createdAt` marks the item unreconstructible. |
| 015 | M | ADOPT | Pieces have at most one decimal place, and the script adds them with exact decimal arithmetic. |
| 017 | M | ADOPT | Score each tested issue under the key the shipped rule picks from that issue's own training set. A shipped key that was never evaluated ships as thin. |
| 019 | M | ADOPT | Every table-rebuild PR prints the class keys and p50 values that changed, and the rebuild needs re-acceptance (INV-003). No hysteresis, because it would need an invented band. |
| 020 | M | ADOPT | At n of 2 or less, print n only and no range: at n=1 the range is that one record, and at n=2 its midpoint is the median that D4 bans. |
| 021 | L | ADOPT | When n=0 at every key, the basis reads `no records for class <key>`, and D1's fallback gives the headline. |
| 023 | M | ADOPT | Zero predicted paths gives `not-complex`, with the basis `no predicted paths`. |
| 025 | M | ADOPT | The replay PR search is bounded at the claim time (INV-039 (5)). |
| 027 | M | ADOPT | In shadow: the accuracy worker owns Type, Complexity, Effort estimate and spec-route, as today; the estimate job owns the breakdown; the orchestrator writes `Estimate basis:`. After the switch: the script writes Complexity and Effort estimate, the orchestrator derives spec-route from them, and the accuracy worker reports only whether an acceptance criterion is stated. |
| 029 | M | ADOPT | The estimate job is pinned to the tier that Member users are served (`tiers.md:36`), so it needs no fallback and one model's output is back-tested. |
| 030 | M | ADOPT (CONFIRMED) | The registry lives in the repository at one fixed path named in `refs/estimate.md` (proposed `.dev/estimation/subsystems.yaml`). The skill folder holds no paths (`test_issue_protocol.py:972-983`). |
| 031 | M | ADOPT | INV-014 (a) resolves it: single-entry work over 4 hours is medium, which gets the tier1b line and the standard chain. |
| 032 | M | ADOPT | The Launch level rule takes the summary path as its input, and #773 calls it with an existing summary. No summary means the unreadable branch, which gives `worktree`. That is one rule, not two. |
| 040 | M | ADOPT + ACCEPTED-RISK | The basis prints the table's date and commit (B-R2 D6), and the lookup validates the schema and hash and treats an invalid table as no table. Delete-then-copy (`install_skill.py:47-52`) and files left behind by sync-dev are accepted, detected by the basis line and `make verify-sync`. |

## 3. Amended D1-D8 (deltas only)

1. **D1:** The headline has three phases. Until the switch commit it is today's accuracy-worker number. From the switch until an arm passes, it is the breakdown Total, which the script adds up. After an arm passes, it is the p50. The class key is type plus `complex|not-complex`. A mismatch in the registry hash or the definitions hash means no class is used.
2. **D2:** Each piece carries its predicted paths. The script assigns the subsystem ids and adds the hours exactly. There is at least one piece and every piece is above 0; an invalid breakdown counts as no output.
3. **D3:** Unchanged. Shadow lines are never launch inputs.
4. **D4:** n of 2 or less prints n only. n=0 has its own basis. `thin` is computed at lookup.
5. **D5:** The registry lives in the repository. With no registry, the claim behaves as today. One `ignore` list applies on both sides, and `restates` entries are allowed. Zero paths means not complex. Complex is structural; simple versus medium is an owner decision (I recommend the Total band at 4 hours).
6. **D6:** The header adds `registry_sha256`, the definitions hash and `adopted_arm`. A rebuild must pass the acceptance rule again.
7. **D7:** The estimate job is a new agent file with no Bash, reading the code tree outside `.dev/` and `.claude/`, with no analysis reports. How the path ban is enforced is an owner decision.
8. **D8:** Prospective shadow records are the recommended primary evaluation. Replay becomes a sensitivity row, run in a `git archive` export with `--until`, a bounded merge search, and title history. Add the confusion-table cap and evaluation under the shipped key.
