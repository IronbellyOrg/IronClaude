# ROUND 2.5: INVARIANT PROBE, FAULT-FINDER AGENT

You are an independent fault-finder. Your job is NOT to advocate for any variant. Your job is to find invariant violations, boundary-condition errors and hidden assumptions in the EMERGING CONSENSUS of a debate between two review cards about one implementation plan.

Folder (all debate files): `/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/adversarial/adversarial/`

Read: `diff-analysis.md`, `round-1.md`, `round-2-variant-1.md`, `round-2-variant-2.md`, and the two cards `variant-1-original.md` and `variant-2-original.md`. You may also read, under `/home/coder/workspaces/worktrees/IronClaude/issue-1853/`: the plan `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md`, its requirements `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md`, the two guard scripts under `src/superclaude/hooks/scripts/` and the test files under `tests/hooks/` that the cards cite.

EMERGING CONSENSUS (both advocates, after Round 2, 9 of 9 diff points agreed):

1. The merged review FAILS the plan with two blocking findings, to be repaired together:
   - C-001, Blocking (Decision): Task 1 files the swapped timing rows under "must fail today" (plan lines 44, 50, 72), but each starts with a push that is already refused, so the fail-first acceptance line cannot be met. Repair: separate rows that newly fail from rows that already pass before and after.
   - C-002, Blocking (Decision): the guard checks nothing above 65,536 bytes (guard lines 537-538); the new timing row (plan line 68) is 80,019 bytes and most swapped timing rows are over too, so the timing test never times the new name. Repair: every timing row under 65,536 bytes in each name form (for example 3,000 repeats, 48,019 bytes).
2. Three Medium findings:
   - C-003: Task 2 does not require the path form of every swapped worktree row (requirements line 104 against line 55). Repair: Task 2 reuses Task 1's two-form helper over the swappable rows.
   - C-004: Task 6 depends on Task 4 only but its test run needs Task 5. Repair: add Task 5.
   - C-005: lines 84, 1494 and 1698 of the technical reference still say the gap is open after Task 7. Repair: fix them or record a follow-up.
3. A-001 (shared assumption) is QUALIFIED: kept timing rows do a job only when under 65,536 bytes.

INSTRUCTIONS. Systematically probe each of the 6 categories below. For each, identify specific assumptions in the consensus that could be violated.

CATEGORY 1: STATE VARIABLES. What state is implicitly assumed to persist between operations? Are there initialization assumptions that could be violated? Do agreed approaches assume state managed differently by the variants?

CATEGORY 2: GUARD CONDITIONS. What preconditions does the consensus implicitly rely on? Are there missing null, empty or boundary checks? Do guard conditions contradict assumptions elsewhere?

CATEGORY 3: COUNT DIVERGENCE. Are bounds inclusive or exclusive consistently? Do count calculations agree across consensus points? Are there off-by-one risks? (Recompute the byte counts; check whether the limit is "greater than" or "at least", and what is counted.)

CATEGORY 4: COLLECTION BOUNDARIES. What happens when collections are empty? Are single-element edge cases handled? Are there implicit ordering or uniqueness assumptions?

CATEGORY 5: INTERACTION EFFECTS. Do any two agreed changes interact in untested ways? Are there ordering dependencies between changes? Could the combined repairs conflict (for example the path-form repair of C-003 with the size limit of C-002, or with rows that are already refused today)?

CATEGORY 6: SUFFICIENCY CHALLENGE. Name at least one downstream condition that, if true, would falsify the claim that the consensus repairs ALONE make the plan pass review (no blocking defect left). If no such condition exists, prove it by citing a source-file enumeration or invariant; do NOT assert "no such condition" without evidence. For each gate between a repair and the acceptance line it serves, has the repair been shown to pass it? No branch-trace artifact exists for this debate, so give an inline enumeration in EVIDENCE.

OUTPUT FORMAT (one entry per finding, as a markdown table row or a block):

ID: INV-NNN (sequential from INV-001)
CATEGORY: state_variables | guard_conditions | count_divergence | collection_boundaries | interaction_effects | sufficiency_challenge
ASSUMPTION: the specific assumption being probed
STATUS: ADDRESSED (the consensus handles it) | UNADDRESSED (it does not)
SEVERITY: HIGH (correctness risk) | MEDIUM (robustness risk) | LOW (style or preference risk)
EVIDENCE: a specific reference to the debate transcript, the diff analysis, or file lines you read

A finding in CATEGORY 6 with STATUS UNADDRESSED and no enumerated evidence is itself a fault of the debate.

Limits: read-only. Use only Read, Grep and Glob. Run no shell command, change no file, send no message. Your reply text is your whole output. Zero findings in a category is a valid answer; say what you checked.
