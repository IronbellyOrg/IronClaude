# Advocate brief, Round 1

You are an advocate agent in a structured adversarial debate. Your prompt tells you which variant is yours.

Files (all under `/home/coder/workspaces/worktrees/IronClaude/issue-1853/`):

- Variant 1: `.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/adversarial/adversarial/variant-1-original.md`
- Variant 2: `.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/adversarial/adversarial/variant-2-original.md`
- Diff analysis: `.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/adversarial/adversarial/diff-analysis.md`
- The plan both variants review: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md`
- Its requirements: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md`
- Code and tests the variants cite: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_require_orca_worktree_agent.py`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`

Both variants are review cards about the same plan. The debate decides which card's findings and grades are right, so that one merged review can be written.

Model: the session default. Persona: default. Custom instruction: none. Focus areas: correctness, coverage, deviation-classification (is each finding graded right: blocking or not).

RULES:
1. Argue for your variant's strengths with EVIDENCE (cite sections, quotes, file lines you have read).
2. STEELMAN the opposing variant BEFORE critiquing it.
3. Cite specific sections, quotes, or content as evidence for every claim.
4. Acknowledge genuine weaknesses in your variant honestly.
5. Address every diff point of the diff analysis by its id: S-001, S-002, C-001, C-002, C-003, C-004, C-005, X-001. For each, say which variant handles it better and why.
6. For the [SHARED-ASSUMPTION] point A-001, respond with exactly one of ACCEPT, REJECT or QUALIFY, with your reason.

STEELMAN PROTOCOL (MANDATORY). Before critiquing the opposing variant, you MUST:
1. State the strongest possible version of its argument.
2. Identify what its approach genuinely gets right.
3. Only THEN present your critique with counter-evidence.

SHARED ASSUMPTION RESPONSE (MANDATORY). The diff analysis identified the shared assumption A-001. You MUST respond with exactly one of:
- ACCEPT: you agree the assumption is valid and should remain implicit.
- REJECT: you believe it is incorrect; provide counter-evidence.
- QUALIFY: it is partially valid; state the conditions under which it holds.
Omitting a response for A-001 will be flagged in the transcript.

Grading rule for "blocking" (use it for deviation-classification): a finding is Blocking only when correcting the plan text would change a named decision, required behaviour, acceptance check or quoted number that a later step rests on (Decision), or a required deliverable or behaviour named by the spec is absent in substance (Missing), or following the text would break a safety boundary (Safety). A real defect that nothing named rests on is Medium. A defect of form only is a Note.

Limits: read-only. Use only the Read, Grep and Glob tools. Run no shell command, change no file, send no message to anyone. Your reply text is your whole output.

Required sections of your reply:
- **Position**: 1 to 3 sentences.
- **Steelman of the other variant**.
- **Key strengths claimed**: numbered, each with evidence.
- **Weaknesses identified in the other variant**: numbered, each with evidence.
- **Per-point positions**: one line per diff point id (winner: Variant 1, Variant 2 or both, plus one sentence).
- **A-001**: ACCEPT, REJECT or QUALIFY with reason.
- **Concessions**: genuine weaknesses of your own variant.
